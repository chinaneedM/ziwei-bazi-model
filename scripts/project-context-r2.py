#!/usr/bin/env python3
"""Derived, bounded recovery view and exhaustive literal registry search.
The R1 files and existing verifiers remain authoritative."""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import runpy
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATHS = {
    "state": "docs/PROJECT-CURRENT-STATE-R1.json",
    "ledger": "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json",
    "manifest": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json",
    "root": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
    "matrix": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-MATRIX-R1.json",
    "graph": "docs/TRANSMISSION-GENEALOGY-GRAPH-R1.json",
}
VIEW = "docs/PROJECT-RECOVERY-VIEW-R2.json"
MAX_VIEW_BYTES = 12000
NEXT_PREVIEW_VERSION = (1, 1639, 0)
NEXT_PREVIEW_HEAD = 320
NEXT_PREVIEW_TAIL = 480
NEXT_PREVIEW_SEPARATOR = "\n[... PREVIEW ONLY: consult full canonical next_deliverable ...]\n"
MAX_STARTUP_BYTES = 16000
GOVERNING_PATHS = (
    "docs/PROJECT-CONTINUITY-PROTOCOL-R1.md",
    "docs/PROJECT-CONTINUITY-PROTOCOL-R2.md",
    "docs/FUSION-CHART-RESEARCH-AUTHORITY-POLICY-R1.md",
    "docs/TIANWEN-SYSTEM-CHARTER-R1.md",
    "docs/TRANSMISSION-GENEALOGY-PROTOCOL-R1.md",
    "docs/TIANWEN-HISTORY-TRANSMISSION-BREADTH-FIRST-ROADMAP-R1.md",
)

class SnapshotBlobError(ValueError):
    def __init__(self, path, sha=None):
        self.path = path
        self.sha = sha
        self.reason = "BLOB_UNAVAILABLE" if sha else "SNAPSHOT_PATH_MISSING"
        super().__init__(
            "pinned Git blob unreadable" if sha else
            "required path missing or not a regular blob in the pinned tree"
        )

def need(condition, message):
    if not condition:
        raise ValueError(message)

