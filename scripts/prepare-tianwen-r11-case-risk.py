#!/usr/bin/env python3
"""Pinned read-only R11 case-risk preflight; no remote writer."""
import json
import runpy
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = "docs/research/TIANWEN-15FF-R11-YUANHAI-MONTH-COMMAND-PATTERN-CONSTRAINTS-R1.md"
QUERY = "docs/PROJECT-REGISTRY-QUERY-R2.json"
PINS = {
    "docs/PROJECT-CURRENT-STATE-R1.json": "9e009d423994a18536e73168875224fa98e52191",
    "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json": "40b95263cb4bf7d7e8d1ed1581eb744c8278ccb7",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json": "f61fe51d6f6beacf14d75482ffa691d90b84c570",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-MATRIX-R1.json": "5919e1b6bbc3c4b150507c41a13ccc9e13d20f17",
    "docs/TRANSMISSION-GENEALOGY-GRAPH-R1.json": "5ef9ca3e5507df6ea4250453cf7f663b3d2137cc"
}
VERSION = "1.1591.0"
CP = "TW-CHECKPOINT-15FF-R11-MING-CASE-RISK-20261129"
ID = "TW-OPEN-0060"
FOCUS = ("13CU CURRENT ACTION 15FF-R11: register Ming annual-luck case textual and arithmetic discrepancy; "
         "retain Republican printed reading and unproved Ji-Chou emendation; 1519 sources/282 shards, "
         "60 OPEN five P0, Matrix222/222, graph819/581, core CLOSED; no new rule or lineage, no final breadth acceptance.")
NEXT = ("15FF-R11：优先核明刊〈论征太岁〉目标叶、保留乙丑与己丑校勘候选及木局未决；"
        "继续宋元命例与早期紫微术式、五P0和TW-OPEN-0059；不终验。")
def need(ok, msg):
    if not ok:
        raise ValueError(msg)
def encode(x, compact=False):
    return (json.dumps(x, ensure_ascii=False, separators=(",",":")) if compact else
            json.dumps(x, ensure_ascii=False, indent=2)+"\n").encode()
