from __future__ import annotations
import json
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
mod = runpy.run_path(str(ROOT / "scripts/project-context-r2.py"))

class ContextR2Tests(unittest.TestCase):
    def test_bounded_admission_cli_uses_validated_config_case_names(self):
        from unittest.mock import patch
        import io
        from contextlib import redirect_stdout
        preparer = runpy.run_path(str(ROOT / "scripts/prepare-tianwen-r11-bounded-source-admission.py"))
        cases = preparer["load_config"]()
        self.assertTrue(cases)
        # All registered cases, including newly appended cases, must be accepted by argparse.
        with patch("sys.argv", ["prepare", "--help"]), redirect_stdout(io.StringIO()) as out:
            with self.assertRaises(SystemExit) as exc:
                preparer["main"]()
        self.assertEqual(exc.exception.code, 0)
        for name in cases:
            self.assertIn(name, out.getvalue())
        # A prospective configuration entry must not require editing a second allowlist.
        with patch.dict(preparer["main"].__globals__, {"load_config": lambda: {"future_case": {}}, "load_case": lambda name: {"name": name}, "dispatch_current_preflight": lambda root, sp, name: self.assertEqual((sp["name"], name), ("future_case", "future_case"))}), patch("sys.argv", ["prepare", "--case", "future_case"]):
            preparer["main"]()
        with patch("sys.argv", ["prepare", "--case", "../invalid"]), patch("sys.stderr", io.StringIO()):
            with self.assertRaises(SystemExit) as exc:
                preparer["main"]()
        self.assertEqual(exc.exception.code, 2)

    def test_current_preflight_dispatch_uses_pinned_layout_not_case_name(self):
        from unittest.mock import Mock, patch
        preparer = runpy.run_path(str(ROOT / "scripts/prepare-tianwen-r11-bounded-source-admission.py"))
        dispatch = preparer["dispatch_current_preflight"]
        head = "a" * 40
        tree = "b" * 40
        for mode, expected in (("SHARDED", "preflight_sharded"), ("MONOLITHIC", "preflight")):
            with self.subTest(mode=mode):
                ctx = {"git": Mock(return_value=(head + "\n").encode()),
                       "commit_tree": Mock(return_value=tree),
                       "ledger_storage_mode": Mock(return_value=mode)}
                sharded, monolithic = Mock(), Mock()
                with patch.dict(dispatch.__globals__, {"preflight_sharded": sharded, "preflight": monolithic}), patch("runpy.run_path", return_value=ctx):
                    dispatch(ROOT, {"case": "fixture"}, "future_case_not_in_allowlist")
                ctx["git"].assert_called_once_with(ROOT, "rev-parse", "HEAD")
                ctx["commit_tree"].assert_called_once_with(ROOT, head)
                ctx["ledger_storage_mode"].assert_called_once_with(ROOT, tree)
                if expected == "preflight_sharded":
                    sharded.assert_called_once_with(ROOT, {"case": "fixture"}, "future_case_not_in_allowlist")
                    monolithic.assert_not_called()
                else:
                    monolithic.assert_called_once_with(ROOT, {"case": "fixture"})
                    sharded.assert_not_called()

    def test_post_admission_registry_request_rebinds_checkpoint_and_manifest(self):
        preparer = runpy.run_path(str(ROOT / "scripts/prepare-tianwen-r11-bounded-source-admission.py"))
        repin = preparer["repin_query_request"]
        request = {
            "schema": "TIANWEN-REGISTRY-QUERY-REQUEST-R2",
            "query_id": "before-admission",
            "checkpoint_id": "TW-CHECKPOINT-OLD",
            "manifest_blob_sha": "a" * 40,
            "terms": ["NLC416-06jh006350-1153", "1146498"],
            "limit": 20,
        }
        raw = (json.dumps(request, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        checkpoint = "TW-CHECKPOINT-15FF-R11-BEIPING-REPORT-20261206"
        repinned = repin(raw, checkpoint, "b" * 40)
        self.assertEqual(repinned[-1:], bytes([10]))
        updated = json.loads(repinned)
        self.assertEqual(updated["query_id"], "15ff-r11-beiping-report-20261206-post-admission")
        self.assertEqual(updated["checkpoint_id"], checkpoint)
        self.assertEqual(updated["manifest_blob_sha"], "b" * 40)
        self.assertEqual(updated["terms"], request["terms"])
        self.assertEqual(updated["limit"], request["limit"])

    def test_consumed_state_writers_remain_read_only(self):
        retired = (
            "sync-batch12at-state-once.yml",
            "sync-batch12au-state-once.yml",
            "sync-batch12av-state-once.yml",
            "sync-project-state-batch-12cp.yml",
        )
        for name in retired:
            with self.subTest(workflow=name):
                body = (ROOT / ".github/workflows" / name).read_text(encoding="utf-8")
                self.assertIn("contents: read", body)
                self.assertIn("No repository files are modified", body)
                for forbidden in ("contents: write", "git push", "git commit", "write_text(", "write_bytes(", "push:"):
                    self.assertNotIn(forbidden, body)

    def test_read_only_ledger_sharding_roundtrip_and_faults(self):
        import copy
        import tempfile
        from collections import Counter
        probe = runpy.run_path(str(ROOT / "scripts/ledger-storage-probe-r1.py"))
        canonical = ROOT / mod["PATHS"]["ledger"]
        raw = canonical.read_bytes()
        data = json.loads(raw)
        with tempfile.TemporaryDirectory(prefix="tianwen-ledger-probe-") as temp:
            destination = Path(temp) / "parts"
            manifest = probe["split"](raw, destination)
            rebuild = probe["reconstruct"]
            sha = probe["digest"](raw)
            self.assertEqual(rebuild(destination, sha), raw)
            self.assertEqual(json.loads(rebuild(destination, sha)), data)
            self.assertEqual(manifest["counts"]["issues"], len(data["issues"]))
            self.assertEqual(manifest["counts"]["history"], sum(len(x["history"]) for x in data["issues"]))
            self.assertEqual(manifest["counts"]["checkpoints"], len(data["checkpoint_log"]))
            self.assertLessEqual(max(x["bytes"] for x in manifest["parts"]), probe["MAX_PART"])
            mp = destination / "manifest.json"
            original_manifest = mp.read_bytes()
            first = destination / manifest["parts"][0]["file"]
            original_part = first.read_bytes()
            faults = []
            for name, payload in [("tampered_part", original_part+b" "), ("missing_part", None)]:
                if payload is None:
                    first.unlink()
                else:
                    first.write_bytes(payload)
                with self.assertRaises(ValueError):
                    rebuild(destination, sha)
                first.write_bytes(original_part)
                faults.append(name)
            extra = destination / "unexpected.json"
            extra.write_bytes(b"[]")
            with self.assertRaises(ValueError):
                rebuild(destination, sha)
            extra.unlink()
            faults.append("unexpected_part")
            for name in ("duplicate_descriptor", "reordered_parts", "wrong_offset", "wrong_source_digest"):
                bad = copy.deepcopy(manifest)
                if name == "duplicate_descriptor":
                    bad["parts"][1] = bad["parts"][0]
                elif name == "reordered_parts":
                    bad["parts"][0], bad["parts"][1] = bad["parts"][1], bad["parts"][0]
                elif name == "wrong_offset":
                    bad["parts"][1]["start"] += 1
                else:
                    bad["source_sha256"] = "0"*64
                mp.write_bytes(probe["encode"](bad))
                with self.assertRaises(ValueError):
                    rebuild(destination, sha)
                mp.write_bytes(original_manifest)
                faults.append(name)
            # Re-hash a changed checkpoint part and manifest to ensure the
            # independent source digest still catches a coherent alteration.
            spec = next(x for x in manifest["parts"] if x["kind"] == "checkpoints")
            target = destination / spec["file"]
            original = target.read_bytes()
            values = json.loads(original)
            self.assertGreaterEqual(len(values), 2)
            values[0], values[1] = values[1], values[0]
            altered = probe["encode"](values)
            bad = copy.deepcopy(manifest)
            replacement = next(x for x in bad["parts"] if x["file"] == spec["file"])
            replacement.update(bytes=len(altered), sha256=probe["digest"](altered))
            target.write_bytes(altered)
            mp.write_bytes(probe["encode"](bad))
            with self.assertRaisesRegex(ValueError, "reconstructed source mismatch"):
                rebuild(destination, sha)
            target.write_bytes(original)
            mp.write_bytes(original_manifest)
            faults.append("rehashed_checkpoint_reorder")
            self.assertEqual(rebuild(destination, sha), raw)
            # Exercise the real central entrypoints, not only their pure
            # projection/validation functions. The default remains monolithic.
            import subprocess
            recovered = json.loads(probe["read_shadow_ledger"](ROOT, destination))
            risk = runpy.run_path(str(ROOT / "scripts/verify-research-omission-risk-ledger-r1.py"))
            baseline = risk["verify"]()
            replay = risk["verify"](ledger_shadow_parts=destination)
            self.assertEqual(baseline, replay)
            self.assertEqual(replay["result"], "PASS")
            view = mod["make_view"](ROOT, ledger_shadow_parts=destination)
            self.assertEqual(view, json.loads((ROOT / mod["VIEW"]).read_bytes()))
            self.assertEqual(view, mod["make_view"](ROOT))

            # Both entrypoints must fail closed on missing or damaged shadows.
            first.write_bytes(original_part + b" ")
            try:
                for shadow in (destination, Path(temp) / "missing"):
                    with self.assertRaises((ValueError, OSError)):
                        risk["verify"](ledger_shadow_parts=shadow)
                    with self.assertRaises((ValueError, OSError)):
                        mod["make_view"](ROOT, ledger_shadow_parts=shadow)
            finally:
                first.write_bytes(original_part)
            self.assertEqual(probe["read_shadow_ledger"](ROOT, destination), raw)

            # A live P0 evidence consumer must preserve its archival/current
            # distinction, not merely read an equivalent Python dictionary.
            g893 = runpy.run_path(str(ROOT / "scripts/verify-g893-cross-ledger-live-stage-12xw.py"))
            original_inputs = g893["read_inputs"]()
            shadow_inputs = g893["read_inputs"](ledger_shadow_parts=destination)
            self.assertEqual(original_inputs, shadow_inputs)
            original_g893 = g893["verify"](*original_inputs)
            self.assertEqual(original_g893, g893["verify"](*shadow_inputs))
            self.assertEqual(original_g893["status"], "PASS")
            self.assertEqual(original_g893["cross_edition_numeric_decisions"], 0)
            with self.assertRaises((ValueError, OSError)):
                g893["read_inputs"](ledger_shadow_parts=Path(temp) / "missing")
            first.write_bytes(original_part + b" ")
            try:
                with self.assertRaises((ValueError, OSError)):
                    g893["read_inputs"](ledger_shadow_parts=destination)
            finally:
                first.write_bytes(original_part)
            self.assertEqual(canonical.read_bytes(), raw)
            print("TIANWEN_LEDGER_G893_CONSUMER_PROBE " + json.dumps({
                "status": "PASS_READ_ONLY_NOT_MIGRATED",
                "live_cross_ledger_result": original_g893,
                "entrypoint_faults_rejected": 2,
                "canonical_unchanged": True,
            }, ensure_ascii=False, separators=(",", ":")), flush=True)

            # Exercise the next three actual G893 readers with their original
            # validation functions and explicitly injected shadow parts.
            group = (
                ("verify-g893-l124-live-stage-r1.py", "validate"),
                ("verify-g893-l101-d16-neighbor-scope-12xy.py", "verify"),
                ("verify-g893-l101-direct-field-12xz.py", "verify"),
            )
            group_results = {}
            for name, validator in group:
                with self.subTest(reader=name):
                    consumer = runpy.run_path(str(ROOT / "scripts" / name))
                    normal = consumer["load"]()
                    shadow = consumer["load"](ledger_shadow_parts=destination)
                    self.assertEqual(normal, shadow)
                    result = consumer[validator](*normal)
                    self.assertEqual(result, consumer[validator](*shadow))
                    self.assertEqual(result.get("status", result.get("result")), "PASS")
                    self.assertEqual(result["cross_witness_numeric_decisions"], 0)
                    group_results[name] = result
                    with self.assertRaises((ValueError, OSError)):
                        consumer["load"](ledger_shadow_parts=Path(temp) / "missing")
                    first.write_bytes(original_part + b" ")
                    try:
                        with self.assertRaises((ValueError, OSError)):
                            consumer["load"](ledger_shadow_parts=destination)
                    finally:
                        first.write_bytes(original_part)
                    self.assertEqual(canonical.read_bytes(), raw)
            print("TIANWEN_LEDGER_G893_GROUP1_PROBE " + json.dumps({
                "status": "PASS_READ_ONLY_NOT_MIGRATED",
                "consumer_results": group_results,
                "entrypoint_faults_rejected": 2 * len(group_results),
                "canonical_unchanged": True,
            }, ensure_ascii=False, separators=(",", ":")), flush=True)

            # Remaining audited G893 direct readers. Preserve each verifier's
            # own no-adjudication or unresolved-field return contract.
            remaining = (
                ("verify-g893-d16-solar-scope-12ya.py", "final_cross_witness_numeric_decisions", 0),
                ("verify-g893-symmetric-polarity-12yb.py", "cross_witness_final", "0/6"),
                ("verify-g893-symmetric-original-pairs-12yc.py", "all_cross_witness_final_decisions", 0),
                ("verify-g893-solar-original-short-lane-12yd.py", "cross_witness_mechanical_final", "0/6"),
                ("verify-g893-solar-eight-place-12ye.py", "original_d16_mechanical_field", "UNPROVEN"),
                ("verify-g893-dual-column-erratum-12yf.py", "cross_witness_final", "0/6"),
                ("verify-g893-solar-seven-day-original-12yg.py", "cross_witness_final", "0/6"),
                ("verify-g893-solar-d21-d25-original-12yh.py", "cross_witness_final", "0/6"),
                ("verify-g893-solar-d26-d30-original-12yi.py", "cross_witness_final", "0/6"),
                ("verify-g893-header-mingshi-received-arithmetic-12yj.py", "cross_witness_final", "0/6"),
                ("verify-g893-mingshi-siku-dual-locus-12yk.py", "cross_witness_final", "0/6"),
            )
            remaining_results = {}
            for name, boundary_key, boundary_value in remaining:
                with self.subTest(reader=name):
                    consumer = runpy.run_path(str(ROOT / "scripts" / name))
                    normal = consumer["load"]()
                    shadow = consumer["load"](ledger_shadow_parts=destination)
                    self.assertEqual(normal, shadow)
                    result = consumer["verify"](*normal)
                    self.assertEqual(result, consumer["verify"](*shadow))
                    self.assertEqual(result["status"], "PASS")
                    self.assertEqual(result[boundary_key], boundary_value)
                    remaining_results[name] = result
                    with self.assertRaises((ValueError, OSError)):
                        consumer["load"](ledger_shadow_parts=Path(temp) / "missing")
                    first.write_bytes(original_part + b" ")
                    try:
                        with self.assertRaises((ValueError, OSError)):
                            consumer["load"](ledger_shadow_parts=destination)
                    finally:
                        first.write_bytes(original_part)
                    self.assertEqual(canonical.read_bytes(), raw)
            print("TIANWEN_LEDGER_G893_GROUP2_PROBE " + json.dumps({
                "status": "PASS_READ_ONLY_NOT_MIGRATED",
                "consumer_results": remaining_results,
                "entrypoint_faults_rejected": 2 * len(remaining_results),
                "canonical_unchanged": True,
            }, ensure_ascii=False, separators=(",", ":")), flush=True)

            # Main CI has a shallow checkout; the continuity job fetches two
            # commits and independently requires the parent gate. Never treat
            # an absent parent as a successful historical comparison.
            parent_ref = subprocess.run(["git", "rev-parse", "--verify", "HEAD^"],
                                        cwd=ROOT, capture_output=True, text=True)
            parent_status = "NOT_AVAILABLE_IN_CHECKOUT"
            if parent_ref.returncode == 0:
                parent = risk["parent_revision"]()
                self.assertIsNotNone(parent, "expected historical ledger in parent")
                parent_sha = parent_ref.stdout.strip()
                parent_bytes = mod["read_revision_ledger"](ROOT, parent_sha)
                self.assertEqual(parent, json.loads(parent_bytes))
                original_forward = risk["check_forward_only"](parent, data)
                reconstructed_forward = risk["check_forward_only"](parent, recovered)
                self.assertEqual(original_forward, reconstructed_forward)
                self.assertEqual(reconstructed_forward["status"], "PASS")
                self.assertEqual(risk["verify"](check_parent=True),
                                 risk["verify"](check_parent=True, ledger_shadow_parts=destination))
                parent_parts = Path(temp) / "parent-parts"
                parent_manifest = probe["split"](parent_bytes, parent_parts)
                self.assertEqual(mod["read_revision_ledger"](ROOT, parent_sha,
                                 ledger_shadow_parts=parent_parts), parent_bytes)
                self.assertEqual(risk["parent_revision"](ledger_shadow_parts=parent_parts), parent)
                self.assertEqual(risk["verify"](check_parent=True),
                                 risk["verify"](check_parent=True, ledger_shadow_parts=destination,
                                                parent_ledger_shadow_parts=parent_parts))
                self.assertEqual(mod["recover_commit"](ROOT, parent_sha, ledger_shadow_parts=parent_parts),
                                 mod["recover_commit"](ROOT, parent_sha))
                parent_part = parent_parts / parent_manifest["parts"][0]["file"]
                old_parent_part = parent_part.read_bytes()
                parent_part.write_bytes(old_parent_part + b" ")
                try:
                    for shadow in (parent_parts, Path(temp) / "missing-parent"):
                        with self.assertRaises((ValueError, OSError)):
                            risk["verify"](check_parent=True, parent_ledger_shadow_parts=shadow)
                finally:
                    parent_part.write_bytes(old_parent_part)
                with self.assertRaises(ValueError):
                    risk["verify"](parent_ledger_shadow_parts=parent_parts)
                parent_status = "PASS"
                print("TIANWEN_LEDGER_HISTORICAL_PARENT_PROBE " + json.dumps({
                    "status": "PASS_PINNED_HISTORICAL_SHADOW_NOT_MIGRATED",
                    "parent_commit": parent_sha,
                    "parent_blob_sha": mod["blob_sha"](parent_bytes),
                    "parent_verifier_equal": True, "historical_recovery_equal": True,
                    "entrypoint_faults_rejected": 3,
                }, separators=(",", ":")), flush=True)
            self.assertEqual(canonical.read_bytes(), raw)
            print("TIANWEN_LEDGER_CONSUMER_PROBE " + json.dumps({
                "status": "PASS_CENTRAL_ENTRYPOINT_SHADOW_NOT_MIGRATED",
                "central_entrypoints": 2,
                "entrypoint_faults_rejected": 4,
                "source_blob_sha": mod["blob_sha"](raw),
                "risk_validation": replay["result"],
                "recovery_view_equal": True,
                "historical_parent_comparison": parent_status,
                "canonical_unchanged": True,
            }, ensure_ascii=False, separators=(",", ":")), flush=True)
            self.assertEqual(canonical.read_bytes(), raw)
            print("TIANWEN_LEDGER_SHARD_PROBE " + json.dumps({
                "status":"PASS_READ_ONLY_NOT_MIGRATED",
                "source_blob_sha":mod["blob_sha"](raw),
                "source_bytes":len(raw),
                "source_sha256":sha,
                "counts":manifest["counts"],
                "parts":len(manifest["parts"]),
                "parts_by_kind":dict(Counter(x["kind"] for x in manifest["parts"])),
                "max_part_bytes":max(x["bytes"] for x in manifest["parts"]),
                "part_budget_bytes":probe["MAX_PART"],
                "byte_equal":True, "object_equal":True, "canonical_unchanged":True,
                "faults_rejected":faults,
            },ensure_ascii=False,separators=(",",":")),flush=True)

    def test_pinned_ledger_shadow_rejects_wrong_revision_and_worktree(self):
        import subprocess
        import tempfile
        probe = runpy.run_path(str(ROOT / "scripts/ledger-storage-probe-r1.py"))
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "repo"
            root.mkdir()
            def git(*args):
                return subprocess.check_output([
                    "git", "-C", str(root), "-c", "user.name=Context Test",
                    "-c", "user.email=context-test@example.invalid", *args
                ]).decode().strip()
            def commit(label):
                git("add", ".")
                git("commit", "--no-gpg-sign", "-qm", label)
                return git("rev-parse", "HEAD")
            git("init", "-q")
            ledger = root / mod["PATHS"]["ledger"]
            ledger.parent.mkdir(parents=True)
            before = probe["encode"]({"issues": [{"id": "one", "history": [{"v": 1}]}],
                                      "checkpoint_log": [{"id": "first"}]})
            after = probe["encode"]({"issues": [{"id": "one", "history": [{"v": 1}, {"v": 2}]}],
                                     "checkpoint_log": [{"id": "first"}, {"id": "second"}]})
            ledger.write_bytes(before)
            old = commit("old ledger")
            ledger.write_bytes(after)
            new = commit("new ledger")
            old_parts = Path(temp) / "old"
            new_parts = Path(temp) / "new"
            probe["split"](before, old_parts)
            probe["split"](after, new_parts)
            ledger.write_bytes(b"dirty worktree is not historical evidence")
            self.assertEqual(mod["read_revision_ledger"](root, old), before)
            self.assertEqual(mod["read_revision_ledger"](root, old, ledger_shadow_parts=old_parts), before)
            self.assertEqual(mod["read_revision_ledger"](root, new, ledger_shadow_parts=new_parts), after)
            with self.assertRaises(ValueError):
                mod["read_revision_ledger"](root, old, ledger_shadow_parts=new_parts)
            with self.assertRaises(ValueError):
                mod["read_revision_ledger"](root, new, ledger_shadow_parts=old_parts)
            with self.assertRaises(ValueError):
                mod["read_revision_ledger"](root, "HEAD", ledger_shadow_parts=old_parts)
            ledger.unlink()
            missing = commit("remove ledger")
            with self.assertRaises(mod["SnapshotBlobError"]):
                mod["read_revision_ledger"](root, missing, ledger_shadow_parts=old_parts)
            self.assertEqual(mod["read_revision_ledger"](root, old, ledger_shadow_parts=old_parts), before)

    def test_legacy_consumers_from_isolated_sharded_checkout(self):
        """Prove a generated legacy path is viable without editing old readers.

        This uses an independent source digest from the actual canonical
        ledger, and an isolated Git fixture, not a production authority switch.
        """
        import subprocess
        import tempfile
        import sys
        probe = runpy.run_path(str(ROOT / "scripts/ledger-storage-probe-r1.py"))
        raw = (ROOT / mod["PATHS"]["ledger"]).read_bytes()
        expected = probe["digest"](raw)
        consumers = (
            "verify-mingshi-cadal-12yl-bibliography.py",
            "verify-mingshi-cadal-12ym-original-dual-locus.py",
            "verify-mingshi-nlc1892-two-originals-12yn.py",
            "verify-mei-lizhi-12yo-facsimile-locator.py",
            "verify-mei-v3-v4-received-field-12yp.py",
        )
        with tempfile.TemporaryDirectory(prefix="tianwen-legacy-projection-") as temp:
            root = Path(temp)
            def git(*args):
                return subprocess.check_output([
                    "git", "-C", temp, "-c", "user.name=Context Test",
                    "-c", "user.email=context-test@example.invalid", *args
                ]).decode().strip()
            def copy_file(path):
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((ROOT / path).read_bytes())
            git("init", "-q")
            view = json.loads((ROOT / mod["VIEW"]).read_bytes())
            refs = (view["latest_matrix_batch"], view["latest_breadth_batch"],
                    *(p.partition("#")[0] for p in view["checkpoint"]["evidence_refs"]
                      if p.startswith("docs/")))
            for path in dict.fromkeys((*mod["PATHS"].values(), mod["VIEW"],
                                       *mod["GOVERNING_PATHS"], *refs,
                                       "scripts/project-context-r2.py",
                                       "scripts/ledger-storage-probe-r1.py",
                                       "scripts/verify-research-omission-risk-ledger-r1.py")):
                copy_file(path)
            # A fixture copying the compact R2 must also carry its pinned policy.
            if (ROOT / mod["R2_ORIGINAL_PATH"]).is_file():
                copy_file(mod["R2_ORIGINAL_PATH"])
            fixture_risk = runpy.run_path(str(root / "scripts/verify-research-omission-risk-ledger-r1.py"))
            baselines = {}
            for name in consumers:
                path = "scripts/" + name
                consumer = runpy.run_path(str(ROOT / path))
                copy_file(path)
                copy_file(consumer["DOC"])
                baselines[name] = json.loads(subprocess.check_output(
                    [sys.executable, str(ROOT / path)], cwd=ROOT))
                self.assertEqual(baselines[name].get("status", baselines[name].get("result")), "PASS")
            git("add", ".")
            git("commit", "--no-gpg-sign", "-qm", "isolated original ledger fixture")
            original_head = git("rev-parse", "HEAD")
            old_bootstrap = mod["bootstrap_ledger"](root, original_head)
            self.assertEqual(old_bootstrap["action"], "VERIFIED_TRACKED_MONOLITH")
            legacy = root / mod["PATHS"]["ledger"]
            legacy.unlink()
            parts = root / mod["LEDGER_STORAGE_PARTS"]
            manifest = probe["split"](raw, parts)
            binding_path = root / mod["LEDGER_STORAGE_BINDING"]
            binding = {
                "schema": mod["LEDGER_STORAGE_SCHEMA"],
                "manifest_blob_sha": mod["blob_sha"]((parts / "manifest.json").read_bytes()),
                "ledger_blob_sha": mod["blob_sha"](raw),
                "ledger_sha256": expected,
                "ledger_bytes": len(raw),
            }
            binding_path.write_bytes(probe["encode"](binding))
            git("add", ".")
            git("commit", "--no-gpg-sign", "-qm", "isolated sharded ledger fixture")
            fixture_head = git("rev-parse", "HEAD")
            legacy = root / mod["PATHS"]["ledger"]
            self.assertFalse(legacy.exists())
            self.assertEqual(git("ls-files", mod["PATHS"]["ledger"]), "")
            self.assertEqual(git("status", "--porcelain"), "")
            gate = mod["verify_first_ledger_migration"](root, fixture_head)
            self.assertEqual(gate["status"], "PASS_STORAGE_ONLY_TRANSITION")
            self.assertEqual(gate["parent"], original_head)
            self.assertEqual(gate["ledger_blob_sha"], mod["blob_sha"](raw))
            self.assertEqual(gate["unchanged_authorities_and_view"], 6)
            self.assertEqual(gate["changed_storage_paths"], len(manifest["parts"]) + 3)
            # Test only: the source digest comes from outside this fixture.
            # Never take it from the sharded fixture itself.
            recovered = mod["read_sharded_revision_ledger"](root, fixture_head)
            self.assertEqual(recovered, raw)
            self.assertEqual(mod["read_revision_ledger"](root, fixture_head), raw)
            self.assertEqual(mod["recover_commit"](root, fixture_head),
                             mod["recover_commit"](root, original_head))
            self.assertEqual(mod["recover_commit"](root, fixture_head),
                             json.loads((root / mod["VIEW"]).read_bytes()))
            startup = mod["startup_plan"](root, fixture_head, original_head)
            self.assertEqual(startup["status"], "LOCAL_BINDINGS_MATCH")
            self.assertEqual(startup["view"], view)
            if (ROOT / mod["R2_ORIGINAL_PATH"]).is_file():
                self.assertEqual(startup["r2_original_policy"]["blob_sha"],
                                 mod["R2_ORIGINAL_BLOB"])
            expected_paths = set(mod["GOVERNING_PATHS"]) | set(refs)
            if "next_deliverable_projection" in view:
                expected_paths.add(mod["PATHS"]["state"])
                self.assertIn(mod["PATHS"]["state"], startup["read_paths"])
            self.assertEqual(set(startup["unchanged_paths"]), expected_paths)
            with self.assertRaisesRegex(ValueError, "exact commit"):
                mod["bootstrap_ledger"](root, original_head)
            # Worktree tampering cannot change the pinned Git read.
            first = parts / manifest["parts"][0]["file"]
            original_part = first.read_bytes()
            first.write_bytes(original_part + b" ")
            try:
                self.assertEqual(mod["read_sharded_revision_ledger"](root, fixture_head), raw)
                with self.assertRaisesRegex(ValueError, "tracked checkout changes"):
                    mod["bootstrap_ledger"](root, fixture_head)
            finally:
                first.write_bytes(original_part)
            self.assertFalse(legacy.exists())
            legacy.write_bytes(b"stale projection")
            with self.assertRaisesRegex(ValueError, "refuse overwrite"):
                mod["bootstrap_ledger"](root, fixture_head)
            self.assertEqual(legacy.read_bytes(), b"stale projection")
            legacy.unlink()
            legacy.symlink_to(parts / "manifest.json")
            with self.assertRaisesRegex(ValueError, "invalid ledger projection file"):
                mod["bootstrap_ledger"](root, fixture_head)
            legacy.unlink()
            bootstrap = mod["bootstrap_ledger"](root, fixture_head)
            self.assertEqual(bootstrap["action"], "CREATED_UNTRACKED_PROJECTION")
            self.assertEqual(mod["bootstrap_ledger"](root, fixture_head)["action"],
                             "VERIFIED_EXISTING_PROJECTION")
            self.assertEqual(fixture_risk["parent_revision"](), json.loads(raw))
            self.assertEqual(fixture_risk["check_forward_only"](
                fixture_risk["parent_revision"](), json.loads(raw))["status"], "PASS")
            results = {}
            for name in consumers:
                result = json.loads(subprocess.check_output(
                    [sys.executable, str(root / "scripts" / name)], cwd=root))
                self.assertEqual(result, baselines[name])
                results[name] = result
            self.assertEqual(git("status", "--porcelain"),
                             "?? " + mod["PATHS"]["ledger"])
            self.assertEqual(git("rev-parse", "HEAD"), fixture_head)
            self.assertEqual(legacy.read_bytes(), raw)
            legacy.unlink()
            self.assertEqual(git("status", "--porcelain"), "")
            # Test bad *committed* layouts, not only dirty files.
            def reject_change(label, edit):
                edit()
                git("add", "-A")
                git("commit", "--no-gpg-sign", "-qm", label)
                bad = git("rev-parse", "HEAD")
                with self.assertRaises(ValueError):
                    mod["read_sharded_revision_ledger"](root, bad)
                git("reset", "--hard", fixture_head)
                self.assertEqual(git("status", "--porcelain"), "")
            reject_change("damaged part", lambda: first.write_bytes(original_part + b" "))
            reject_change("missing part", first.unlink)
            reject_change("extra part", lambda: (parts / "extra.json").write_bytes(b"[]"))
            reject_change("dual storage", lambda: legacy.write_bytes(raw))
            reject_change("wrong manifest binding", lambda: binding_path.write_bytes(
                probe["encode"](dict(binding, manifest_blob_sha="0" * 40))))
            reject_change("wrong logical binding", lambda: binding_path.write_bytes(
                probe["encode"](dict(binding, ledger_blob_sha="0" * 40))))
            def symlink_part():
                first.unlink()
                first.symlink_to("manifest.json")
            reject_change("symlink part", symlink_part)
            self.assertEqual(mod["read_sharded_revision_ledger"](root, fixture_head), raw)
            with self.assertRaises(ValueError):
                mod["read_sharded_revision_ledger"](root, "HEAD")
            # Rebuild independent candidate commits directly on the original
            # monolithic parent, so coherent alterations cannot pass simply
            # by satisfying all internal shard and binding hashes.
            def reject_migration(label, candidate_raw, extra_edit=None, message=None):
                git("reset", "--hard", original_head)
                legacy.unlink()
                self.assertFalse(parts.exists())
                probe["split"](candidate_raw, parts)
                candidate_binding = dict(binding,
                    manifest_blob_sha=mod["blob_sha"]((parts / "manifest.json").read_bytes()),
                    ledger_blob_sha=mod["blob_sha"](candidate_raw),
                    ledger_sha256=probe["digest"](candidate_raw),
                    ledger_bytes=len(candidate_raw))
                binding_path.write_bytes(probe["encode"](candidate_binding))
                if extra_edit:
                    extra_edit()
                git("add", "-A")
                git("commit", "--no-gpg-sign", "-qm", label)
                candidate = git("rev-parse", "HEAD")
                self.assertEqual(mod["read_sharded_revision_ledger"](root, candidate), candidate_raw)
                with self.assertRaisesRegex(ValueError, message):
                    mod["verify_first_ledger_migration"](root, candidate)
                git("reset", "--hard", fixture_head)
                self.assertEqual(git("status", "--porcelain"), "")
            changed = json.loads(raw)
            changed["checkpoint_log"].pop()
            reject_migration("coherent checkpoint deletion", probe["encode"](changed),
                             message="preserve exact parent ledger bytes")
            state_path = root / mod["PATHS"]["state"]
            reject_migration("bundled state alteration", raw,
                             lambda: state_path.write_bytes(state_path.read_bytes() + b" "),
                             "changed or omitted another authority")
            reject_migration("bundled unrelated change", raw,
                             lambda: (root / "unrelated.txt").write_bytes(b"unrelated"),
                             "non-storage changes")
            # A later sharded revision is not a first migration.
            (root / "later.txt").write_bytes(b"later")
            git("add", "-A")
            git("commit", "--no-gpg-sign", "-qm", "later sharded revision")
            later_head = git("rev-parse", "HEAD")
            with self.assertRaisesRegex(ValueError, "parent already contains"):
                mod["verify_first_ledger_migration"](root, later_head)
            mod["bootstrap_ledger"](root, later_head)
            self.assertEqual(fixture_risk["parent_revision"](), json.loads(raw))
            legacy.write_bytes(b"altered generated projection")
            with self.assertRaisesRegex(ValueError, "projection differs"):
                fixture_risk["parent_revision"]()
            legacy.unlink()
            git("reset", "--hard", fixture_head)
            self.assertEqual(git("status", "--porcelain"), "")
            self.assertEqual(mod["verify_first_ledger_migration"](root, fixture_head), gate)
            self.assertEqual((ROOT / mod["PATHS"]["ledger"]).read_bytes(), raw)
            print("TIANWEN_LEDGER_WORKFLOW_COMPATIBILITY_PROBE " + json.dumps({
                "status": "PASS_ISOLATED_PARENT_AND_STARTUP_NOT_MIGRATED",
                "startup_view_equal": True, "monolithic_parent_equal": True,
                "sharded_parent_equal": True, "changed_projection_rejected": True,
            }, separators=(",", ":")), flush=True)
            print("TIANWEN_LEDGER_BOOTSTRAP_PROBE " + json.dumps({
                "status": "PASS_FIXED_PATH_BOOTSTRAP_FIXTURE_NOT_MIGRATED",
                "old_action": old_bootstrap["action"], "new_action": bootstrap["action"],
                "pinned_recovery_equal": True, "faults_rejected": 4,
                "legacy_path_not_tracked": True, "fixture_clean": True,
            }, separators=(",", ":")), flush=True)
            print("TIANWEN_LEDGER_FIRST_MIGRATION_PROBE " + json.dumps({
                **gate, "status": "PASS_STORAGE_ONLY_FIXTURE_NOT_MIGRATED",
                "transition_faults_rejected": 4, "fixture_clean": True,
            }, separators=(",", ":")), flush=True)
            print("TIANWEN_LEDGER_PINNED_STORAGE_PROBE " + json.dumps({
                "status": "PASS_PINNED_SINGLE_STORAGE_FIXTURE_NOT_MIGRATED",
                "fixture_head": fixture_head,
                "logical_ledger_blob_sha": binding["ledger_blob_sha"],
                "manifest_blob_sha": binding["manifest_blob_sha"],
                "committed_layout_faults_rejected": 7,
                "floating_ref_rejected": True,
                "dirty_worktree_ignored": True,
                "fixture_clean": True,
            }, separators=(",", ":")), flush=True)
            print("TIANWEN_LEDGER_LEGACY_PROJECTION_PROBE " + json.dumps({
                "status": "PASS_ISOLATED_GENERATED_LEGACY_PATH_NOT_MIGRATED",
                "source_blob_sha": mod["blob_sha"](raw),
                "parts": len(manifest["parts"]),
                "legacy_path_not_tracked": True,
                "fixture_clean_after_removal": True,
                "consumer_results": results,
            }, ensure_ascii=False, separators=(",", ":")), flush=True)

    def test_recent_candidate_locked_sharded_transaction(self):
        """Exercise the real locked four-source admission in a temporary Git repo.

        The historic preflight hashes must not change. No production writes.
        Once the case's baseline is consumed, this current-case probe is
        explicitly skipped; the fixed historical replay remains separate.
        """
        import subprocess
        import tempfile
        preparer = runpy.run_path(str(ROOT / "scripts/prepare-tianwen-r11-bounded-source-admission.py"))
        sp = preparer["load_case"]("recentcandidates")
        baseline = {p: (ROOT / p).read_bytes() for p in mod["PATHS"].values()}
        if any(mod["blob_sha"](baseline[p]) != sha for p, sha in sp["pins"].items()):
            self.skipTest("locked recentcandidates baseline not present; retain historical replay")
        # Do not silently skip evidence/config drift on the matching baseline.
        self.assertNotIn("expected_blobs", sp)
        repl = preparer["prepare"](ROOT, sp)
        locked = {
            mod["PATHS"]["state"]: "ebdbf1c68d11c01931243fe002fe2836a558df06",
            mod["PATHS"]["ledger"]: "fbfc6c827613ce70a88f64f0835d39449a33f307",
            mod["PATHS"]["manifest"]: "2cb254fccc5b01c3c0f6ec1d06451d4ea5a542cb",
            mod["VIEW"]: "c542e1c2fa400fd18b86acec34ad1d31b26b5f60",
            sp["doc"]: "3e8dc79c1ddf5139a83fa9cba0b717739976dcbe",
        }
        self.assertEqual({p: mod["blob_sha"](v) for p, v in repl.items()}, locked)
        ledger = mod["PATHS"]["ledger"]
        base_payload = mod["prepare_ledger_storage_payload"](baseline[ledger])
        candidate_payload = mod["prepare_ledger_storage_payload"](repl[ledger])
        self.assertEqual(candidate_payload, mod["prepare_ledger_storage_payload"](repl[ledger]))
        with tempfile.TemporaryDirectory(prefix="tianwen-locked-storage-") as temp:
            root = Path(temp)
            def git(*args):
                return subprocess.check_output([
                    "git", "-C", temp, "-c", "user.name=Context Test",
                    "-c", "user.email=context-test@example.invalid", *args
                ]).decode().strip()
            def write(path, raw):
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(raw)
            def commit(label):
                git("add", "-A")
                git("commit", "--no-gpg-sign", "-qm", label)
                return git("rev-parse", "HEAD")
            git("init", "-q")
            for p, raw in baseline.items():
                write(p, raw)
            for p in (mod["VIEW"], sp["doc"], sp["shard"]):
                write(p, (ROOT / p).read_bytes())
            old = commit("original locked authority")
            (root / ledger).unlink()
            for p, raw in base_payload.items():
                write(p, raw)
            migrated = commit("storage-only transition")
            self.assertEqual(mod["verify_first_ledger_migration"](root, migrated)["parent"], old)
            # Build a single exact candidate tree. Obsolete parts must be
            # deleted in that same transaction, never left as stale files.
            for p in set(base_payload) - set(candidate_payload):
                (root / p).unlink()
            for p, raw in candidate_payload.items():
                write(p, raw)
            for p, raw in repl.items():
                if p != ledger:
                    write(p, raw)
            candidate = commit("locked four-source candidate in isolated repo")
            self.assertEqual(git("rev-parse", candidate + "^"), migrated)
            self.assertEqual(git("ls-files", ledger), "")
            rebuilt = mod["read_revision_ledger"](root, candidate)
            self.assertEqual(rebuilt, repl[ledger])
            self.assertEqual(mod["read_revision_ledger"](root, migrated), baseline[ledger])
            actual = {p: mod["blob_sha"](rebuilt if p == ledger else (root / p).read_bytes())
                      for p in locked}
            self.assertEqual(actual, locked)
            risk = runpy.run_path(str(ROOT / "scripts/verify-research-omission-risk-ledger-r1.py"))
            self.assertEqual(risk["check_forward_only"](json.loads(baseline[ledger]),
                                                        json.loads(rebuilt))["status"], "PASS")
            view = mod["recover_commit"](root, candidate)
            self.assertEqual(view, json.loads(repl[mod["VIEW"]]))
            self.assertEqual(view["state_version"], "1.1625.0")
            self.assertEqual(view["counts"]["total_sources"], 1634)
            self.assertEqual(view["counts"]["shards"], 315)
            self.assertEqual(view["counts"]["open_issues"], 60)
            self.assertEqual(view["counts"]["p0"], 5)
            self.assertEqual(git("status", "--porcelain"), "")
            self.assertEqual({p: (ROOT / p).read_bytes() for p in baseline}, baseline)
            print("TIANWEN_LEDGER_LOCKED_CANDIDATE_PROBE " + json.dumps({
                "status": "PASS_ISOLATED_LOCKED_TRANSACTION_NOT_PUBLISHED",
                "logical_candidate_blobs": actual,
                "storage_blobs": len(candidate_payload),
                "max_storage_blob_bytes": max(map(len, candidate_payload.values())),
                "candidate_counts": view["counts"],
                "forward_only": True, "fixture_clean": True,
            }, separators=(",", ":")), flush=True)

    def test_current_view_reproduces_canonical_inputs(self):
        result = mod["verify_view"](ROOT)
        self.assertEqual(result["status"], "PASS")

    def test_recover_uses_canonical_inputs_and_preserves_stale_view(self):
        import shutil
        import subprocess
        import sys
        import tempfile

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for path in mod["PATHS"].values():
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / path, target)

            stored = root / mod["VIEW"]
            stored.write_bytes(b"stale view")
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts/project-context-r2.py"), "--root", str(root), "recover"],
                check=True,
                capture_output=True,
            )
            self.assertEqual(json.loads(result.stdout), json.loads((ROOT / mod["VIEW"]).read_bytes()))
            self.assertEqual(stored.read_bytes(), b"stale view")

    def test_startup_plan_uses_pinned_git_objects_and_detects_changed_paths(self):
        import subprocess
        import sys
        import tempfile

        script = ROOT / "scripts/project-context-r2.py"
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)

            def git(*args):
                return subprocess.check_output(
                    ["git", "-C", temp, "-c", "user.name=Context Test",
                     "-c", "user.email=context-test@example.invalid", *args],
                ).decode().strip()

            def commit(label):
                git("add", ".")
                git("commit", "--no-gpg-sign", "-qm", label)
                return git("rev-parse", "HEAD")

            def write(path, content):
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(content)

            git("init", "-q")
            view = json.loads((ROOT / mod["VIEW"]).read_bytes())
            for path in mod["PATHS"].values():
                write(path, (ROOT / path).read_bytes())
            paths = (*mod["GOVERNING_PATHS"], view["latest_matrix_batch"],
                     view["latest_breadth_batch"], "docs/research/continuity-test.md")
            for path in paths:
                write(path, b"tracked")
            view["checkpoint"]["evidence_refs"] = [paths[-1] + "#source", "https://example.invalid/source"]
            write(mod["VIEW"], mod["encode"](view))
            before = commit("before")
            changed = [paths[1], paths[-1]]
            # R2.2 requires the canonical state read for a bounded preview.
            # Do not replace its fixture bytes with the generic test marker.
            if "next_deliverable_projection" in view:
                paths = (*paths, mod["PATHS"]["state"])
            for path in changed:
                write(path, b"new tracked content")
            after = commit("after")
            write(mod["VIEW"], b"uncommitted stale view")
            write(mod["PATHS"]["ledger"], b"uncommitted stale ledger")

            result = subprocess.check_output(
                [sys.executable, str(script), "--root", temp, "startup",
                 "--head", after, "--previous-head", before,
                 *(item for p in paths for item in ("--retained-path", p))],
            )
            plan = json.loads(result)
            self.assertEqual(plan["ci"], "VERIFY_EXACT_HEAD_ON_GITHUB")
            self.assertEqual(plan["tree"], git("rev-parse", after + "^{tree}"))
            self.assertEqual(plan["read_paths"], changed)
            self.assertEqual(set(plan["unchanged_paths"]), set(paths) - set(changed))
            self.assertEqual(plan["unchanged_paths"], plan["reusable_paths"])
            self.assertEqual(plan["view"], view)

            partial = mod["startup_plan"](root, after, before, (paths[0], paths[1]))
            self.assertEqual(partial["reusable_paths"], [paths[0]])
            self.assertEqual(partial["read_paths"], list(paths[1:]))
            lost = mod["startup_plan"](root, after, after)
            self.assertEqual(lost["unchanged_paths"], list(paths))
            self.assertEqual(lost["reusable_paths"], [])
            self.assertEqual(lost["read_paths"], list(paths))

            cold = mod["startup_plan"](root, after, "1" * 40, paths)
            self.assertEqual(cold["comparison"], "PREVIOUS_TREE_UNAVAILABLE")
            self.assertEqual(cold["read_paths"], list(paths))
            self.assertEqual(cold["unchanged_paths"], [])

            recovered = subprocess.check_output(
                [sys.executable, str(script), "--root", temp, "recover", "--head", after],
            )
            self.assertEqual(json.loads(recovered), json.loads((ROOT / mod["VIEW"]).read_bytes()))

            view["bindings"][mod["PATHS"]["ledger"]] = "0" * 40
            write(mod["VIEW"], mod["encode"](view))
            write(mod["PATHS"]["ledger"], (ROOT / mod["PATHS"]["ledger"]).read_bytes())
            stale = commit("stale bindings")
            with self.assertRaisesRegex(ValueError, "stale recovery view bindings"):
                mod["startup_plan"](root, stale, after)

    def test_pinned_recovery_distinguishes_missing_paths_from_unavailable_blobs(self):
        import subprocess
        import sys
        import tempfile

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            state = mod["PATHS"]["state"]
            (root / state).parent.mkdir(parents=True)
            (root / state).write_bytes(b"{}")
            subprocess.run(["git", "init", "-q", temp], check=True)
            subprocess.run(["git", "-C", temp, "add", state], check=True)
            subprocess.run(["git", "-C", temp, "-c", "user.name=Context Test",
                            "-c", "user.email=context-test@example.invalid",
                            "commit", "--no-gpg-sign", "-qm", "partial snapshot"], check=True)
            head = subprocess.check_output(["git", "-C", temp, "rev-parse", "HEAD"], text=True).strip()
            command = [sys.executable, str(ROOT / "scripts/project-context-r2.py"),
                       "--root", temp, "recover", "--head", head]
            missing = subprocess.run(command, capture_output=True)
            self.assertEqual(missing.returncode, 1)
            result = json.loads(missing.stdout)
            self.assertEqual(result["reason"], "SNAPSHOT_PATH_MISSING")
            self.assertEqual(result["path"], mod["PATHS"]["ledger"])
            self.assertIsNone(result["blob_sha"])

            sha = mod["blob_sha"](b"{}")
            (root / ".git" / "objects" / sha[:2] / sha[2:]).unlink()
            unavailable = subprocess.run(command, capture_output=True)
            self.assertEqual(unavailable.returncode, 1)
            result = json.loads(unavailable.stdout)
            self.assertEqual(result["reason"], "BLOB_UNAVAILABLE")
            self.assertEqual(result["path"], state)
            self.assertEqual(result["blob_sha"], sha)

    def test_literal_search_decoded_strings_and_keys(self):
        raw = r'{"sources":[{"\u7a2e":"\u7d2b\u5fae","title":"A B"}]}'
        self.assertEqual(mod["matching_terms"](raw, json.loads(raw), ["紫微", "種", "A B", "a b", "不存在"]), ["紫微", "種", "A B"])

    def test_view_detects_tampering_and_keeps_all_p0(self):
        data = {k: json.loads((ROOT / p).read_bytes()) for k, p in mod["PATHS"].items()}
        bindings = {p: mod["blob_sha"]((ROOT / p).read_bytes()) for p in mod["PATHS"].values()}
        view = mod["project"](data, bindings)
        self.assertEqual(len(view["p0"]), sum(q["priority"] == "P0" and q["status"] != "RESOLVED_WITH_EVIDENCE" for q in data["ledger"]["issues"]))
        data["ledger"]["binding"]["source_focus_count"] += 1
        with self.assertRaises(ValueError):
            mod["project"](data, bindings)

    def test_next_projection_version_boundary_and_lossless_pointer(self):
        import hashlib
        full = "首要研究任务。" + "历史待办及未决原叶𠮷。" * 3000 + "本轮优先行动。"
        for version in ("1.1625.0", "1.1638.0"):
            self.assertEqual(mod["next_projection"](version, full), {"next_deliverable": full})
        self.assertEqual(mod["next_projection"]("1.1639.0", "短任务"), {"next_deliverable": "短任务"})
        self.assertEqual(mod["next_projection"]("1.1639.0", "甲" * 800), {"next_deliverable": "甲" * 800})
        bounded = mod["next_projection"]("1.1639.0", full)
        self.assertEqual(bounded, mod["next_projection"]("1.1640.0", full))
        meta = bounded["next_deliverable_projection"]
        self.assertEqual(meta["canonical_path"], mod["PATHS"]["state"])
        self.assertEqual(meta["field"], "research_execution_strategy.next_deliverable")
        self.assertEqual(meta["mode"], "HEAD_TAIL_PREVIEW")
        self.assertEqual(meta["full_codepoints"], len(full))
        self.assertEqual(meta["full_utf8_bytes"], len(full.encode("utf-8")))
        self.assertEqual(meta["full_sha256"], hashlib.sha256(full.encode("utf-8")).hexdigest())
        self.assertEqual(meta["omitted_codepoints"], len(full) - 800)
        self.assertEqual(bounded["next_deliverable"], full[:320] + mod["NEXT_PREVIEW_SEPARATOR"] + full[-480:])
        self.assertLess(len(mod["encode"](bounded)), 3500)

    def test_future_view_bounds_next_without_mutating_authorities_or_p0(self):
        import copy
        data = {k: json.loads((ROOT / p).read_bytes()) for k, p in mod["PATHS"].items()}
        bindings = {p: mod["blob_sha"]((ROOT / p).read_bytes()) for p in mod["PATHS"].values()}
        current = mod["project"](data, bindings)
        future = copy.deepcopy(data)
        version = "1.1639.0"
        future["state"]["schema_version"] = version
        future["state"]["historical_audit"]["research_omission_guard"]["reviewed_state_version"] = version
        future["ledger"]["binding"]["reviewed_state_version"] = version
        future["ledger"]["checkpoint_log"][-1]["state_version"] = version
        full = future["state"]["research_execution_strategy"]["next_deliverable"] + "历史待办𠮷。" * 5000
        future["state"]["research_execution_strategy"]["next_deliverable"] = full
        before = copy.deepcopy(future)
        # Preserve exact original Git byte identities for all unchanged inputs.
        # Re-encoding an unchanged JSON object can alter its blob identity.
        future_bindings = dict(bindings)
        for key in ("state", "ledger"):
            raw = (json.dumps(future[key], ensure_ascii=False) + "\n").encode("utf-8")
            future_bindings[mod["PATHS"][key]] = mod["blob_sha"](raw)
        for key in ("root", "manifest", "matrix", "graph"):
            self.assertEqual(future[key], data[key])
            self.assertEqual(future_bindings[mod["PATHS"][key]], bindings[mod["PATHS"][key]])
        invalid = dict(future_bindings)
        invalid[mod["PATHS"]["root"]] = "0" * 40
        with self.assertRaisesRegex(ValueError, "root registry binding"):
            mod["project"](future, invalid)
        view = mod["project"](future, future_bindings)
        self.assertEqual(future, before)
        self.assertEqual(view["bindings"], future_bindings)
        self.assertEqual(view["p0"], current["p0"])
        self.assertEqual(view["counts"], current["counts"])
        self.assertEqual(view["focus"], current["focus"])
        self.assertEqual(view["checkpoint"], current["checkpoint"])
        self.assertEqual(view["next_deliverable_projection"]["full_codepoints"], len(full))
        self.assertLessEqual(len(mod["encode"](view)), mod["MAX_VIEW_BYTES"])
        self.assertNotIn("next_deliverable_projection", mod["next_projection"]("1.1638.0", full))

    def test_focus_history_pinned_bounded_and_lossless(self):
        import hashlib
        import subprocess
        import tempfile
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            def git(*args):
                return subprocess.check_output(["git", "-C", temp,
                    "-c", "user.name=Context Test", "-c", "user.email=context-test@example.invalid",
                    *args]).decode().strip()
            git("init", "-q")
            path = root / mod["PATHS"]["state"]
            path.parent.mkdir(parents=True)
            values = ["old marker", "漢字😀" * 900, "old marker again", "latest"]
            raw = json.dumps({"historical_audit": {"current_focus": values}},
                             ensure_ascii=False).encode()
            path.write_bytes(raw)
            git("add", ".")
            git("commit", "--no-gpg-sign", "-qm", "pinned")
            head = git("rev-parse", "HEAD")
            path.write_text("changed worktree", encoding="utf-8")
            read = mod["focus_history"]
            first = read(root, head, term="old marker", limit=1)
            self.assertEqual(first["state_blob_sha"], mod["blob_sha"](raw))
            self.assertEqual(first["focus_count"], 4)
            self.assertEqual(first["matching_entries"], 2)
            self.assertEqual(first["hits"][0]["index"], 0)
            self.assertEqual(first["next_start"], 2)
            second = read(root, head, term="old marker", start=first["next_start"])
            self.assertEqual([x["index"] for x in second["hits"]], [2])
            self.assertIsNone(second["next_start"])
            self.assertEqual(read(root, head, term="absent")["matching_entries"], 0)
            self.assertTrue(read(root, head, start=1, limit=1)["hits"][0]["preview_truncated"])
            offset, parts = 0, []
            while offset is not None:
                page = read(root, head, entry=1, offset=offset)
                parts.append(page["text"])
                self.assertEqual(page["entry_sha256"], hashlib.sha256(values[1].encode()).hexdigest())
                offset = page["next_offset"]
            self.assertEqual("".join(parts), values[1])
            self.assertEqual(path.read_text(encoding="utf-8"), "changed worktree")
            for kwargs in ({"limit": 11}, {"entry": 4}, {"entry": 1, "term": "x"},
                           {"entry": 0, "offset": 9999}, {"offset": 1}, {"term": ""},
                           {"start": -1}):
                with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                    read(root, head, **kwargs)

    def test_focus_history_escaped_budget_and_real_snapshot(self):
        import hashlib
        import subprocess
        import tempfile
        def compact(value):
            return json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n"
        def git(root, *args):
            return subprocess.check_output(["git", "-C", str(root),
                "-c", "user.name=Context Test", "-c", "user.email=context-test@example.invalid",
                *args])
        read = mod["focus_history"]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            git(root, "init", "-q")
            path = root / mod["PATHS"]["state"]
            path.parent.mkdir(parents=True)
            values = ["marker" + chr(0) * 1600 + str(i) for i in range(15)]
            path.write_bytes(compact({"historical_audit": {"current_focus": values}}).encode())
            git(root, "add", ".")
            git(root, "commit", "--no-gpg-sign", "-qm", "escaped")
            head = git(root, "rev-parse", "HEAD").decode().strip()
            start, found = 0, []
            while start is not None:
                page = read(root, head, term="marker", start=start)
                self.assertLessEqual(len(compact(page)), 3000)
                found.extend(hit["index"] for hit in page["hits"])
                if page["next_start"] is not None:
                    self.assertGreater(page["next_start"], start)
                start = page["next_start"]
            self.assertEqual(found, list(range(len(values))))
            offset, chunks = 0, []
            while offset is not None:
                page = read(root, head, entry=0, offset=offset)
                self.assertLessEqual(len(compact(page)), 3000)
                chunks.append(page["text"])
                if page["next_offset"] is not None:
                    self.assertGreater(page["next_offset"], offset)
                offset = page["next_offset"]
            self.assertEqual("".join(chunks), values[0])
        head = git(ROOT, "rev-parse", "HEAD").decode().strip()
        raw = git(ROOT, "show", head + ":" + mod["PATHS"]["state"])
        values = json.loads(raw)["historical_audit"]["current_focus"]
        page = read(ROOT, head, entry=len(values)-1)
        self.assertEqual(page["focus_count"], len(values))
        self.assertEqual(page["state_blob_sha"], mod["blob_sha"](raw))
        self.assertEqual(page["entry_sha256"], hashlib.sha256(values[-1].encode()).hexdigest())
        self.assertEqual(page["text"], values[-1][:page["end"]])
        self.assertLessEqual(len(compact(page)), 3000)

    def test_r2_original_archive_binding_fails_closed(self):
        import subprocess
        import tempfile
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            def git(*args):
                return subprocess.check_output(["git", "-C", temp,
                    "-c", "user.name=Context Test", "-c", "user.email=context-test@example.invalid",
                    *args]).decode().strip()
            def commit(label):
                git("add", ".")
                git("commit", "--no-gpg-sign", "-qm", label)
                return git("rev-parse", "HEAD")
            git("init", "-q")
            r2 = root / mod["GOVERNING_PATHS"][1]
            archive = root / mod["R2_ORIGINAL_PATH"]
            r2.parent.mkdir(parents=True)
            r2.write_text("old layout", encoding="utf-8")
            def check(head):
                tree = mod["commit_tree"](root, head)
                current = mod["tree_blobs"](root, tree, (mod["GOVERNING_PATHS"][1],))
                return mod["r2_original_binding"](root, tree, current)
            old = commit("old")
            self.assertIsNone(check(old))
            archive.write_bytes((ROOT / mod["R2_ORIGINAL_PATH"]).read_bytes())
            orphan = commit("orphan")
            with self.assertRaisesRegex(ValueError, "reference/layout"):
                check(orphan)
            r2.write_text(archive.name, encoding="utf-8")
            good = commit("linked")
            self.assertEqual(check(good)["blob_sha"], mod["R2_ORIGINAL_BLOB"])
            archive.write_bytes(b"changed")
            corrupt = commit("corrupt")
            with self.assertRaisesRegex(ValueError, "identity mismatch"):
                check(corrupt)
            archive.unlink()
            missing = commit("missing")
            with self.assertRaisesRegex(ValueError, "reference/layout"):
                check(missing)
            self.assertEqual(check(good)["blob_sha"], mod["R2_ORIGINAL_BLOB"])
            self.assertIsNone(check(old))

    def test_budget_fails_closed(self):
        with self.assertRaises(ValueError):
            mod["encode"]({"next": "X" * 13000})

    def test_full_registry_search_control(self):
        root = json.loads((ROOT / mod["PATHS"]["root"]).read_bytes())
        term = root["sources"][0]["source_id"]
        result = mod["scan_registry"](ROOT, [term], 1)
        self.assertEqual(result["status"], "PASS")
        self.assertGreaterEqual(result["per_term_matching_files"][term], 1)
        self.assertEqual(result["records"], json.loads((ROOT / mod["PATHS"]["manifest"]).read_bytes())["combined_source_count"])


    def test_request_pins_checkpoint_and_manifest(self):
        sha = "1" * 40
        q = {"schema":"TIANWEN-REGISTRY-QUERY-REQUEST-R2","query_id":"q","checkpoint_id":"cp","manifest_blob_sha":sha,"terms":["紫微"],"limit":5}
        self.assertTrue(mod["validate_request"](q, "cp", sha))
        self.assertFalse(mod["validate_request"](q, "other", sha))
        with self.assertRaises(ValueError):
            mod["validate_request"](q, "cp", "2" * 40)
        with self.assertRaises(ValueError):
            mod["validate_request"]({**q, "terms":[""]}, "cp", sha)

    def test_active_request_real_registry_or_explicit_skip(self):
        result = mod["run_request"](ROOT)
        self.assertIn(result["status"], {"PASS", "STALE_CHECKPOINT", "NO_REQUEST"})
        if result["status"] == "PASS":
            view = json.loads((ROOT / mod["VIEW"]).read_bytes())
            self.assertEqual(result["records"], view["counts"]["total_sources"])
            self.assertEqual(result["files"], view["counts"]["shards"] + 1)
            self.assertEqual(result["checkpoint_id"], view["checkpoint"]["id"])
            q = json.loads((ROOT / mod["REQUEST"]).read_bytes())
            self.assertEqual(set(result["per_term_matching_files"]), set(q["terms"]))
            self.assertEqual(result["registry_manifest_blob_sha"], q["manifest_blob_sha"])


    def test_ledger_dependency_inventory_for_storage_migration(self):
        """Read-only exact-HEAD static inventory; no storage or validation changes."""
        import subprocess

        revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                                  capture_output=True, text=True)
        if revision.returncode:
            self.skipTest("dependency inventory requires a Git checkout")
        head = revision.stdout.strip()

        def grep_paths(terms):
            args = ["git", "grep", "-I", "-l", "-F"]
            for term in terms:
                args.extend(["-e", term])
            args.extend([head, "--"])
            proc = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
            self.assertIn(proc.returncode, (0, 1), proc.stderr)
            prefix = head + ":"
            return sorted(line[len(prefix):] for line in proc.stdout.splitlines()
                          if line.startswith(prefix))

        groups = {
            "ledger_path_or_schema": [
                "RESEARCH-OMISSION-RISK-LEDGER-R1.json",
                "TIANWEN-RESEARCH-OMISSION-RISK-LEDGER-R1",
            ],
            "ledger_fields": ["checkpoint_log", "reviewed_state_version",
                              "source_focus_count", "record_statuses("],
            "verifier_entrypoint": ["verify-research-omission-risk-ledger-r1.py"],
            "focus_history_consumers": ["current_focus", "source_focus_count",
                                        "latest_research_focus_prefix"],
        }
        report = {"head": head, "scope": "ALL_TRACKED_TEXT_STATIC_LITERAL_REFERENCES"}
        for key, terms in groups.items():
            paths = grep_paths(terms)
            # Evidence documents and JSON data beneath docs/ are not executable
            # readers; retain counts and identify every other matching file.
            evidence = [p for p in paths if p.startswith("docs/") and
                        Path(p).suffix.lower() in {".json", ".md", ".txt"}]
            executable_or_config = [p for p in paths if p not in evidence]
            report[key] = {
                "total": len(paths), "docs_data_count": len(evidence),
                "other_paths": executable_or_config,
            }
        direct = report["ledger_path_or_schema"]["other_paths"]
        self.assertIn("scripts/project-context-r2.py", direct)
        self.assertIn("scripts/verify-research-omission-risk-ledger-r1.py", direct)
        self.assertIn(".github/workflows/verify-research-omission-continuity.yml", direct)
        focus_paths = report["focus_history_consumers"]["other_paths"]
        self.assertIn("scripts/project-context-r2.py", focus_paths)
        self.assertIn("scripts/verify-project-continuity-state-r1.py", focus_paths)
        self.assertIn("scripts/verify-research-omission-risk-ledger-r1.py", focus_paths)
        state_path = "docs/PROJECT-CURRENT-STATE-R1.json"
        raw = subprocess.run(["git", "show", head + ":" + state_path], cwd=ROOT,
                             capture_output=True, check=True).stdout
        state = json.loads(raw)
        focus = state["historical_audit"]["current_focus"]
        self.assertIsInstance(focus, list)
        self.assertTrue(focus)
        self.assertTrue(all(isinstance(entry, str) for entry in focus))
        report["focus_history_baseline"] = {
            "state_bytes": len(raw),
            "state_codepoints": len(raw.decode("utf-8")),
            "entries": len(focus),
            "compact_focus_codepoints": len(json.dumps(focus, ensure_ascii=False, separators=(",", ":"))),
            "latest_focus_codepoints": len(focus[-1]),
            "next_codepoints": len(state["research_execution_strategy"]["next_deliverable"]),
            "scope": "STATIC_INVENTORY_ONLY_DYNAMIC_READERS_AND_WRITERS_REQUIRE_REVIEW",
        }
        print("TIANWEN_LEDGER_DEPENDENCY_INVENTORY " +
              json.dumps(report, ensure_ascii=False, separators=(",", ":")), flush=True)


    def test_pending_r8_admission_replays_existing_full_gates(self):
        """Verify the exact bounded candidate in an isolated local checkout overlay."""
        import os
        import subprocess
        import tempfile

        prep = runpy.run_path(str(ROOT / "scripts/prepare-tianwen-r8-admission.py"))
        current = json.loads((ROOT / mod["PATHS"]["state"]).read_bytes())
        manifest = json.loads((ROOT / mod["PATHS"]["manifest"]).read_bytes())
        if any(x["path"] == prep["SHARD"] for x in manifest["shards"]):
            self.assertGreaterEqual(tuple(map(int, current["schema_version"].split("."))), (1, 1588, 0))
            return  # The exact pending transaction no longer applies.
        # If it is still pending, all pins must hold; no silent rebase.
        replacements = prep["prepare"](ROOT)
        original_ledger = (ROOT / mod["PATHS"]["ledger"]).read_bytes()
        tracked = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT,
                                 capture_output=True, check=True).stdout.split(b"\0")
        with tempfile.TemporaryDirectory(prefix="tianwen-r8-", dir=ROOT.parent) as temp:
            candidate = Path(temp)
            # Hardlink the tracked inputs only; never write a linked original.
            # Replace changed paths by unlinking the local link first.
            for entry in tracked:
                if not entry:
                    continue
                path = os.fsdecode(entry)
                source = ROOT / path
                if source.is_symlink():
                    self.fail("unexpected symlink in pinned checkout: " + path)
                target = candidate / path
                target.parent.mkdir(parents=True, exist_ok=True)
                os.link(source, target)
            for path, raw in replacements.items():
                target = candidate / path
                target.unlink()
                target.write_bytes(raw)
            reports = {}
            for script, extra in [
                ("scripts/verify-project-continuity-state-r1.py", []),
                ("scripts/verify-historical-source-registry-extensions-r1.py", []),
                ("scripts/verify-research-omission-risk-ledger-r1.py", []),
                ("scripts/project-context-r2.py", ["verify"]),
                ("scripts/project-context-r2.py", ["request"]),
            ]:
                proc = subprocess.run(["python", str(candidate / script), *extra],
                                      cwd=candidate, capture_output=True, text=True, timeout=60)
                self.assertEqual(proc.returncode, 0, proc.stdout[-2000:] + proc.stderr[-3000:])
                result = json.loads(proc.stdout.strip().splitlines()[-1])
                expected = "STALE_CHECKPOINT" if extra == ["request"] else "PASS"
                # The original omission verifier intentionally reports "result";
                # other gates report "status". Keep both contracts unchanged.
                field = ("result" if script == "scripts/verify-research-omission-risk-ledger-r1.py"
                         else "status")
                self.assertEqual(result[field], expected, f"{script}: {result}")
                reports[script + " " + " ".join(extra)] = result[field]
            self.assertEqual((ROOT / mod["PATHS"]["ledger"]).read_bytes(), original_ledger)
            candidate_ledger = json.loads((candidate / mod["PATHS"]["ledger"]).read_bytes())
            self.assertEqual(len(candidate_ledger["issues"]), 59)
            self.assertEqual(len(candidate_ledger["checkpoint_log"]), 1019)
            self.assertEqual(candidate_ledger["checkpoint_log"][:-1], json.loads(original_ledger)["checkpoint_log"])
            print("TIANWEN_R8_PREPARED_REPLAY " + json.dumps({
                "status": "PASS_PREPARED_NOT_PUBLISHED",
                "gates": reports,
                "replacement_bytes": {p: len(raw) for p, raw in replacements.items()},
                "candidate_blob_sha": {p: prep["blob_sha"](raw) for p, raw in replacements.items()},
            }, ensure_ascii=False, separators=(",", ":")), flush=True)


    def test_pending_r9_zhu_siben_admission_preflight(self):
        """Read-only real-checkout preflight; never publish from a test."""
        import os
        import subprocess
        import tempfile
        prep = runpy.run_path(str(ROOT / "scripts/prepare-tianwen-r9-zhu-siben-admission.py"))
        manifest = json.loads((ROOT / mod["PATHS"]["manifest"]).read_bytes())
        if any(x["path"] == prep["SHARD"] for x in manifest["shards"]):
            return
        replacements = prep["prepare"](ROOT)
        original = (ROOT / mod["PATHS"]["ledger"]).read_bytes()
        tracked = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT,
                                 capture_output=True, check=True).stdout.split(b"\0")
        with tempfile.TemporaryDirectory(prefix="tianwen-r9-", dir=ROOT.parent) as temp:
            candidate = Path(temp)
            for entry in tracked:
                if not entry:
                    continue
                path = os.fsdecode(entry)
                source = ROOT / path
                self.assertFalse(source.is_symlink())
                target = candidate / path
                target.parent.mkdir(parents=True, exist_ok=True)
                os.link(source, target)
            for path, raw in replacements.items():
                target = candidate / path
                target.unlink()
                target.write_bytes(raw)
            for script, args in [
                ("scripts/verify-project-continuity-state-r1.py", []),
                ("scripts/verify-historical-source-registry-extensions-r1.py", []),
                ("scripts/verify-research-omission-risk-ledger-r1.py", []),
                ("scripts/project-context-r2.py", ["verify"]),
                ("scripts/project-context-r2.py", ["request"]),
                ("scripts/verify-g893-cross-ledger-live-stage-12xw.py", []),
                ("scripts/verify-ncl03130-solar-d4-d30-prefix-geometry-13eh.py", []),
            ]:
                proc = subprocess.run(["python", str(candidate / script), *args],
                                      cwd=candidate, capture_output=True, text=True, timeout=60)
                self.assertEqual(proc.returncode, 0, script + ": " + proc.stdout[-2000:] + proc.stderr[-2000:])
                if args == ["request"]:
                    self.assertEqual(json.loads(proc.stdout.strip().splitlines()[-1])["status"], "STALE_CHECKPOINT")
            self.assertEqual((ROOT / mod["PATHS"]["ledger"]).read_bytes(), original)
            result = json.loads((candidate / mod["PATHS"]["ledger"]).read_bytes())
            self.assertEqual(len(result["issues"]), 59)
            self.assertEqual(result["checkpoint_log"][:-1], json.loads(original)["checkpoint_log"])
            self.assertEqual(len(result["checkpoint_log"]), 1020)
            print("TIANWEN_R9_PREPARED_REPLAY " + json.dumps({
                "status": "PASS_PREPARED_NOT_PUBLISHED",
                "candidate_blob_sha": {p: mod["blob_sha"](raw) for p, raw in replacements.items()},
                "replacement_bytes": {p: len(raw) for p, raw in replacements.items()},
                "registered_sources_after_candidate": 1510,
                "shards_after_candidate": 281
            }, ensure_ascii=False, separators=(",", ":")), flush=True)

    def test_pending_r10_admission_preflight(self):
        """Read-only real-checkout preflight; never publish from a test."""
        import os
        import subprocess
        import tempfile
        prep = runpy.run_path(str(ROOT / "scripts/prepare-tianwen-r10-admission.py"))
        manifest = json.loads((ROOT / mod["PATHS"]["manifest"]).read_bytes())
        if any(x["path"] == prep["SHARD"] for x in manifest["shards"]):
            return
        replacements = prep["prepare"](ROOT)
        original = (ROOT / mod["PATHS"]["ledger"]).read_bytes()
        tracked = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT,
                                 capture_output=True, check=True).stdout.split(b"\0")
        with tempfile.TemporaryDirectory(prefix="tianwen-r10-", dir=ROOT.parent) as temp:
            candidate = Path(temp)
            for entry in tracked:
                if not entry:
                    continue
                path = os.fsdecode(entry)
                source = ROOT / path
                self.assertFalse(source.is_symlink())
                target = candidate / path
                target.parent.mkdir(parents=True, exist_ok=True)
                os.link(source, target)
            for path, raw in replacements.items():
                target = candidate / path
                target.unlink()
                target.write_bytes(raw)
            for script, args in [
                ("scripts/verify-project-continuity-state-r1.py", []),
                ("scripts/verify-historical-source-registry-extensions-r1.py", []),
                ("scripts/verify-research-omission-risk-ledger-r1.py", []),
                ("scripts/project-context-r2.py", ["verify"]),
                ("scripts/project-context-r2.py", ["request"]),
                ("scripts/verify-g893-cross-ledger-live-stage-12xw.py", []),
                ("scripts/verify-ncl03130-solar-d4-d30-prefix-geometry-13eh.py", []),
            ]:
                proc = subprocess.run(["python", str(candidate / script), *args],
                                      cwd=candidate, capture_output=True, text=True, timeout=60)
                self.assertEqual(proc.returncode, 0, script + ": " + proc.stdout[-2000:] + proc.stderr[-2000:])
                if args == ["request"]:
                    self.assertEqual(json.loads(proc.stdout.strip().splitlines()[-1])["status"], "STALE_CHECKPOINT")
            self.assertEqual((ROOT / mod["PATHS"]["ledger"]).read_bytes(), original)
            result = json.loads((candidate / mod["PATHS"]["ledger"]).read_bytes())
            self.assertEqual(len(result["issues"]), 59)
            self.assertEqual(result["checkpoint_log"][:-1], json.loads(original)["checkpoint_log"])
            self.assertEqual(len(result["checkpoint_log"]), 1021)
            print("TIANWEN_R10_PREPARED_REPLAY " + json.dumps({
                "status": "PASS_PREPARED_NOT_PUBLISHED",
                "candidate_blob_sha": {p: mod["blob_sha"](raw) for p, raw in replacements.items()},
                "replacement_bytes": {p: len(raw) for p, raw in replacements.items()},
                "registered_sources_after_candidate": 1519,
                "shards_after_candidate": 282
            }, ensure_ascii=False, separators=(",", ":")), flush=True)


    def test_xuansou_reflection_axis_research_replay(self):
        result = runpy.run_path(str(ROOT / "scripts/replay-tianwen-xuansou-reflection-axis-r1.py"))["replay"]()
        self.assertEqual(result["status"], "PASS_RECEIVED_TEXT_CONDITIONAL_REPLAY")
        self.assertEqual(result["rows"], 146)
        self.assertEqual(result["both_equal"], 5)
        self.assertFalse(result["ancient_glyph_authority"])
        print("TIANWEN_XUANSOU_AXIS_REPLAY " + json.dumps(result, ensure_ascii=False), flush=True)


    def test_xuansou_transformation_crosswalk_research_replay(self):
        result = runpy.run_path(str(ROOT / "scripts/replay-tianwen-xuansou-transformation-crosswalk-r1.py"))["replay"]()
        self.assertEqual(result["status"], "PASS_CONDITIONAL_RECEIVED_CROSSWALK")
        self.assertEqual(result["yao_cells"], 100)
        self.assertTrue(result["cyclic_permutation"])
        self.assertFalse(result["ancient_glyph_authority"])
        print("TIANWEN_XUANSOU_TRANSFORMATION_REPLAY " + json.dumps(result, ensure_ascii=False), flush=True)

if __name__ == "__main__":
    unittest.main()