def blob_sha(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()

def next_projection(version, full):
    """Preserve all historical projection bytes; bound only the future view.
    The state field itself is never modified by this function.
    """
    need(isinstance(full, str), "next_deliverable must be a string")
    version_parts = tuple(map(int, version.split(".")))
    if version_parts < NEXT_PREVIEW_VERSION or len(full) <= NEXT_PREVIEW_HEAD + NEXT_PREVIEW_TAIL:
        return {"next_deliverable": full}
    return {
        "next_deliverable": full[:NEXT_PREVIEW_HEAD] + NEXT_PREVIEW_SEPARATOR + full[-NEXT_PREVIEW_TAIL:],
        "next_deliverable_projection": {
            "mode": "HEAD_TAIL_PREVIEW",
            "canonical_path": PATHS["state"],
            "field": "research_execution_strategy.next_deliverable",
            "full_codepoints": len(full),
            "full_utf8_bytes": len(full.encode("utf-8")),
            "full_sha256": hashlib.sha256(full.encode("utf-8")).hexdigest(),
            "head_codepoints": NEXT_PREVIEW_HEAD,
            "tail_codepoints": NEXT_PREVIEW_TAIL,
            "omitted_codepoints": len(full) - NEXT_PREVIEW_HEAD - NEXT_PREVIEW_TAIL,
        },
    }

def project(data, bindings):
    s, l, m, root, x, g = (data[k] for k in PATHS)
    ha, rs = s["historical_audit"], s["research_execution_strategy"]
    allowed = {"OPEN", "BLOCKED_SOURCE_ACCESS", "RESOLVED_WITH_EVIDENCE"}
    need(all(q["status"] in allowed for q in l["issues"]), "unknown issue status")
    opened = [q for q in l["issues"] if q["status"] != "RESOLVED_WITH_EVIDENCE"]
    p0 = [q for q in opened if q["priority"] == "P0"]
    cp = l["checkpoint_log"][-1]
    need(l["binding"]["reviewed_state_version"] == s["schema_version"], "ledger/state version")
    need(l["binding"]["source_focus_count"] == len(ha["current_focus"]), "focus/ledger count")
    need(ha["research_omission_guard"]["open_issues"] == len(opened), "open issue count")
    need(ha["research_omission_guard"]["reviewed_state_version"] == s["schema_version"], "guard version")
    need(cp["state_version"] == s["schema_version"], "latest checkpoint version")
    need(m["root_registry_blob_sha"] == bindings[PATHS["root"]], "root registry binding")
    need(len(root["sources"]) == m["root_source_count"] == ha["external_source_registry_root_count"], "root source count")
    need(sum(i["source_count"] for i in m["shards"]) == m["extension_source_count"] == ha["external_source_registry_extension_count"], "extension count")
    need(m["root_source_count"] + m["extension_source_count"] == m["combined_source_count"] == ha["external_source_registry_total_unique_count"], "source total")
    need(ha["row_count"] == len(x["rows"]) and ha["audited_row_count"] == len(x["audited_row_ids"]), "matrix count")
    f = ha["current_focus"][-1]
    return {
        "schema": "TIANWEN-CONTEXT-RECOVERY-VIEW-R2",
        "authority": "DERIVED_ONLY",
        "bindings": bindings,
        "state_version": s["schema_version"],
        "stage": s["current_stage"],
        "invariants": s["invariants"],
        "counts": {
            "matrix_rows": len(x["rows"]), "matrix_audited": len(x["audited_row_ids"]),
            "root_sources": len(root["sources"]), "extension_sources": m["extension_source_count"],
            "total_sources": m["combined_source_count"], "shards": len(m["shards"]),
            "graph_nodes": len(g["nodes"]), "graph_edges": len(g["edges"]),
            "open_issues": len(opened), "p0": len(p0),
        },
        "phase": rs["phase"],
        **next_projection(s["schema_version"], rs["next_deliverable"]),
        "latest_matrix_batch": ha["latest_batch_doc"],
        "latest_breadth_batch": rs["latest_breadth_batch_doc"],
        "checkpoint": {"id": cp["id"], "evidence_refs": cp["evidence_refs"]},
        "focus": {"index": len(ha["current_focus"]) - 1, "text": f[:1600], "truncated": len(f) > 1600},
        "p0": [{k: q[k] for k in ("id", "title", "status", "next_action")} for q in p0],
    }

def project_bytes(raw):
    bindings = {p: blob_sha(raw[k]) for k, p in PATHS.items()}
    return project({k: json.loads(v) for k, v in raw.items()}, bindings)

def make_view(root, *, ledger_shadow_parts=None):
    # Explicit test-only shadow; the canonical R1 bytes remain authoritative.
    raw = {k: (root / p).read_bytes() for k, p in PATHS.items()
           if k != "ledger" or ledger_shadow_parts is None}
    if ledger_shadow_parts is not None:
        reader = runpy.run_path(str(Path(__file__).resolve().with_name("ledger-storage-probe-r1.py")))
        raw["ledger"] = reader["read_shadow_ledger"](root, Path(ledger_shadow_parts))
    return project_bytes(raw)

def encode(view):
    raw = (json.dumps(view, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    need(len(raw) <= MAX_VIEW_BYTES, "view budget exceeded; use canonical/paged fallback, never omit P0")
    return raw

def verify_view(root):
    expected = make_view(root)
    actual = (root / VIEW).read_bytes()
    need(len(actual) <= MAX_VIEW_BYTES, "stored view exceeds budget")
    need(json.loads(actual) == expected, "stale or inaccurate recovery view")
    encode(expected)
    return {"status": "PASS", "bytes": len(actual), "state_version": expected["state_version"], "counts": expected["counts"]}

def git(root, *args):
    return subprocess.check_output(
        ["git", "--no-replace-objects", "--literal-pathspecs", "-C", str(root), *args],
        stderr=subprocess.PIPE,
    )

def commit_tree(root, commit):
    need(re.fullmatch(r"[0-9a-f]{40}", commit), "expected a full commit SHA")
    actual, tree = git(root, "rev-parse", f"{commit}^{{commit}}", f"{commit}^{{tree}}").decode("ascii").splitlines()
    need(actual == commit, "expected a commit SHA, not a tag object")
    return tree

def tree_blobs(root, tree, paths):
    if not paths:
        return {}
    records = git(root, "ls-tree", "-rz", tree, "--", *paths).split(b"\0")
    blobs = {}
    for row in filter(None, records):
        metadata, path = row.decode("utf-8").split("\t", 1)
        mode, kind, sha = metadata.split()
        if kind == "blob" and mode in {"100644", "100755"}:
            blobs[path] = sha
    return blobs

def snapshot_sha(blobs, path):
    try:
        return blobs[path]
    except KeyError as err:
        raise SnapshotBlobError(path) from err

def read_git_blob(root, blobs, path):
    sha = snapshot_sha(blobs, path)
    try:
        return git(root, "cat-file", "blob", sha)
    except subprocess.CalledProcessError as err:
        raise SnapshotBlobError(path, sha) from err

def read_pinned_ledger(root, blobs, *, ledger_shadow_parts=None):
    """Read exact historical ledger bytes, independent of the worktree.

    Shadow parts can only be tested against the pinned regular Git blob.
    This is a compatibility contract, not a new authority or fallback.
    """
    path = PATHS["ledger"]
    raw = read_git_blob(root, blobs, path)
    need(blob_sha(raw) == snapshot_sha(blobs, path),
         "historical ledger bytes differ from Git tree")
    if ledger_shadow_parts is not None:
        reader = runpy.run_path(str(Path(__file__).resolve().with_name("ledger-storage-probe-r1.py")))
        return reader["verify_shadow_bytes"](raw, Path(ledger_shadow_parts))
    return raw


def read_revision_ledger(root, commit, *, ledger_shadow_parts=None):
    tree = commit_tree(root, commit)
    if git(root, "ls-tree", "-z", tree, "--", LEDGER_STORAGE_BINDING, LEDGER_STORAGE_PARTS):
        raw = read_sharded_revision_ledger(root, commit)
        if ledger_shadow_parts is not None:
            reader = runpy.run_path(str(Path(__file__).resolve().with_name("ledger-storage-probe-r1.py")))
            return reader["verify_shadow_bytes"](raw, Path(ledger_shadow_parts))
        return raw
    blobs = tree_blobs(root, tree, (PATHS["ledger"],))
    return read_pinned_ledger(root, blobs, ledger_shadow_parts=ledger_shadow_parts)


# Proposed fixed storage layout, exercised only in isolated Git fixtures.
# Neither the current recovery path nor the production authority is switched.
LEDGER_STORAGE_BINDING = "docs/RESEARCH-OMISSION-RISK-LEDGER-STORAGE-R1.json"
LEDGER_STORAGE_PARTS = "docs/RESEARCH-OMISSION-RISK-LEDGER-PARTS-R1"
LEDGER_STORAGE_SCHEMA = "TIANWEN-LEDGER-STORAGE-BINDING-R1"


def prepare_ledger_storage_payload(raw):
    """Prepare fixed-path bounded storage blobs; never modify a checkout.

    Input is the exact logical ledger bytes supplied by an already verified
    transaction. This does not validate or authorize research changes.
    """
    import tempfile
    probe = runpy.run_path(str(Path(__file__).resolve().with_name("ledger-storage-probe-r1.py")))
    with tempfile.TemporaryDirectory(prefix="tianwen-prepare-storage-") as temp:
        parts = Path(temp) / "parts"
        manifest = probe["split"](raw, parts)
        need(probe["reconstruct"](parts, probe["digest"](raw)) == raw,
             "prepared storage failed exact reconstruction")
        payload = {LEDGER_STORAGE_PARTS + "/" + p.name: p.read_bytes()
                   for p in sorted(parts.iterdir())}
        binding = {
            "schema": LEDGER_STORAGE_SCHEMA,
            "manifest_blob_sha": blob_sha(payload[LEDGER_STORAGE_PARTS + "/manifest.json"]),
            "ledger_blob_sha": blob_sha(raw),
            "ledger_sha256": probe["digest"](raw),
            "ledger_bytes": len(raw),
        }
        payload[LEDGER_STORAGE_BINDING] = probe["encode"](binding)
    need(all(0 < len(v) <= probe["MAX_PART"] for v in payload.values()),
         "prepared storage blob exceeds budget")
    return payload


def read_sharded_revision_ledger(root, commit):
    """Experimental pinned-tree reconstruction without the legacy blob.

    The separate binding record commits the manifest and logical ledger
    identity. Every input is a regular blob from one exact Git tree.
    This does not by itself authorize a change of ledger contents: the
    migration must separately prove equality/forward-only against its parent.
    """
    import tempfile
    tree = commit_tree(root, commit)
    legacy = PATHS["ledger"]
    need(not git(root, "ls-tree", "-z", tree, "--", legacy),
         "dual ledger storage is forbidden")
    paths = (LEDGER_STORAGE_BINDING, LEDGER_STORAGE_PARTS)
    blobs = {}
    for row in filter(None, git(root, "ls-tree", "-rz", tree, "--", *paths).split(b"\0")):
        metadata, path = row.decode("utf-8").split("\t", 1)
        mode, kind, sha = metadata.split()
        need(mode in {"100644", "100755"} and kind == "blob",
             "non-regular ledger storage entry")
        need(path not in blobs, "duplicate ledger storage entry")
        blobs[path] = sha

    def checked(path):
        raw = read_git_blob(root, blobs, path)
        need(blob_sha(raw) == blobs[path], "ledger storage Git blob mismatch")
        return raw

    probe = runpy.run_path(str(Path(__file__).resolve().with_name("ledger-storage-probe-r1.py")))
    binding = probe["decode"](checked(LEDGER_STORAGE_BINDING))
    need(set(binding) == {"schema", "manifest_blob_sha", "ledger_blob_sha", "ledger_sha256", "ledger_bytes"}
         and binding["schema"] == LEDGER_STORAGE_SCHEMA, "ledger storage binding schema")
    for key in ("manifest_blob_sha", "ledger_blob_sha"):
        need(isinstance(binding[key], str) and re.fullmatch(r"[0-9a-f]{40}", binding[key]),
             "invalid ledger Git binding")
    need(isinstance(binding["ledger_sha256"], str) and re.fullmatch(r"[0-9a-f]{64}", binding["ledger_sha256"])
         and type(binding["ledger_bytes"]) is int and binding["ledger_bytes"] > 0, "invalid logical ledger binding")
    prefix = LEDGER_STORAGE_PARTS + "/"
    manifest_path = prefix + "manifest.json"
    manifest_raw = checked(manifest_path)
    need(blob_sha(manifest_raw) == binding["manifest_blob_sha"], "manifest differs from independent binding")
    manifest = probe["decode"](manifest_raw)
    need(isinstance(manifest.get("parts"), list), "invalid ledger part list")
    names = ["manifest.json"] + [f"part-{n:04d}.json" for n in range(len(manifest["parts"]))]
    need(set(blobs) == {LEDGER_STORAGE_BINDING, *(prefix + name for name in names)},
         "missing or unexpected tracked ledger storage entry")
    with tempfile.TemporaryDirectory(prefix="tianwen-pinned-parts-") as temp:
        destination = Path(temp)
        for name in names:
            (destination / name).write_bytes(checked(prefix + name))
        raw = probe["reconstruct"](destination, binding["ledger_sha256"])
    need(len(raw) == binding["ledger_bytes"] and blob_sha(raw) == binding["ledger_blob_sha"],
         "reconstructed ledger differs from independent logical binding")
    return raw


def verify_first_ledger_migration(root, commit):
    """Experimental storage-only transition gate, never a publisher.

    A single parent with the old authority is mandatory. Do not bundle
    research admissions, policy changes, bootstrap code or unrelated edits
    with the first storage transition. Compare the exact logical bytes,
    not just self-consistent shard hashes or semantic JSON equality.
    """
    tree = commit_tree(root, commit)
    parents = git(root, "rev-list", "--parents", "-n", "1", commit).decode("ascii").split()
    need(len(parents) == 2 and parents[0] == commit,
         "migration requires exactly one available parent")
    parent = parents[1]
    parent_tree = commit_tree(root, parent)
    need(not git(root, "ls-tree", "-z", parent_tree, "--",
                 LEDGER_STORAGE_BINDING, LEDGER_STORAGE_PARTS),
         "parent already contains sharded ledger storage")
    previous = read_revision_ledger(root, parent)
    current = read_sharded_revision_ledger(root, commit)
    need(current == previous, "first storage migration must preserve exact parent ledger bytes")
    unchanged = tuple(p for p in PATHS.values() if p != PATHS["ledger"]) + (VIEW,)
    before = tree_blobs(root, parent_tree, unchanged)
    after = tree_blobs(root, tree, unchanged)
    need(set(before) == set(unchanged) and before == after,
         "migration changed or omitted another authority or recovery view")
    # Ensure the entire transition is storage-only, including unlisted
    # documents, executable modes, workflows and tests.
    changed = set(filter(None, git(root, "diff-tree", "--no-commit-id", "--no-renames",
                                  "--name-only", "-r", "-z", parent, commit).decode("utf-8").split("\0")))
    storage = set(tree_blobs(root, tree, (LEDGER_STORAGE_BINDING, LEDGER_STORAGE_PARTS)))
    need(changed == {PATHS["ledger"], *storage},
         "migration includes non-storage changes or missing storage changes")
    return {
        "status": "PASS_STORAGE_ONLY_TRANSITION",
        "commit": commit, "parent": parent,
        "ledger_blob_sha": blob_sha(current),
        "ledger_bytes": len(current),
        "unchanged_authorities_and_view": len(unchanged),
        "changed_storage_paths": len(changed),
    }


def ledger_storage_mode(root, tree):
    return ("SHARDED" if git(root, "ls-tree", "-z", tree, "--",
                             LEDGER_STORAGE_BINDING, LEDGER_STORAGE_PARTS) else "MONOLITHIC")


def bootstrap_ledger(root, commit):
    """Fixed-path checkout compatibility projection, not a migration writer.

    Refuse mismatched checkout or tracked edits. The old file is created
    exclusively from verified pinned objects; never overwrite existing
    content and never stage, commit, push or select a caller-supplied path.
    """
    tree = commit_tree(root, commit)
    need(git(root, "rev-parse", "HEAD").decode("ascii").strip() == commit,
         "bootstrap requires checkout at exact commit")
    need(not git(root, "status", "--porcelain", "--untracked-files=no"),
         "bootstrap refuses tracked checkout changes")
    mode = ledger_storage_mode(root, tree)
    raw = read_revision_ledger(root, commit)
    target = root / PATHS["ledger"]
    need(target.parent.is_dir() and not target.parent.is_symlink(),
         "invalid ledger projection parent")
    need(not target.is_symlink(), "invalid ledger projection file")
    if mode == "MONOLITHIC":
        need(target.is_file() and target.read_bytes() == raw,
             "worktree ledger differs from pinned monolithic authority")
        action = "VERIFIED_TRACKED_MONOLITH"
    else:
        need(not git(root, "ls-files", "--", PATHS["ledger"]),
             "legacy projection must not be indexed")
        if target.exists():
            need(target.is_file() and target.read_bytes() == raw,
                 "existing legacy projection differs; refuse overwrite")
            action = "VERIFIED_EXISTING_PROJECTION"
        else:
            with target.open("xb") as output:
                output.write(raw)
            action = "CREATED_UNTRACKED_PROJECTION"
    return {"status": "PASS", "mode": mode, "action": action,
            "commit": commit, "ledger_blob_sha": blob_sha(raw), "ledger_bytes": len(raw)}


def recover_commit(root, commit, *, ledger_shadow_parts=None):
    tree = commit_tree(root, commit)
    blobs = tree_blobs(root, tree, PATHS.values())
    raw = {key: (read_revision_ledger(root, commit, ledger_shadow_parts=ledger_shadow_parts)
                 if key == "ledger" else read_git_blob(root, blobs, path))
           for key, path in PATHS.items()}
    if ledger_storage_mode(root, tree) == "SHARDED":
        blobs[PATHS["ledger"]] = blob_sha(raw["ledger"])
    view = project_bytes(raw)
    need(view["bindings"] == blobs, "canonical bytes differ from Git tree or verified logical ledger")
    return view

def focus_history(root, commit, *, term=None, start=0, limit=10, entry=None, offset=0):
    """Bounded access to the unchanged authoritative historical focus array.
    Not a replacement for startup, full NEXT, or continuity gates.
    Index and offset count Unicode code points; literal search is case-sensitive.
    """
    need(type(start) is int and start >= 0, "invalid focus start")
    need(type(limit) is int and 1 <= limit <= 10, "invalid focus limit")
    need(term is None or isinstance(term, str) and 1 <= len(term) <= 200,
         "invalid literal focus term")
    need(type(offset) is int and offset >= 0, "invalid focus offset")
    need(entry is not None or offset == 0, "offset requires entry")
    need(entry is None or (type(entry) is int and entry >= 0 and term is None
                           and start == 0), "invalid focus entry selection")
    tree = commit_tree(root, commit)
    path = PATHS["state"]
    blobs = tree_blobs(root, tree, (path,))
    raw = read_git_blob(root, blobs, path)
    sha = snapshot_sha(blobs, path)
    need(blob_sha(raw) == sha, "focus state bytes differ from Git tree")
    values = json.loads(raw)["historical_audit"]["current_focus"]
    need(isinstance(values, list) and values and all(isinstance(v, str) for v in values),
         "invalid canonical focus array")
    history = json.dumps(values, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    result = {"status": "PASS", "scope": "PINNED_FOCUS_HISTORY_ONLY",
              "commit": commit, "tree": tree, "state_blob_sha": sha,
              "state_bytes": len(raw), "focus_count": len(values),
              "focus_compact_bytes": len(history),
              "focus_sha256": hashlib.sha256(history).hexdigest()}
    def fits():
        raw = json.dumps(result, ensure_ascii=False, separators=(",", ":")) + "\n"
        return len(raw) <= 3000 and len(raw.encode("utf-8")) <= MAX_STARTUP_BYTES

    if entry is not None:
        need(entry < len(values), "focus entry out of range")
        value = values[entry]
        need(offset <= len(value), "focus offset out of range")
        end = min(offset + 800, len(value))
        digest = hashlib.sha256(value.encode("utf-8")).hexdigest()
        while True:
            result.update({"entry": entry, "offset": offset, "end": end,
                           "length": len(value), "text": value[offset:end],
                           "next_offset": end if end < len(value) else None,
                           "entry_sha256": digest})
            if fits():
                break
            need(end - offset > 1, "focus entry page cannot fit budget")
            end = offset + (end - offset) // 2
    else:
        need(start <= len(values), "focus start out of range")
        matches = [i for i, value in enumerate(values)
                   if term is None or term in value]
        pending = [i for i in matches if i >= start]
        page = pending[:limit]
        while True:
            result.update({"term": term, "start": start, "matching_entries": len(matches),
                           "hits": [{"index": i, "length": len(values[i]),
                                     "preview": values[i][:160],
                                     "preview_truncated": len(values[i]) > 160}
                                    for i in page],
                           "next_start": pending[len(page)] if len(pending) > len(page) else None})
            if fits():
                break
            need(len(page) > 1, "focus search page cannot fit budget")
            page.pop()
    need(fits(), "focus output exceeds budget")
    return result


R2_ORIGINAL_PATH = "docs/PROJECT-CONTINUITY-PROTOCOL-R2-STARTUP-FULL-20261214.md"
R2_ORIGINAL_BLOB = "e8fc929cf6b770dd3fd0ba7efdefc4da4249e1b0"


def r2_original_binding(root, tree, current):
    """Optional pinned original-policy archive, not another state authority."""
    r2 = read_git_blob(root, current, GOVERNING_PATHS[1])
    archive = tree_blobs(root, tree, (R2_ORIGINAL_PATH,))
    pointer = R2_ORIGINAL_PATH.rsplit("/", 1)[-1].encode() in r2
    if not pointer and not archive:
        return None  # Older snapshots retain their original startup layout.
    need(pointer and R2_ORIGINAL_PATH in archive, "R2 original archive reference/layout mismatch")
    raw = read_git_blob(root, archive, R2_ORIGINAL_PATH)
    need(blob_sha(raw) == archive[R2_ORIGINAL_PATH] == R2_ORIGINAL_BLOB,
         "R2 original archive identity mismatch")
    return {"path": R2_ORIGINAL_PATH, "blob_sha": R2_ORIGINAL_BLOB,
            "read_on_dependency": True}


def startup_plan(root, commit, previous=None, retained_paths=()):
    retained = set(retained_paths)
    need(previous is not None or not retained, "retained paths require a previous commit")
    tree = commit_tree(root, commit)
    current = tree_blobs(root, tree, (*GOVERNING_PATHS, *PATHS.values(), VIEW))
    original_policy = r2_original_binding(root, tree, current)
    raw = read_git_blob(root, current, VIEW)
    need(len(raw) <= MAX_VIEW_BYTES, "stored view exceeds budget")
    view = json.loads(raw)
    need(view["schema"] == "TIANWEN-CONTEXT-RECOVERY-VIEW-R2"
         and view["authority"] == "DERIVED_ONLY", "invalid recovery view identity")
    need(isinstance(view["p0"], list) and type(view["counts"]["p0"]) is int
         and view["counts"]["p0"] == len(view["p0"]),
         "incomplete P0 projection")
    refs = view["checkpoint"]["evidence_refs"]
    batches = (view["latest_matrix_batch"], view["latest_breadth_batch"])
    need(isinstance(refs, list) and all(isinstance(p, str) for p in refs), "invalid checkpoint references")
    need(all(isinstance(p, str) and p.startswith("docs/") for p in batches), "invalid batch paths")
    evidence = (*batches, *(p.partition("#")[0] for p in refs if p.startswith("docs/")))
    # A preview explicitly requires a canonical state-field read; do not
    # silently consider it the complete backlog. Full input stays pinned.
    projected = view.get("next_deliverable_projection")
    if projected is not None:
        need(projected.get("mode") == "HEAD_TAIL_PREVIEW"
             and projected.get("canonical_path") == PATHS["state"]
             and projected.get("field") == "research_execution_strategy.next_deliverable",
             "invalid next_deliverable projection")
    selected = tuple(dict.fromkeys((*GOVERNING_PATHS, *evidence,
                                    *((PATHS["state"],) if projected is not None else ()))))
    current.update(tree_blobs(root, tree, evidence))
    selected_blobs = {p: snapshot_sha(current, p) for p in selected}
    need(current.get(VIEW) == blob_sha(raw), "recovery view differs from Git tree")
    if ledger_storage_mode(root, tree) == "SHARDED":
        current[PATHS["ledger"]] = blob_sha(read_sharded_revision_ledger(root, commit))
    need(view["bindings"] == {p: snapshot_sha(current, p) for p in PATHS.values()},
         "stale recovery view bindings")

    prior = {}
    comparison = "NO_PREVIOUS_HEAD"
    if previous is not None:
        try:
            prior = tree_blobs(root, commit_tree(root, previous), selected)
            comparison = "EXACT_PREVIOUS_TREE"
        except subprocess.CalledProcessError:
            comparison = "PREVIOUS_TREE_UNAVAILABLE"
    unchanged = [p for p, sha in selected_blobs.items() if prior.get(p) == sha]
    reusable = retained.intersection(unchanged)
    return {
        "status": "LOCAL_BINDINGS_MATCH",
        "head": commit,
        "tree": tree,
        "ci": "VERIFY_EXACT_HEAD_ON_GITHUB",
        "previous_head": previous,
        "comparison": comparison,
        "read_paths": [p for p in selected if p not in reusable],
        "unchanged_paths": unchanged,
        "reusable_paths": [p for p in unchanged if p in reusable],
        "view": view,
        **({"r2_original_policy": original_policy} if original_policy is not None else {}),
    }

def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for child in value:
            yield from strings(child)
    elif isinstance(value, dict):
        for key, child in value.items():
            yield key
            yield from strings(child)

def matching_terms(raw, obj, terms):
    # Exact, case-sensitive raw JSON or decoded individual strings/keys.
    # No normalization, no fuzzy or semantic identity claim.
    texts = [raw, *strings(obj)]
    return [q for q in terms if any(q in t for t in texts)]

def scan_registry(root, terms, limit=20):
    need(terms and all(isinstance(q, str) and q for q in terms), "nonempty search terms required")
    need(1 <= limit <= 100, "limit must be 1..100")
    # Reuse the full R1 source gate, including evidence and global unique IDs.
    verified = runpy.run_path(str(root / "scripts/verify-historical-source-registry-extensions-r1.py"))["verify"](root)
    manifest = json.loads((root / PATHS["manifest"]).read_bytes())
    specs = [{"path": PATHS["root"], "blob_sha": manifest["root_registry_blob_sha"], "source_count": manifest["root_source_count"]}, *manifest["shards"]]
    hits, totals, records = [], {q: 0 for q in terms}, 0
    total_hits = 0
    for spec in specs:
        raw = (root / spec["path"]).read_bytes()
        need(blob_sha(raw) == spec["blob_sha"], "source changed during search: " + spec["path"])
        obj = json.loads(raw)
        need(len(obj["sources"]) == spec["source_count"], "source count changed")
        records += len(obj["sources"])
        found = matching_terms(raw.decode("utf-8"), obj, terms)
        if found:
            total_hits += 1
            for term in found:
                totals[term] += 1
            if len(hits) < limit:
                hits.append({"path": spec["path"], "blob_sha": spec["blob_sha"], "terms": found})
    need(records == verified["combined_source_count"], "incomplete registry scan")
    return {"status": "PASS", "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY", "files": len(specs), "records": records, "matching_files": total_hits, "per_term_matching_files": totals, "hits": hits, "truncated": total_hits > len(hits)}


REQUEST = "docs/PROJECT-REGISTRY-QUERY-R2.json"

def validate_request(q, checkpoint_id, manifest_sha):
    fields = {"schema", "query_id", "checkpoint_id", "manifest_blob_sha", "terms", "limit"}
    need(isinstance(q, dict) and set(q) == fields and q["schema"] == "TIANWEN-REGISTRY-QUERY-REQUEST-R2", "invalid request schema")
    for key in ("query_id", "checkpoint_id"):
        need(isinstance(q[key], str) and 0 < len(q[key]) <= 120, "invalid request identity")
    terms = q["terms"]
    need(isinstance(terms, list) and 0 < len(terms) <= 24 and all(isinstance(t, str) and 0 < len(t) <= 256 for t in terms), "invalid request terms")
    need(len(set(terms)) == len(terms), "duplicate request terms")
    need(type(q["limit"]) is int and 1 <= q["limit"] <= 20, "request limit must be 1..20")
    need(isinstance(q["manifest_blob_sha"], str) and len(q["manifest_blob_sha"]) == 40 and all(c in "0123456789abcdef" for c in q["manifest_blob_sha"]), "invalid request manifest SHA")
    if q["checkpoint_id"] != checkpoint_id:
        return False
    need(q["manifest_blob_sha"] == manifest_sha, "active request manifest changed; refresh request")
    return True

def run_request(root):
    target = root / REQUEST
    if not target.exists():
        return {"status": "NO_REQUEST"}
    raw = target.read_bytes()
    need(len(raw) <= 8192, "request budget exceeded")
    q = json.loads(raw)
    verify_view(root)
    view = json.loads((root / VIEW).read_bytes())
    manifest_sha = blob_sha((root / PATHS["manifest"]).read_bytes())
    if not validate_request(q, view["checkpoint"]["id"], manifest_sha):
        return {"status": "STALE_CHECKPOINT", "query_id": q["query_id"], "request_blob_sha": blob_sha(raw)}
    result = scan_registry(root, q["terms"], q["limit"])
    return {"query_id": q["query_id"], "checkpoint_id": q["checkpoint_id"], "request_blob_sha": blob_sha(raw), "registry_manifest_blob_sha": manifest_sha, **result}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("build")
    sub.add_parser("verify")
    bootstrap = sub.add_parser("bootstrap-ledger", help="verify pinned checkout and prepare only the legacy ledger path")
    bootstrap.add_argument("--head", required=True)
    recover = sub.add_parser("recover", help="project the canonical inputs without using the stored view")
    recover.add_argument("--head", help="read canonical blobs at this full commit SHA")
    startup = sub.add_parser("startup", help="check recovery bindings and plan reads against a pinned Git tree")
    startup.add_argument("--head", required=True, help="full commit SHA freshly identified on GitHub")
    startup.add_argument("--previous-head", help="full commit SHA already read in this conversation")
    startup.add_argument("--retained-path", action="append", default=[],
                         help="repeat for previous paths whose required content is still available")
    focus = sub.add_parser("focus-history", help="read bounded historical focus at a pinned commit")
    focus.add_argument("--head", required=True)
    focus.add_argument("--term")
    focus.add_argument("--start", type=int, default=0)
    focus.add_argument("--limit", type=int, default=10)
    focus.add_argument("--entry", type=int)
    focus.add_argument("--offset", type=int, default=0)
    sub.add_parser("request")
    scan = sub.add_parser("search")
    scan.add_argument("terms", nargs="+")
    scan.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()
    try:
        if args.action == "build":
            view = make_view(args.root)
            (args.root / VIEW).write_bytes(encode(view))
            result = verify_view(args.root)
        elif args.action == "verify":
            result = verify_view(args.root)
        elif args.action == "bootstrap-ledger":
            result = bootstrap_ledger(args.root, args.head)
        elif args.action == "recover":
            view = make_view(args.root) if args.head is None else recover_commit(args.root, args.head)
            sys.stdout.buffer.write(encode(view))
            return 0
        elif args.action == "startup":
            plan = startup_plan(args.root, args.head, args.previous_head, args.retained_path)
            raw = (json.dumps(plan, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
            need(len(raw) <= MAX_STARTUP_BYTES, "startup plan exceeds budget; use paged canonical recovery")
            sys.stdout.buffer.write(raw)
            return 0
        elif args.action == "focus-history":
            result = focus_history(args.root, args.head, term=args.term, start=args.start,
                                   limit=args.limit, entry=args.entry, offset=args.offset)
            sys.stdout.buffer.write((json.dumps(result, ensure_ascii=False,
                                    separators=(",", ":")) + "\n").encode("utf-8"))
            return 0
        elif args.action == "request":
            result = run_request(args.root)
        else:
            result = scan_registry(args.root, args.terms, args.limit)
        print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
        return 0
    except SnapshotBlobError as err:
        print(json.dumps({"status": "FAIL", "reason": err.reason, "error": str(err),
                          "path": err.path, "blob_sha": err.sha}, ensure_ascii=False))
        return 1
    except subprocess.CalledProcessError:
        print(json.dumps({"status": "FAIL", "error": "pinned Git object unreadable; check the commit and local object availability"}))
        return 1
    except (OSError, ValueError, KeyError, TypeError, IndexError) as err:
        print(json.dumps({"status": "FAIL", "error": str(err)}, ensure_ascii=False))
        return 1

if __name__ == "__main__":
    sys.exit(main())
