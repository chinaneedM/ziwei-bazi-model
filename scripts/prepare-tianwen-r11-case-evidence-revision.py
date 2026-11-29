#!/usr/bin/env python3
"""Pinned R11 scope-revision preflight, read-only remote contract."""
import copy
import json
import runpy
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = "docs/research/TIANWEN-15FF-R11-YUANHAI-MONTH-COMMAND-PATTERN-CONSTRAINTS-R1.md"
PINS = {
    "docs/PROJECT-CURRENT-STATE-R1.json": "9805aa60972ee04718d649f1ab28b04fafae5319",
    "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json": "8bec432fcc96279784ec1815cef6de2b2319052a",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json": "f61fe51d6f6beacf14d75482ffa691d90b84c570",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-MATRIX-R1.json": "5919e1b6bbc3c4b150507c41a13ccc9e13d20f17",
    "docs/TRANSMISSION-GENEALOGY-GRAPH-R1.json": "5ef9ca3e5507df6ea4250453cf7f663b3d2137cc",
}
VERSION = "1.1592.0"
CP = "TW-CHECKPOINT-15FF-R11-MING-CASE-EVIDENCE-REVISION-20261129"
ID = "TW-OPEN-0060"
FOCUS = ("13CU CURRENT ACTION 15FF-R11: record bounded Qiaoshantang folio and 80 single-glyph "
         "case emendation controls; TW-OPEN-0060 remains OPEN; 1519 sources/282 shards, "
         "60 OPEN five P0, Matrix222/222, graph819/581, core CLOSED; no original-glyph correction or final breadth acceptance.")
NEXT = ("15FF-R11：保留喬山堂有限原影及己丑机械候选，等待1606/1578独立目标叶与木局术义；"
        "继续宋元命书和早期紫微术式、五P0和TW-OPEN-0059；不终验。")

def prepare(root):
    helper = runpy.run_path(str(root/"scripts/prepare-tianwen-r11-case-risk.py"))
    need, encode = helper["need"], helper["encode"]
    ctx = runpy.run_path(str(root/"scripts/project-context-r2.py"))
    risk = runpy.run_path(str(root/"scripts/verify-research-omission-risk-ledger-r1.py"))
    paths, blob = ctx["PATHS"], ctx["blob_sha"]
    raw = {p: (root/p).read_bytes() for p in PINS}
    need(all(blob(raw[p]) == sha for p, sha in PINS.items()), "stale authority pins")
    need(blob((root/DOC).read_bytes()) == "640d17a2b2d050abc46dbd316bca3bf3df769a77", "evidence blob drift")
    data = {k: json.loads(raw[p]) for k, p in paths.items()}
    s, l = data["state"], data["ledger"]
    old = copy.deepcopy(l)
    need(s["schema_version"] == "1.1591.0" and len(l["issues"]) == 60
         and len(l["checkpoint_log"]) == 1022, "baseline drift")
    item = next(x for x in l["issues"] if x["id"] == ID)
    need(item["status"] == "OPEN" and item["priority"] == "P1"
         and len(item["history"]) == 1 and "未获明刻目标叶" in item["evidence_boundary"], "issue drift")
    values = {
        "evidence_boundary": item["evidence_boundary"].replace("未获明刻目标叶，", "") +
            " 喬山堂1600系统北京国图2642第二册第24幅（NLC892-2642-210288）有限原影见同一命例及木局；"
            "未取本地影像SHA，不作hash级原页登记。固定岁运及相邻运假设80单字方案、36合法、3起柱一致、"
            "仅己丑符合岁运区间，但未解木局，非异文实证。",
        "missing_evidence": "喬山堂目标幅影像摘要与独立版次关系；1606宗文堂、1578《三命通会》"
            "或其他明确版次目标原字；木局谓词及适用运限条件。",
        "next_action": "核独立版次目标原叶及木局术义，取得可验证影像摘要；"
            "保留1600有限原影读数与己丑条件候选，避免重复已核幅或已失败下载路径。"
    }
    before = {k: item[k] for k in values}
    item.update(values)
    item["history"].append({
        "event": "SCOPE_REVISION", "date": "2026-11-29",
        "reason": "Sections 9–10 add bounded folio reading and constrained exhaustive emendation replay; no closure or hash-grade upgrade.",
        "changed_fields": list(values), "previous_values": before,
        "evidence_refs": [DOC], "evidence_blob_sha": blob((root/DOC).read_bytes()),
    })
    restored = copy.deepcopy(item)
    restored["history"].pop()
    restored.update(before)
    need(restored == next(x for x in old["issues"] if x["id"] == ID), "revision not reversible")
    need([x for x in old["issues"] if x["id"] != ID] == [x for x in l["issues"] if x["id"] != ID], "other issue changed")
    s["schema_version"], s["updated_at"] = VERSION, "2026-11-29"
    ha, rs = s["historical_audit"], s["research_execution_strategy"]
    ha["current_focus"].append(FOCUS)
    ha["research_omission_guard"].update(reviewed_state_version=VERSION, open_issues=60)
    rs["next_deliverable"] = NEXT
    rs["breadth_first_progress"] += "\n"+FOCUS
    l["updated_at"] = "2026-11-29"
    l["binding"].update(reviewed_state_version=VERSION, source_focus_count=len(ha["current_focus"]))
    l["checkpoint_log"].append({**l["checkpoint_log"][-1], "id": CP, "date": "2026-11-29",
        "state_version": VERSION, "reviewed_issue_ids": [x["id"] for x in l["issues"]],
        "result": FOCUS, "evidence_refs": [DOC],
        "unresolved_breadth_leads": [{"scope":"TW-OPEN-0059","status":"OPEN","next_evidence":NEXT},
                                    {"scope":ID,"status":"OPEN","next_evidence":item["next_action"]}]})
    need(l["checkpoint_log"][:-1] == old["checkpoint_log"], "checkpoint history drift")
    risk["check_forward_only"](old, l)
    repl = {paths[k]: encode(data[k], compact=k=="ledger") for k in ("state","ledger")}
    bindings = {p: blob(repl.get(p, raw[p])) for p in paths.values()}
    repl[ctx["VIEW"]] = ctx["encode"](ctx["project"](data, bindings))
    return repl

def preflight(root):
    ctx = runpy.run_path(str(root/"scripts/project-context-r2.py"))
    repl = prepare(root)
    prior = {p:(root/p).read_bytes() for p in repl}
    try:
        for p, raw in repl.items():
            (root/p).write_bytes(raw)
        for cmd in (["python","scripts/verify-project-continuity-state-r1.py"],
                    ["python","scripts/verify-historical-source-registry-extensions-r1.py"],
                    ["python","scripts/verify-research-omission-risk-ledger-r1.py","--check-parent"],
                    ["python","scripts/project-context-r2.py","verify"],
                    ["python","scripts/project-context-r2.py","request"],
                    ["python","-m","unittest","discover","-s","tests","-p","test_research_omission_risk_ledger_r1.py"],
                    ["python","-m","unittest","discover","-s","tests","-p","test_project_context_r2.py"]):
            subprocess.run(cmd,cwd=root,check=True)
        print("TIANWEN_R11_CASE_EVIDENCE_PREFLIGHT="+json.dumps({
            "status":"PASS_PREPARED_NOT_PUBLISHED","issue":ID,"version":VERSION,
            "candidate_blobs":{p:ctx["blob_sha"](raw) for p,raw in repl.items()}},ensure_ascii=False,separators=(",",":")))
    finally:
        for p, raw in prior.items():
            (root/p).write_bytes(raw)

if __name__ == "__main__":
    preflight(ROOT)
