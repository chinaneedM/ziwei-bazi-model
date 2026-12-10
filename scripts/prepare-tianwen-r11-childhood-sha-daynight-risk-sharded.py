#!/usr/bin/env python3
"""Fixed three-issue historical risk-only rehearsal. Read-only disposable CI;
transport copied from the existing arched-case preflight, no remote writes.
"""
import json
import runpy
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DOC="docs/TIANWEN-ZIWEI-HISTORICAL-OUTLINE-R1.md"
DOC_SHA="9c0d525e1d8f4c7ca1af848f3769400a88950ba9"
BAZI_DOC="docs/research/TIANWEN-15FF-R11-JINGJI-OFFICER-REFERENCE-AND-MONTH-TABLE-CONTROL-R1.md"
BAZI_SHA="f2bc69a29fae9c41e90a069f5c308411e0833764"
QUERY="docs/PROJECT-REGISTRY-QUERY-R2.json"
QUERY_SHA="7bc33f557c49214743173c94a92ece91141a5710"
PINS={
    "docs/PROJECT-CURRENT-STATE-R1.json": "60e4d60fbe823823592d051c938ebbf346b91e38",
    "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json": "47425cb378ab27dd95a1976fd6b85d1fd85665b5",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json": "f4fd56f97899054148aea2e44a6ba3672424a78f",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-MATRIX-R1.json": "bb703a0fb3b1db7f92b90782eba7ae741f3cd108",
    "docs/TRANSMISSION-GENEALOGY-GRAPH-R1.json": "5ef9ca3e5507df6ea4250453cf7f663b3d2137cc"
}
VERSION="1.1685.0"
CP="TW-CHECKPOINT-15FF-R11-CHILDHOOD-SHA-DAYNIGHT-RISKS-20261210"
DATE="2026-12-10"
FOCUS="13CU CURRENT ACTION 15FF-R11: register three P1 historical scope risks, TW-OPEN-0066 childhood limit palace geometry, TW-OPEN-0067 annual three-sha geometries, TW-OPEN-0068 Jingji day-night body/use and official/ghost boundary; 1848 sources/370 shards, 68 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. No new source, lineage, glyph adjudication, runtime or prediction; independent early Ziwei and Song-Yuan evidence remain priority."
ISSUES=[
    {
        "id": "TW-OPEN-0066",
        "title": "紫微童限六岁官禄、十五岁命宫与七政宫序的条件矛盾",
        "scope": "ZIWEI_HISTORICAL_CHILDHOOD_LIMIT_PALACE_GEOMETRY",
        "source_refs": [
            "docs/TIANWEN-ZIWEI-HISTORICAL-OUTLINE-R1.md"
        ],
        "evidence_boundary": "全书受读六岁官禄、十五命宫看端的，集成567明说十五还归本命宅。两套逆布宫序的官禄相对命位+4/+3，固定步长12种枚举ZI 0解、QI 3解，非逐岁原图或古法错误裁决。",
        "missing_evidence": "独立可定位的明刻童限原叶、具体年龄起算、完整换宫例图、七政传文关系。",
        "next_action": "核实南阳堂等独立版本童限目标叶及其他运限例，分离连续步进、特殊交限、年龄起算和传抄候选。",
        "closure_criteria": "明确原字、版本与年龄/宫序及逐年运转依据，独立复算；不得凭相似歌诀确定直接祖源或改现行排盘。"
    },
    {
        "id": "TW-OPEN-0067",
        "title": "紫微流杀与飞天三杀的连续方位及三合宫位差异",
        "scope": "ZIWEI_HISTORICAL_ANNUAL_THREE_SHA_GEOMETRY",
        "source_refs": [
            "docs/TIANWEN-ZIWEI-HISTORICAL-OUTLINE-R1.md"
        ],
        "evidence_boundary": "捷览/全集受读按流年三支连续方位，全书受读为三合三支并题奏书将军直符；144布尔格48歧异、每年仅一支共同。曆法三煞及八字劫煞作用域独立。",
        "missing_evidence": "独立印本原叶、三名逐星定位次序、与博士环及曆法三煞的术语使用和版本关系。",
        "next_action": "校核可得的早期目标原页及三杀实例，分清年支参照、三杀集合、具体星名、使用范围。",
        "closure_criteria": "原叶、版次及安星顺序/作用域明确，几何复算和同名异术反证通过；不得因方位相合确认为直接师承或替换现代规则。"
    },
    {
        "id": "TW-OPEN-0068",
        "title": "《五行精纪》昼夜体用癸干疑文、官鬼及男女取用边界",
        "scope": "BAZI_HISTORICAL_DAY_NIGHT_OFFICIAL_GHOST_SCOPE",
        "source_refs": [
            "docs/TIANWEN-ZIWEI-HISTORICAL-OUTLINE-R1.md",
            "docs/research/TIANWEN-15FF-R11-JINGJI-OFFICER-REFERENCE-AND-MONTH-TABLE-CONTROL-R1.md"
        ],
        "evidence_boundary": "卷三受读九干18项本/化气相容，七对14标签随昼夜改变；癸向昼夜疑句及男女反求条件未校，另有常态阴阳、旺衰及入格官鬼语义。两抄本既有页证不等于本轮重新校字。",
        "missing_evidence": "癸段及男女条件的目标原叶、异本对读、日夜判定边界及各段参照层，宋元可断代证据。",
        "next_action": "目标原叶核字，分离本五行、化气、常态十神、官鬼称谓、性别及古时制；保留其他术式及独立宋元证据。",
        "closure_criteria": "原字及版本明确、昼夜条件与取用参照可复核、独立计算覆盖反例；不把受读术语直接换成现代十神或更改核心。"
    }
]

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
    need(blob((root/DOC).read_bytes())==DOC_SHA and blob((root/BAZI_DOC).read_bytes())==BAZI_SHA,"evidence drift")
    need(blob((root/QUERY).read_bytes())==QUERY_SHA,"query drift")
    before_query=ctx["run_request"](root)
    need(before_query["status"]=="PASS" and before_query["records"]==1848 and before_query["files"]==371 and not before_query["truncated"] and before_query["matching_files"]==0 and before_query["query_id"]=="15ff-r11-childhood-sha-jingji-transform-20261210","prior registry receipt")
    data={k:json.loads(raw[p]) for k,p in paths.items()}
    s,l,m=data["state"],data["ledger"],data["manifest"]
    old=json.loads(raw[paths["ledger"]])
    need(s["schema_version"]=="1.1684.0" and len(l["issues"])==65 and m["combined_source_count"]==1848 and len(m["shards"])==370,"baseline")
    need(sum(q["status"]!="RESOLVED_WITH_EVIDENCE" for q in l["issues"])==65 and sum(q["priority"]=="P0" for q in l["issues"])==5,"risk baseline")
    need(not {q["id"] for q in ISSUES} & {q["id"] for q in l["issues"]},"duplicate issue")
    need(CP not in {q["id"] for q in l["checkpoint_log"]},"duplicate checkpoint")
    new=[dict(**q,priority="P1",status="OPEN",
        origin="15FF-R11 received-text and independent historical structure controls",
        matrix_rule_ids=[],resolution_evidence=[],
        history=[dict(event="REGISTERED_UNRESOLVED",date=DATE,
            basis="Bounded received-text comparison and arithmetic controls, not glyph or runtime adjudication.",
            evidence_refs=q["source_refs"])]) for q in ISSUES]
    l["issues"].extend(new)
    need(l["issues"]==old["issues"]+new,"existing issue drift")
    s["schema_version"],s["updated_at"]=VERSION,DATE
    ha,rs=s["historical_audit"],s["research_execution_strategy"]
    ha["current_focus"].append(FOCUS)
    ha["research_omission_guard"].update(reviewed_state_version=VERSION,open_issues=68)
    rs["breadth_first_progress"]+="\n"+FOCUS
    rs["next_deliverable"]+=" 童限/三杀/昼夜官鬼TW-OPEN-0066/0067/0068原叶、版次、作用域及机制待核；独立早期紫微与宋元日干证据优先。"
    l["updated_at"]=DATE
    l["binding"].update(reviewed_state_version=VERSION,source_focus_count=len(ha["current_focus"]))
    l["checkpoint_log"].append({**l["checkpoint_log"][-1],"id":CP,"date":DATE,"state_version":VERSION,
        "reviewed_issue_ids":[q["id"] for q in l["issues"]],"result":FOCUS,"evidence_refs":[DOC,BAZI_DOC,QUERY],
        "unresolved_breadth_leads":[{"scope":q["id"],"status":"OPEN","next_evidence":q["next_action"]} for q in new]})
    risk["check_forward_only"](old,l)
    repl={paths[k]:encode(data[k],compact=k=="ledger") for k in ("state","ledger")}
    bindings={p:blob(repl.get(p,raw[p])) for p in paths.values()}
    repl[ctx["VIEW"]]=ctx["encode"](ctx["project"](data,bindings))
    query=json.loads((root/QUERY).read_bytes())
    query.update(query_id="15ff-r11-childhood-sha-daynight-risks-20261210",checkpoint_id=CP,manifest_blob_sha=PINS[paths["manifest"]],limit=20)
    repl[QUERY]=encode(query)
    repl[DOC]=(root/DOC).read_bytes()+("\n#### 风险正式登记回执\n\n"+FOCUS+"\n").encode()
    need(set(repl)=={paths["state"],paths["ledger"],ctx["VIEW"],QUERY,DOC},"risk-only output scope")
    need(all(0<len(raw)<=5000000 for p,raw in repl.items() if p!=paths["ledger"]),"single blob budget")
    return repl

def preflight_sharded(root, sp, case="childhood-sha-daynight-risks"):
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
