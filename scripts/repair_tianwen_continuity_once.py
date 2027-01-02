from __future__ import annotations
import copy, hashlib, json, runpy, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path.cwd()
BRANCH = "agent/fusion-chart-core-r1-20260822"
REQUEST = ROOT / "docs/operations/TIANWEN-CONTINUITY-REPAIR-REQUEST-20270103.json"
WORKFLOW = ROOT / ".github/workflows/repair-tianwen-continuity-once.yml"
SCRIPT = ROOT / "scripts/repair_tianwen_continuity_once.py"

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()

def run(args):
    subprocess.run(args, cwd=ROOT, check=True)

request = json.loads(REQUEST.read_text(encoding="utf-8"))
expected_head = request["expected_head"]
actual_head = git("rev-parse", "HEAD")
branch = git("branch", "--show-current")
if branch != BRANCH or git("rev-parse", "HEAD^") != expected_head:
    raise SystemExit(f"SAFE STOP: expected parent {expected_head} on {BRANCH}, got HEAD {actual_head} on {branch}")

run([sys.executable, "scripts/project-context-r2.py", "bootstrap-ledger", "--head", actual_head])
state_path = ROOT / "docs/PROJECT-CURRENT-STATE-R1.json"
ledger_projection = ROOT / "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json"
state = json.loads(state_path.read_text(encoding="utf-8"))
ledger = json.loads(ledger_projection.read_text(encoding="utf-8"))

if state["schema_version"] != "1.1725.0":
    raise SystemExit("SAFE STOP: unexpected state version")
if len(state["historical_audit"]["current_focus"]) != 3421:
    raise SystemExit("SAFE STOP: unexpected canonical focus count")
if ledger["binding"]["reviewed_state_version"] != "1.1725.0":
    raise SystemExit("SAFE STOP: unexpected ledger reviewed version")
if ledger["binding"]["source_focus_count"] != 3421:
    raise SystemExit("SAFE STOP: unexpected ledger focus count")
if ledger["binding"]["latest_research_focus_prefix"] != "13CU":
    raise SystemExit("SAFE STOP: unexpected research focus prefix")
if len(ledger["issues"]) != 69 or len(ledger["checkpoint_log"]) != 1157:
    raise SystemExit("SAFE STOP: unexpected issue/checkpoint baseline")
if state["historical_audit"]["research_omission_guard"]["reviewed_state_version"] != "1.1725.0":
    raise SystemExit("SAFE STOP: unexpected state guard version")

focus_entry = (
    "13CU CURRENT ACTION 15FF-R11: 2027-01-03 comparative evidence audit completed for "
    "early Ziwei terminology/catalogue/operational layers (1430/1441/1485/1581/1607/1644) "
    "and Song-Yuan natal-input/day-stem evidence (P.4071, Su Yi, 1201 Tongshi, Wang Tingguang, "
    "Wuxing Jingji received texts). Preserve all 69 OPEN and five P0; no source admission, "
    "physical-witness increase, graph edge, Matrix change, or runtime change. Continue the "
    "bounded 1844 ShoushanGe scan and independent early Ziwei/Song-Yuan source verification."
)
if any(x.startswith("13CU CURRENT ACTION 15FF-R11: 2027-01-03 comparative evidence audit") for x in state["historical_audit"]["current_focus"]):
    raise SystemExit("SAFE STOP: this research focus entry already exists")

state["schema_version"] = "1.1726.0"
state["historical_audit"]["current_focus"].append(focus_entry)
state["historical_audit"]["research_omission_guard"]["reviewed_state_version"] = "1.1726.0"

checkpoint = copy.deepcopy(ledger["checkpoint_log"][-1])
checkpoint.update({
    "id": "TW-CHECKPOINT-EARLY-ZIWEI-SONG-YUAN-DAY-STEM-BOUNDARY-20270103",
    "date": "2027-01-03",
    "state_version": "1.1726.0",
    "result": (
        "Forward-only reconciliation: append the canonical 13CU continuation focus entry, "
        "review 3421 current_focus entries, and align the ledger state version. Preserve all "
        "69 issues, five P0, prior history and checkpoints; no issue resolution, source "
        "admission, or technical lineage change."
    ),
    "evidence_refs": [
        "docs/PROJECT-CURRENT-STATE-R1.json",
        "docs/RESEARCH-OMISSION-RISK-LEDGER-PARTS-R1/manifest.json",
        "docs/PROJECT-RECOVERY-VIEW-R2.json",
        "docs/research/TIANWEN-R1-EARLY-ZIWEI-AND-SONG-YUAN-DAY-STEM-EVIDENCE-BOUNDARIES-20270103.md",
    ],
})
if any(x["id"] == checkpoint["id"] for x in ledger["checkpoint_log"]):
    raise SystemExit("SAFE STOP: checkpoint ID already exists")

