#!/usr/bin/env python3
"""Fixed two-issue risk-only rehearsal; no remote writes.

The sharded commit/gate/artifact transport is copied verbatim from the
existing bounded admission preflight at 38545b158696fb51157005d860ab8e4c29746c3e, except its default case.
No source-registry mutation or historical replay path is introduced.
"""
import json
import runpy
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DOC="docs/research/TIANWEN-15FF-R11-LUOLUZI-XU-IMPLICIT-OFFICER-AND-TAIYUAN-R1.md"
DOC_SHA="3fbd949da7fab532087f8c99e99257e45eb15b77"
QUERY="docs/PROJECT-REGISTRY-QUERY-R2.json"
PINS={
    "docs/PROJECT-CURRENT-STATE-R1.json":"33b138e2f8c503e331da89d097a8960c53e99e2f",
    "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json":"3a9eea52c58cb3446088cb017187b869d3eaadb4",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json":"f4fd56f97899054148aea2e44a6ba3672424a78f",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-MATRIX-R1.json":"bb703a0fb3b1db7f92b90782eba7ae741f3cd108",
    "docs/TRANSMISSION-GENEALOGY-GRAPH-R1.json":"5ef9ca3e5507df6ea4250453cf7f663b3d2137cc",
}
VERSION="1.1684.0"
CP="TW-CHECKPOINT-15FF-R11-ARCHED-CASE-RISKS-20261210"
DATE="2026-12-10"
FOCUS=("13CU CURRENT ACTION 15FF-R11: register two P1 arched-case textual/structural risks, "
       "TW-OPEN-0064 Ren-Xu day Ren-Zi hour and TW-OPEN-0065 Ren-Zi/Ren-Chen arched-noble readings; "
       "1848 sources/370 shards, 65 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. "
       "No new source, lineage, historical glyph ruling, algorithm, or prediction; continue independent early Ziwei and Song-Yuan operational evidence.")
def need(ok,message):
    if not ok:
        raise ValueError(message)

def candidate_blobs(root,repl):
    ctx=runpy.run_path(str(root/"scripts/project-context-r2.py"))
    return {p:ctx["blob_sha"](raw) for p,raw in repl.items()}

