#!/usr/bin/env python3
"""Fixed, read-only remote rehearsal for TW-OPEN-0063. No source admission."""
import copy
import json
import runpy
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PINS={
    "docs/PROJECT-CURRENT-STATE-R1.json": "1dec84a5113bc4a32ea7d2ae9d4a57abd145e27a",
    "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json": "4cc8719b299fc976d23a802760215279fa1bf215",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json": "5a64c1f08a0892a6ea4d05e41a7ffb0e1317b2fb",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-MATRIX-R1.json": "bb703a0fb3b1db7f92b90782eba7ae741f3cd108",
    "docs/TRANSMISSION-GENEALOGY-GRAPH-R1.json": "5ef9ca3e5507df6ea4250453cf7f663b3d2137cc"
}
DOC="docs/research/TIANWEN-15FF-R11-NANYANGTANG-FEMALE-CHANGSHENG-LOCATOR-R1.md"
DOC_SHA="48c6cb2d390e5bb690bc445a5e8a169ff8c2d2d3"
QUERY="docs/PROJECT-REGISTRY-QUERY-R2.json"
QUERY_SHA="75e33c1a4face3fcc165b742b8ad3df1a98621c6"
ID="TW-OPEN-0063"
VERSION="1.1658.0"
CP="TW-CHECKPOINT-15FF-R11-NANYANGTANG-FEMALE-CHANGSHENG-EVIDENCE-REVISION-20261207"
FOCUS=("13CU CURRENT ACTION 15FF-R11: TW-OPEN-0063 remains OPEN with same-holding female chart "
       "evidence: five female charts 60/60 vs 40/60; eight charts combined 88/88 vs 48/88; "
       "both Yin male and Yin female contradict sex-only wording. 1746 sources/346 shards, "
       "63 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. No independent edition "
       "or glyph correction; seek independent early Ziwei and Song-Yuan operational evidence.")

def need(ok, msg):
    if not ok:
        raise ValueError(msg)

