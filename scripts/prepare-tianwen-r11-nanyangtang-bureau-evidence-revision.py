#!/usr/bin/env python3
"""Fixed, read-only remote rehearsal for TW-OPEN-0061. No source admission."""
import copy
import json
import runpy
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PINS={
    "docs/PROJECT-CURRENT-STATE-R1.json": "4d34c7355f26d4fd744d4ca50323a5abcb60c3ac",
    "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json": "94fad33c4cd9dc7d1c40731301d767bfab7d3ad9",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json": "98f67e8425dd8a12ee2e420f38b1d49d5908c190",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-MATRIX-R1.json": "bb703a0fb3b1db7f92b90782eba7ae741f3cd108",
    "docs/TRANSMISSION-GENEALOGY-GRAPH-R1.json": "5ef9ca3e5507df6ea4250453cf7f663b3d2137cc"
}
DOC="docs/research/TIANWEN-15AM-JIELAN-FIVE-BUREAU-BIRTHDAY-VS-XUDAOZANG-YEAR-BRANCH-ZIWEI-R1.md"
DOC_SHA="cdfd0e0390400c83c266faf92e9ef1d4133175db"
QUERY="docs/PROJECT-REGISTRY-QUERY-R2.json"
QUERY_SHA="6cd3660fd952554fc977a476c731612bcf62a7a8"
ID="TW-OPEN-0061"
VERSION="1.1661.0"
CP="TW-CHECKPOINT-15FF-R11-NANYANGTANG-BUREAU-EVIDENCE-REVISION-20261208"
FOCUS=("13CU CURRENT ACTION 15FF-R11: TW-OPEN-0061 remains OPEN; Nanyang upper 84/85 "
       "verified public surrogate bytes and official manifest mapping. Gold 30/30; wood printed "
       "day 12 in Chen and Si, missing day 11, 29/30 occurrences compatible, 28/30 unique days. "
       "Different from Xingge received variants; TN208 supports day 11 but does not establish lineage. "
       "1748 sources/348 shards, 63 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. "
       "No native image, independent edition adjudication, source admission or algorithm defect.")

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
    need(s["schema_version"]=="1.1660.0" and len(l["issues"])==63
         and len(l["checkpoint_log"])==1091 and m["combined_source_count"]==1748
         and len(m["shards"])==348, "baseline")
    item=next(x for x in l["issues"] if x["id"]==ID)
    need(item["status"]=="OPEN" and item["priority"]=="P1"
         and len(item["history"])==1 and "南阳堂原图无法重新取得" in item["evidence_boundary"], "issue drift")
    values={
      "evidence_boundary":"星格电子表木三局缺初五、初九重见寅辰，金四局缺三十；独立复算147/150唯一相符、148/149出现值相符。"
        "南阳堂子060-0001上册84、85幅公开替身已实取并核SHA256及馆方manifest；金四亥宫初一、三十齐，30/30相合；"
        "木三寅初三初五、辰初一初九十二，巳亦十二，缺十一，29/30出现值相合、28/30唯一相合。"
        "南阳堂辰宫异文与星格寅宫异文不同；TN208另件支持辰十一。原始读数不覆盖，条件校改不等于原字终裁或算法缺陷。",
      "missing_evidence":"星格表格实际底本身份、其他可定年独立印本的木三寅辰巳及金四亥宫对应原页；"
        "馆方6300像素native字节与现有公开替身的关系；区分刻字、传抄、现代录入和术式差异。已取84、85幅无需重复。",
      "next_action":"保留南阳堂辰巳重十二及缺十一、星格寅初九重列及金局缺三十两类异文；"
        "寻找独立早刻对应图、核星格底本及可公开取得的馆方native。不以公式或TN208旁证替代目标原字，不再重复已取84、85幅。"
    }
    before={k:copy.deepcopy(item[k]) for k in values}
    item.update(values)
    item["history"].append({"event":"SCOPE_REVISION","date":"2026-12-08",
      "reason":"Hash-verified same-holding public surrogates 84/85 and visual collation; gold complete, wood printed duplicate day twelve distinct from received variants. No closure or independent edition claim.",
      "changed_fields":list(values),"previous_values":before,"evidence_refs":[DOC],"evidence_blob_sha":DOC_SHA})
    restored=copy.deepcopy(item)
    restored["history"].pop()
    restored.update(before)
    need(restored==next(x for x in old["issues"] if x["id"]==ID),"revision not reversible")
    need([x for x in l["issues"] if x["id"]!=ID]==[x for x in old["issues"] if x["id"]!=ID],"other issue drift")
    s["schema_version"],s["updated_at"]=VERSION,"2026-12-08"
    ha,rs=s["historical_audit"],s["research_execution_strategy"]
    ha["current_focus"].append(FOCUS)
    ha["research_omission_guard"].update(reviewed_state_version=VERSION,open_issues=63)
    prior="五局表两条受读及0061专项正式登记后，木三初五/初九、金四三十日原叶及具体底本身份仍待证；不再扩大现代镜像，回到独立早期紫微实际术式与宋元日干参照，全部未决保持。"
    after="TW-OPEN-0061已核南阳堂84/85幅公开替身及馆方定位：金四30/30，木三辰巳重十二缺十一，与星格寅宫异文有别；保留星格底本、独立早刻及馆方native待核，不再重复已取图。回到独立早期紫微实际术式与宋元日干参照，全部未决保持。"
    need(rs["next_deliverable"].count(prior)==1,"next wording drift")
    nxt=rs["next_deliverable"].replace(prior,after)
    rs["next_deliverable"]=nxt
    rs["breadth_first_progress"]+="\n"+FOCUS
    l["updated_at"]="2026-12-08"
    l["binding"].update(reviewed_state_version=VERSION,source_focus_count=len(ha["current_focus"]))
    l["checkpoint_log"].append({**l["checkpoint_log"][-1],"id":CP,"date":"2026-12-08","state_version":VERSION,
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

def preflight_sharded(root, sp, case="nanyangtang-bureau-evidence"):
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
    print("TIANWEN_R11_NANYANG_BUREAU_EVIDENCE_PREFLIGHT="+json.dumps(result,ensure_ascii=False,separators=(",",":")),flush=True)
    target.unlink()
    need(not git("status","--porcelain"), "candidate checkout not clean after projection removal")


if __name__=="__main__":
    preflight_sharded(ROOT,{"pins":PINS,"version":VERSION})