def prepare(root,sp,*,sharded=False):
    need(sharded and sp=={"pins":PINS,"version":VERSION},"fixed sharded case only")
    ctx=runpy.run_path(str(root/"scripts/project-context-r2.py"))
    risk=runpy.run_path(str(root/"scripts/verify-research-omission-risk-ledger-r1.py"))
    encode=runpy.run_path(str(root/"scripts/prepare-tianwen-r11-case-risk.py"))["encode"]
    paths,blob=ctx["PATHS"],ctx["blob_sha"]
    need(set(PINS)==set(paths.values()),"authority set")
    raw={p:(root/p).read_bytes() for p in PINS}
    need(all(blob(raw[p])==sha for p,sha in PINS.items()),"stale authority pins")
    need(blob((root/DOC).read_bytes())==DOC_SHA,"evidence drift")
    need(blob((root/QUERY).read_bytes())=="9e8608edf178a2f95333dfa5d46e9ad4c41e7991","query drift")
    before_query=ctx["run_request"](root)
    need(before_query["status"]=="PASS" and before_query["records"]==1848 and before_query["files"]==371 and not before_query["truncated"],"prior registry receipt")
    data={k:json.loads(raw[p]) for k,p in paths.items()}
    s,l,m=data["state"],data["ledger"],data["manifest"]
    old=json.loads(raw[paths["ledger"]])
    need(s["schema_version"]=="1.1683.0" and len(l["issues"])==63 and m["combined_source_count"]==1848 and len(m["shards"])==370,"baseline")
    need(sum(q["status"]!="RESOLVED_WITH_EVIDENCE" for q in l["issues"])==63 and sum(q["priority"]=="P0" for q in l["issues"])==5,"risk baseline")
    need(not {"TW-OPEN-0064","TW-OPEN-0065"} & {q["id"] for q in l["issues"]},"duplicate issue")
    need(CP not in {q["id"] for q in l["checkpoint_log"]},"duplicate checkpoint")
    def issue(id,title,scope,boundary,missing,next_action,criteria):
        return dict(id=id,title=title,priority="P1",scope=scope,status="OPEN",
            origin="15FF-R11 arched-case received-text and independent mechanical replay",
            source_refs=[DOC],evidence_boundary=boundary,missing_evidence=missing,
            next_action=next_action,closure_criteria=criteria,matrix_rule_ids=[],resolution_evidence=[],
            history=[dict(event="REGISTERED_UNRESOLVED",date=DATE,
                basis="Documented received-text variants and bounded arithmetic controls, no physical glyph or algorithm defect claim.",evidence_refs=[DOC])])
    new=[
        issue("TW-OPEN-0064","徐题署《珞琭子三命消息赋注》壬戌日壬子时夹禄的原字与时干参照",
            "BAZI_HISTORICAL_ARCHED_LU_HOUR_REFERENCE",
            "CADAL08000350卷上及同题传文见壬戌壬子；常规当日五鼠遁为庚子。保留日柱用翌日干取子时可得壬子，仅数学候选。后世拱禄五组常规720组合枚举相合，不证古例错误或晚子时源流。",
            "可识别版次的夹禄目标原叶、独立版本对读及日时取干参照依据。",
            "核目标原叶和版次关系，保留两种子时取干、传抄异文及未明古法候选；与紫微TW-OPEN-0006分离。",
            "原字及版次证据、明确日时参照或可靠校勘证据、独立复算；不可凭现代规则改字或直接改排盘。"),
        issue("TW-OPEN-0065","《渊海子平》拱贵散文及诗诀壬子壬寅、壬辰壬寅与甲申时柱异读",
            "BAZI_HISTORICAL_ARCHED_NOBLE_TEXT_VARIANTS",
            "WUGUO同篇散文壬子壬寅、诗诀壬辰壬寅；另一散文索引亦作壬辰。1634五卷系卷五电子提取有壬辰𡈼寅、甲申时庚午。两壬日组合遁干均合法，夹位各为丑/卯，对应官星/天乙候选；电子提取不等于古版原字。",
            "可定年卷二/卷五原刻目标叶、散文与夹注版面、天乙与官贵作用域、各传录底本关系。",
            "核国图149610及独立明刊目标叶，分离散文、诗诀、夹注及转录误识；保持两壬日候选及甲申时干疑字。",
            "目标原叶与版次明确、文字与表格可复核、具体贵类参照及遁干复算，不据网站数量或机械可行性选定原字。")
    ]
    l["issues"].extend(new)
    need(l["issues"]==old["issues"]+new,"existing issue drift")
    s["schema_version"],s["updated_at"]=VERSION,DATE
    ha,rs=s["historical_audit"],s["research_execution_strategy"]
    ha["current_focus"].append(FOCUS)
    ha["research_omission_guard"].update(reviewed_state_version=VERSION,open_issues=65)
    rs["breadth_first_progress"]+="\n"+FOCUS
    nxt="夹禄/拱贵TW-OPEN-0064/0065原叶、日时参照及异文待核；独立早期紫微和宋元日干术式优先。"
    rs["next_deliverable"]+=" "+nxt
    l["updated_at"]=DATE
    l["binding"].update(reviewed_state_version=VERSION,source_focus_count=len(ha["current_focus"]))
    l["checkpoint_log"].append({**l["checkpoint_log"][-1],"id":CP,"date":DATE,"state_version":VERSION,
        "reviewed_issue_ids":[q["id"] for q in l["issues"]],"result":FOCUS,"evidence_refs":[DOC,QUERY],
        "unresolved_breadth_leads":[{"scope":q["id"],"status":"OPEN","next_evidence":q["next_action"]} for q in new]})
    risk["check_forward_only"](old,l)
    repl={paths[k]:encode(data[k],compact=k=="ledger") for k in ("state","ledger")}
    bindings={p:blob(repl.get(p,raw[p])) for p in paths.values()}
    repl[ctx["VIEW"]]=ctx["encode"](ctx["project"](data,bindings))
    query=json.loads((root/QUERY).read_bytes())
    # First preflight 48572018246 passed state/registry/65-issue/parent/view gates;
    # request rejected limit=40. Retain 1..20 contract and narrow literal terms.
    query.update(query_id="15ff-r11-arched-case-risks-20261210",checkpoint_id=CP,manifest_blob_sha=PINS[paths["manifest"]],
        terms=["壬戌日壬子時","壬戌日壬子时","壬子日見壬寅","壬子日见壬寅","壬辰日見壬寅","壬辰日见壬寅","壬辰壬寅","壬辰𡈼寅","CADAL08000350","NGJ892411999032112149610"],limit=20)
    repl[QUERY]=encode(query)
    repl[DOC]=(root/DOC).read_bytes()+("\n### 风险正式登记回执\n\n"+FOCUS+"\n").encode()
    need(set(repl)=={paths["state"],paths["ledger"],ctx["VIEW"],QUERY,DOC},"risk-only output scope")
    need(all(0<len(raw)<=5000000 for p,raw in repl.items() if p!=paths["ledger"]),"single blob budget")
    return repl