def prepare(root):
    ctx = runpy.run_path(str(root/"scripts/project-context-r2.py"))
    risk = runpy.run_path(str(root/"scripts/verify-research-omission-risk-ledger-r1.py"))
    paths, blob = ctx["PATHS"], ctx["blob_sha"]
    raw = {p:(root/p).read_bytes() for p in PINS}
    need(all(blob(raw[p])==sha for p,sha in PINS.items()), "stale R11 authority pins")
    q = json.loads((root/QUERY).read_bytes())
    need(blob((root/QUERY).read_bytes())=="ff689f577b1148d6c4ad2752382b8aacd556faa1", "query pin changed")
    result = ctx["run_request"](root)
    need(result["status"]=="PASS" and result["files"]==283 and result["records"]==1519
         and result["matching_files"]==4 and not result["truncated"]
         and result["per_term_matching_files"]["99036"]==0
         and result["per_term_matching_files"]["15jh007754"]==0, "R11 identity query drift")
    need("国图99036、上海文明书局" in (root/DOC).read_text() and "己丑" in (root/DOC).read_text(), "case evidence missing")
    data = {k:json.loads(raw[p]) for k,p in paths.items()}
    s,l,m = data["state"],data["ledger"],data["manifest"]
    need(s["schema_version"]=="1.1590.0" and len(l["issues"])==59 and len(l["checkpoint_log"])==1021
         and m["combined_source_count"]==1519 and len(m["shards"])==282, "R11 baseline")
    need(ID not in {x["id"] for x in l["issues"]}, "already registered")
    old = json.loads(raw[paths["ledger"]])
    l["issues"].append({
        "id":ID, "title":"明刊《渊海子平》《三命通会》征太岁乙丑乙亥命例的原字与机械一致性",
        "priority":"P1", "scope":"MING_NATAL_CASE_INTERNAL_CONSISTENCY", "status":"OPEN",
        "origin":"15FF-R11 case review sections 4–5; Republican print target page and received-text comparison",
        "source_refs":[DOC],
        "evidence_boundary":"民国文明书局99036卷三印页二八见乙丑、乙亥、壬申、乙巳；起月与相邻十年运条件不合，木局缺卯。己丑仅机械校勘候选，未见版本实证；机器提取己巳不是原页异文。未获明刻目标叶，不认定古籍作者错误或真实命验。",
        "missing_evidence":"1600/1606《渊海子平》、1578《三命通会》或其他可定年印本目标原字及版次关系、木局具体谓词与适用运限年龄条件。",
        "next_action":"核目标明刊原页或可信独立传本，保存物件、页位、影像摘要和逐字核读；保留原读及替代候选，不从机械假设改字。",
        "closure_criteria":"取得可追溯的目标原字与版本对读，分清排盘规则冲突、文本异文及未明术理；以独立复算和明确证据裁决或保留不可判定，不据转录多数或数学可行性径改。",
        "matrix_rule_ids":[], "resolution_evidence":[],
        "history":[{"event":"REGISTERED_UNRESOLVED","date":"2026-11-29",
          "basis":"R11 sections 4–5 documented internal case inconsistency, physical print reading as recorded, and exact ledger search; no algorithm defect.",
          "evidence_refs":[DOC]}]})
    s["schema_version"],s["updated_at"]=VERSION,"2026-11-29"
    ha,rs=s["historical_audit"],s["research_execution_strategy"]
    ha["current_focus"].append(FOCUS)
    ha["research_omission_guard"].update(reviewed_state_version=VERSION,open_issues=60)
    rs["next_deliverable"]=NEXT
    rs["breadth_first_progress"]+="\n"+FOCUS
    l["updated_at"]="2026-11-29"
    l["binding"].update(reviewed_state_version=VERSION,source_focus_count=len(ha["current_focus"]))
    l["checkpoint_log"].append({**l["checkpoint_log"][-1],"id":CP,"date":"2026-11-29",
        "state_version":VERSION,"reviewed_issue_ids":[x["id"] for x in l["issues"]],
        "result":FOCUS,"evidence_refs":[DOC,QUERY],
        "unresolved_breadth_leads":[{"scope":"TW-OPEN-0059","status":"OPEN","next_evidence":NEXT},
                                   {"scope":ID,"status":"OPEN","next_evidence":l["issues"][-1]["next_action"]}]})
    risk["check_forward_only"](old,l)
    replacements={paths[k]:encode(data[k],compact=k=="ledger") for k in ("state","ledger")}
    bindings={p:blob(replacements.get(p,raw[p])) for p in paths.values()}
    replacements[ctx["VIEW"]]=ctx["encode"](ctx["project"](data,bindings))
    q["checkpoint_id"]=CP
    replacements[QUERY]=encode(q)
    return replacements
def preflight(root):
    ctx=runpy.run_path(str(root/"scripts/project-context-r2.py"))
    repl=prepare(root)
    prior={p:(root/p).read_bytes() for p in repl}
    try:
        for p,raw in repl.items():
            (root/p).write_bytes(raw)
        for cmd in (["python","scripts/verify-project-continuity-state-r1.py"],
                    ["python","scripts/verify-historical-source-registry-extensions-r1.py"],
                    ["python","scripts/verify-research-omission-risk-ledger-r1.py","--check-parent"],
                    ["python","scripts/project-context-r2.py","verify"],
                    ["python","scripts/project-context-r2.py","request"],
                    ["python","-m","unittest","discover","-s","tests","-p","test_research_omission_risk_ledger_r1.py"],
                    ["python","-m","unittest","discover","-s","tests","-p","test_project_context_r2.py"]):
            subprocess.run(cmd,cwd=root,check=True)
        print("TIANWEN_R11_CASE_RISK_PREFLIGHT="+json.dumps({
            "status":"PASS_PREPARED_NOT_PUBLISHED","issue":ID,"version":VERSION,
            "candidate_blobs":{p:ctx["blob_sha"](raw) for p,raw in repl.items()}},ensure_ascii=False,separators=(",",":")))
    finally:
        for p,raw in prior.items():
            (root/p).write_bytes(raw)
if __name__=="__main__":
    preflight(ROOT)