def prepare(root, sp):
    helper=runpy.run_path(str(root/"scripts/prepare-tianwen-r11-case-risk.py"))
    ctx=runpy.run_path(str(root/"scripts/project-context-r2.py"))
    risk=runpy.run_path(str(root/"scripts/verify-research-omission-risk-ledger-r1.py"))
    repin=runpy.run_path(str(root/"scripts/prepare-tianwen-r11-bounded-source-admission.py"))["repin_query_request"]
    encode, paths, blob=helper["encode"], ctx["PATHS"], ctx["blob_sha"]
    need(sp["pins"]==PINS and set(PINS)==set(paths.values()), "pin scope")
    raw={p:(root/p).read_bytes() for p in PINS}
    need(all(blob(raw[p])==sha for p,sha in PINS.items()), "stale authority")
    need(blob((root/DOC).read_bytes())==DOC_SHA, "evidence drift")
    need(blob((root/QUERY).read_bytes())==QUERY_SHA, "query drift")
    data={k:json.loads(raw[p]) for k,p in paths.items()}
    s,l,m=data["state"],data["ledger"],data["manifest"]
    old=copy.deepcopy(l)
    need(s["schema_version"]=="1.1657.0" and len(l["issues"])==63
         and len(l["checkpoint_log"])==1088 and m["combined_source_count"]==1746
         and len(m["shards"])==346, "baseline")
    item=next(x for x in l["issues"] if x["id"]==ID)
    need(item["status"]=="OPEN" and item["priority"]=="P1"
         and len(item["history"])==1 and "女性未测" in item["evidence_boundary"], "issue drift")
    values={
      "source_refs":item["source_refs"]+[DOC],
      "evidence_boundary":"同藏本上册78幅长生诀小字男命顺、女命逆；下册64–65幅二阴男木三图逆排，"
        "下册118–120幅五女图三阳女逆、二阴女顺。女图60/60对40/60，八图合计88/88对48/88，"
        "为同一藏本限域图位比较，非预测准确率。替身JPEG与实测SHA-256绑定、馆方manifest定位，"
        "馆方原图字节未直接取得；不归因、不裁产品缺陷。",
      "missing_evidence":"独立早期刻本对应长生诀及可辨方向命图；馆方第78幅及命图原始图像字节、"
        "图文编纂或版刻证据。已核同本三阳女二阴女，不能视为其他版本或全114图。",
      "next_action":"核独立明清刻本长生诀及可辨阴男、阴女图；追查诀与图的版刻或编纂关系。"
        "馆方原图可公开取得时核字节；不重复已取得五女图。"
    }
    before={k:copy.deepcopy(item[k]) for k in values}
    item.update(values)
    item["history"].append({"event":"SCOPE_REVISION","date":"2026-12-07",
      "reason":"Same holding female chart direct image review; both Yin categories distinguish direction. No closure or independent edition claim.",
      "changed_fields":list(values),"previous_values":before,"evidence_refs":[DOC],"evidence_blob_sha":DOC_SHA})
    restored=copy.deepcopy(item)
    restored["history"].pop()
    restored.update(before)
    need(restored==next(x for x in old["issues"] if x["id"]==ID),"revision not reversible")
    need([x for x in l["issues"] if x["id"]!=ID]==[x for x in old["issues"] if x["id"]!=ID],"other issue drift")
    s["schema_version"],s["updated_at"]=VERSION,"2026-12-07"
    ha,rs=s["historical_audit"],s["research_execution_strategy"]
    ha["current_focus"].append(FOCUS)
    ha["research_omission_guard"].update(reviewed_state_version=VERSION,open_issues=63)
    prior="南阳堂上册78幅长生诀与下册64–65幅命图冲突已登记TW-OPEN-0063；待阳女、阴女命图、其他早刻长生诀及馆方原图互核，保留口诀与命图用法。"
    after="南阳堂TW-OPEN-0063已核同本阴男逆、阴女顺及三阳女逆；八图88/88对48/88。待其他早刻长生诀及命图、馆方原图和编纂关系互核，保留口诀与命图两种读法。"
    need(rs["next_deliverable"].count(prior)==1,"next wording drift")
    nxt=rs["next_deliverable"].replace(prior,after)
    rs["next_deliverable"]=nxt
    rs["breadth_first_progress"]+="\n"+FOCUS
    l["updated_at"]="2026-12-07"
    l["binding"].update(reviewed_state_version=VERSION,source_focus_count=len(ha["current_focus"]))
    l["checkpoint_log"].append({**l["checkpoint_log"][-1],"id":CP,"date":"2026-12-07","state_version":VERSION,
      "reviewed_issue_ids":[x["id"] for x in l["issues"]],"result":FOCUS,"evidence_refs":[DOC,QUERY],
      "unresolved_breadth_leads":[{"scope":"TW-OPEN-0059","status":"OPEN","next_evidence":nxt},
       {"scope":"TW-OPEN-0060","status":"OPEN","next_evidence":nxt},
       {"scope":ID,"status":"OPEN","next_evidence":item["next_action"]}]})
    risk["check_forward_only"](old,l)
    repl={paths[k]:encode(data[k],compact=k=="ledger") for k in ("state","ledger")}
    bindings={p:blob(repl.get(p,raw[p])) for p in paths.values()}
    repl[ctx["VIEW"]]=ctx["encode"](ctx["project"](data,bindings))
    repl[QUERY]=repin((root/QUERY).read_bytes(),CP,bindings[paths["manifest"]])
    need(set(repl)=={paths["state"],paths["ledger"],ctx["VIEW"],QUERY},"output scope")
    return repl

def candidate_blobs(root,repl):
    ctx=runpy.run_path(str(root/"scripts/project-context-r2.py"))
    return {p:ctx["blob_sha"](v) for p,v in repl.items()}

def preflight_sharded(root, sp, case="nanyangtang-female-evidence"):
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
    repl=prepare(root,sp)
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
    git("-c","user.name=R11 evidence revision rehearsal","-c","user.email=admission-rehearsal@example.invalid","commit","--no-gpg-sign","-m","Local isolated R11 sharded evidence revision rehearsal")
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
    print("TIANWEN_R11_NANYANG_FEMALE_EVIDENCE_PREFLIGHT="+json.dumps(result,ensure_ascii=False,separators=(",",":")),flush=True)
    target.unlink()
    need(not git("status","--porcelain"), "candidate checkout not clean after projection removal")


if __name__=="__main__":
    preflight_sharded(ROOT,{"pins":PINS,"version":VERSION})