def preflight_sharded(root, sp, case="archedrisks"):
    """Read-only CI rehearsal of an actual sharded child, not an in-place projection edit."""
    import os
    need(root.resolve()==ROOT.resolve(), "sharded preflight requires current disposable checkout")
    need(os.environ.get("GITHUB_ACTIONS")=="true", "disposable Actions checkout required")
    ctx=runpy.run_path(str(root/"scripts/project-context-r2.py"))
    def git(*args):
        return ctx["git"](root,*args)
    head=os.environ.get("GITHUB_SHA","")
    tree=ctx["commit_tree"](root,head)
    need(git("rev-parse","HEAD").decode().strip()==head, "unexpected checkout HEAD")
    need(subprocess.run(["git","symbolic-ref","-q","HEAD"],cwd=root,capture_output=True).returncode==1, "detached checkout required")
    need(not git("status","--porcelain"), "clean disposable checkout required")
    need(ctx["ledger_storage_mode"](root,tree)=="SHARDED", "sharded preflight requires sharded authority")
    ledger=ctx["PATHS"]["ledger"]
    binding=ctx["LEDGER_STORAGE_BINDING"]
    parts=ctx["LEDGER_STORAGE_PARTS"]
    target=root/ledger
    need(not target.exists() and not target.is_symlink(), "unexpected legacy projection")
    original=ctx["read_revision_ledger"](root,head)
    need(ctx["blob_sha"](original)==sp["pins"][ledger], "logical parent pin mismatch")
    ctx["bootstrap_ledger"](root,head)
    repl=prepare(root,sp,sharded=True)
    logical=candidate_blobs(root,repl)
    physical={p:raw for p,raw in repl.items() if p!=ledger}
    storage=ctx["prepare_ledger_storage_payload"](repl[ledger])
    physical.update(storage)
    old_storage=ctx["tree_blobs"](root,tree,(binding,parts))
    allowed=set(physical)|set(old_storage)
    old=ctx["tree_blobs"](root,tree,tuple(sorted(allowed)))
    deleted=set(old_storage)-set(storage)
    changed={p:raw for p,raw in physical.items() if old.get(p)!=ctx["blob_sha"](raw)}
    need(bool(changed) and ledger not in allowed and set(changed).isdisjoint(deleted), "invalid physical delta")
    target.unlink()
    for p in sorted(deleted):
        (root/p).unlink()
    for p,raw in changed.items():
        dst=root/p
        need(not dst.is_symlink(), "unexpected symlink")
        dst.parent.mkdir(parents=True,exist_ok=True)
        dst.write_bytes(raw)
    git("add","-A","--",*sorted(allowed))
    actual=set(filter(None,git("diff","--cached","--name-only","-z").decode().split(chr(0))))
    need(actual==set(changed)|deleted, "unexpected staged paths")
    need(not git("ls-files","--",ledger), "legacy projection must remain untracked")
    git("-c","user.name=R11 admission rehearsal","-c","user.email=admission-rehearsal@example.invalid","commit","--no-gpg-sign","-m","Local isolated R11 sharded admission rehearsal")
    candidate=git("rev-parse","HEAD").decode().strip()
    candidate_tree=ctx["commit_tree"](root,candidate)
    need(git("rev-parse",candidate+"^").decode().strip()==head, "unexpected candidate parent")
    need(set(filter(None,git("diff","--name-only","-z",head,candidate).decode().split(chr(0))))==actual, "candidate changed paths drift")
    need(ctx["read_revision_ledger"](root,candidate)==repl[ledger], "candidate ledger reconstruction mismatch")
    need(ctx["recover_commit"](root,candidate)==json.loads(repl[ctx["VIEW"]]), "candidate view mismatch")
    need(ctx["tree_blobs"](root,candidate_tree,tuple(sorted(physical)))=={p:ctx["blob_sha"](raw) for p,raw in physical.items()}, "physical Git blob mismatch")
    need(not git("status","--porcelain"), "candidate checkout not clean")
    ctx["bootstrap_ledger"](root,candidate)
    for cmd in (["python","scripts/verify-project-continuity-state-r1.py"],["python","scripts/verify-historical-source-registry-extensions-r1.py"],["python","scripts/verify-research-omission-risk-ledger-r1.py","--check-parent"],["python","scripts/project-context-r2.py","verify"],["python","scripts/project-context-r2.py","request"],["python","-m","unittest","discover","-s","tests","-p","test_research_omission_risk_ledger_r1.py"],["python","-m","unittest","discover","-s","tests","-p","test_project_context_r2.py"]):
        subprocess.run(cmd,cwd=root,check=True)
    need(not git("status","--porcelain","--untracked-files=no"), "gates changed tracked candidate")
    result={"status":"PASS_PREPARED_NOT_PUBLISHED","mode":"SHARDED","parent":head,"candidate":candidate,"tree":candidate_tree,"version":sp["version"],"logical_blobs":logical,"changed_blobs":{p:ctx["blob_sha"](raw) for p,raw in changed.items()},"deleted_paths":sorted(deleted),"remote_write":False}
    # Fixed-path, short-retention artifact contains only the prepared changed bytes.
    # It is not a Git ref, authorization, or a substitute for independent SHA checks.
    out=Path(os.environ["RUNNER_TEMP"])/f"tianwen-r11-{case}-prepared"
    out.mkdir(exist_ok=False)
    (out/"receipt.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+chr(10),encoding="utf-8")
    for p,raw in changed.items():
        dst=out/"payload"/p
        dst.parent.mkdir(parents=True,exist_ok=True)
        dst.write_bytes(raw)
    print("TIANWEN_R11_SHARDED_PREFLIGHT="+json.dumps(result,ensure_ascii=False,separators=(",",":")),flush=True)
    target.unlink()
    need(not git("status","--porcelain"), "candidate checkout not clean after projection removal")


if __name__=="__main__":
    preflight_sharded(ROOT,{"pins":PINS,"version":VERSION})