ledger["binding"]["source_focus_count"] = 3422
ledger["binding"]["reviewed_state_version"] = "1.1726.0"
ledger["binding"]["latest_research_focus_prefix"] = "13CU"
ledger["updated_at"] = "2027-01-03"
ledger["checkpoint_log"].append(checkpoint)

state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
probe = runpy.run_path(str(ROOT / "scripts/ledger-storage-probe-r1.py"))
ledger_raw = probe["encode"](ledger)
ledger_projection.write_bytes(ledger_raw)
with tempfile.TemporaryDirectory(prefix="tianwen-ledger-repair-") as temp:
    parts_tmp = Path(temp) / "parts"
    probe["split"](ledger_raw, parts_tmp)
    if probe["reconstruct"](parts_tmp, probe["digest"](ledger_raw)) != ledger_raw:
        raise SystemExit("SAFE STOP: prepared ledger failed exact reconstruction")
    parts_path = ROOT / "docs/RESEARCH-OMISSION-RISK-LEDGER-PARTS-R1"
    shutil.rmtree(parts_path)
    shutil.copytree(parts_tmp, parts_path)

manifest_raw = (parts_path / "manifest.json").read_bytes()
def git_blob_sha(raw: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()

storage = {
    "schema": "TIANWEN-LEDGER-STORAGE-BINDING-R1",
    "manifest_blob_sha": git_blob_sha(manifest_raw),
    "ledger_blob_sha": git_blob_sha(ledger_raw),
    "ledger_sha256": hashlib.sha256(ledger_raw).hexdigest(),
    "ledger_bytes": len(ledger_raw),
}
storage_path = ROOT / "docs/RESEARCH-OMISSION-RISK-LEDGER-STORAGE-R1.json"
storage_path.write_text(json.dumps(storage, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

ctx = runpy.run_path(str(ROOT / "scripts/project-context-r2.py"))
raw = {}
for key, path in ctx["PATHS"].items():
    raw[key] = ledger_raw if key == "ledger" else (ROOT / path).read_bytes()
view = ctx["project_bytes"](raw)
(ROOT / "docs/PROJECT-RECOVERY-VIEW-R2.json").write_bytes(ctx["encode"](view))

for path in (REQUEST, WORKFLOW, SCRIPT):
    if path.exists():
        path.unlink()

run(["git", "add",
     "docs/PROJECT-CURRENT-STATE-R1.json",
     "docs/RESEARCH-OMISSION-RISK-LEDGER-PARTS-R1",
     "docs/RESEARCH-OMISSION-RISK-LEDGER-STORAGE-R1.json",
     "docs/PROJECT-RECOVERY-VIEW-R2.json",
     "docs/research/TIANWEN-R1-EARLY-ZIWEI-AND-SONG-YUAN-DAY-STEM-EVIDENCE-BOUNDARIES-20270103.md",
     "docs/operations/TIANWEN-CONTINUITY-REPAIR-REQUEST-20270103.json",
     ".github/workflows/repair-tianwen-continuity-once.yml",
     "scripts/repair_tianwen_continuity_once.py"])
run(["git", "config", "user.name", "github-actions[bot]"])
run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"])
run(["git", "commit", "-m", "Repair Tianwen focus and ledger continuity binding"])
new_head = git("rev-parse", "HEAD")

run([sys.executable, "scripts/verify-project-continuity-state-r1.py"])
run([sys.executable, "scripts/verify-historical-source-registry-extensions-r1.py"])
run([sys.executable, "scripts/verify-research-omission-risk-ledger-r1.py", "--check-parent"])
run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_research_omission_risk_ledger_r1.py", "-v"])
run([sys.executable, "scripts/project-context-r2.py", "verify"])
run([sys.executable, "scripts/project-context-r2.py", "request"])
run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_project_context_r2.py", "-v"])

run(["git", "push", "origin", f"HEAD:refs/heads/{BRANCH}"])
print(json.dumps({
    "status": "PASS_LOCAL_VALIDATION_AND_PUSH",
    "parent": expected_head,
    "head": new_head,
    "state_version": state["schema_version"],
    "focus_count": len(state["historical_audit"]["current_focus"]),
    "open_issues": len(ledger["issues"]),
    "checkpoints": len(ledger["checkpoint_log"]),
    "p0": 5,
}, ensure_ascii=False))
