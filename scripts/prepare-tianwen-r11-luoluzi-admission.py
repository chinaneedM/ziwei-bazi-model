#!/usr/bin/env python3
"""Bounded R11 Luoluzi registry candidate preflight; no remote writes."""
import json, runpy, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
PINS = json.loads("{\"docs/PROJECT-CURRENT-STATE-R1.json\":\"08a7fb39069f961b4b5845cab0680c97d66b3b21\",\"docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json\":\"ad4d0821a90cec4896f31028cd0d27aa88f3d474\",\"docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json\":\"5b74f0f6e526e0ccadf36f0c1dcea20686d7c2ef\",\"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json\":\"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60\",\"docs/FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-MATRIX-R1.json\":\"5919e1b6bbc3c4b150507c41a13ccc9e13d20f17\",\"docs/TRANSMISSION-GENEALOGY-GRAPH-R1.json\":\"5ef9ca3e5507df6ea4250453cf7f663b3d2137cc\"}")
SHARD = "docs/research/TIANWEN-15FF-R11-LUOLUZI-EDITION-SOURCE-SHARD-R1.json"
SHARD_SHA = "3b2e5d061cc3daaa42bd11835a158c05f259e408"
DOC = "docs/research/TIANWEN-15FF-R11-LUOLUZI-THREE-COMMENTATORS-IMPLICIT-HE-AND-LU-R1.md"
QUERY = "docs/PROJECT-REGISTRY-QUERY-R2.json"
QUERY_SHA = "8483d9d1115df99e255c4c01b2993d0ebdef9c28"
RECEIPT = json.loads("{\"query_id\":\"15FF-R11-luoluzi-qing-imprints-and-1939-identity-20261201\",\"checkpoint_id\":\"TW-CHECKPOINT-15FF-R11-YUZHAO-BOUNDED-ADMISSION-20261129\",\"request_blob_sha\":\"8483d9d1115df99e255c4c01b2993d0ebdef9c28\",\"registry_manifest_blob_sha\":\"5b74f0f6e526e0ccadf36f0c1dcea20686d7c2ef\",\"status\":\"PASS\",\"scope\":\"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY\",\"files\":284,\"records\":1523,\"matching_files\":1,\"per_term_matching_files\":{\"20674\":0,\"229952\":0,\"1462493317\":0,\"NLC416-06jh007403-20674\":0,\"06jh007403\":0,\"CADAL08000351\":0,\"CMHJH079\":0,\"NLC892-412000005065-5568\":0,\"412000005065\":0,\"NLC892-001913784-229952\":0,\"001913784\":0,\"BA62779606\":0,\"BA8697278X\":0,\"BA86908973\":0,\"1971712334764273963\":0,\"ErgFzgEACAAJ\":0,\"06580\":0,\"NGJ892411999013121121839\":0,\"NGJ892411999013119119929\":0,\"1lmyhwrfn0opf\":0,\"珞琭子賦註\":0,\"珞琭子赋注\":0,\"珞琭子賦注\":1,\"珞琭子賦註二卷\":0},\"hits\":[{\"path\":\"docs/research/TIANWEN-13ZO-LUOLUZI-SOURCE-SHARD-R1.json\",\"blob_sha\":\"d1b4e09b8d74517633b8517ba06bb4129aacb26f\",\"terms\":[\"珞琭子賦注\"]}],\"truncated\":false}")
VERSION = "1.1594.0"
CP = "TW-CHECKPOINT-15FF-R11-LUOLUZI-BOUNDED-ADMISSION-20261201"
FOCUS = "13CU CURRENT ACTION 15FF-R11: three scoped Luoluzi edition carriers (two Qing catalog records, one 1939 received print); 1526 sources/284 shards, 60 OPEN five P0, Matrix222/222, graph819/581, core CLOSED; no ancient physical glyph or independent lineage claim, no final acceptance."
NEXT = "15FF-R11：转向可获取的宋元引文、独立明刊原叶及早期紫微主干证据；保留珞琭子两清刊目标叶未核、喬山堂己丑条件候选、TW-OPEN-0059/0060及五P0；不终验。"

def prepare(root):
    helper=runpy.run_path(str(root/"scripts/prepare-tianwen-r11-case-risk.py"))
    need,encode=helper["need"],helper["encode"]
    ctx=runpy.run_path(str(root/"scripts/project-context-r2.py"))
    risk=runpy.run_path(str(root/"scripts/verify-research-omission-risk-ledger-r1.py"))
    paths,blob=ctx["PATHS"],ctx["blob_sha"]
    raw={p:(root/p).read_bytes() for p in PINS}
    need(all(blob(raw[p])==sha for p,sha in PINS.items()),"stale authority")
    need(blob((root/QUERY).read_bytes())==QUERY_SHA,"stale query")
    need(blob((root/DOC).read_bytes())=="01a40ad26fe628b4739132d9c96161f5feba3386","stale evidence document")
    data={k:json.loads(raw[p]) for k,p in paths.items()}
    s,l,m=(data[k] for k in ("state","ledger","manifest"))
    need(s["schema_version"]=="1.1593.0" and m["schema_version"]=="1.263.0" and m["combined_source_count"]==1523 and len(m["shards"])==283 and len(l["issues"])==60,"baseline")
    q=ctx["run_request"](root)
    for k in ("query_id","checkpoint_id","request_blob_sha","registry_manifest_blob_sha"):
        need(q[k]==RECEIPT[k],"query binding "+k)
    for k in ("status","scope","files","records","matching_files","per_term_matching_files","truncated"):
        need(q[k]==RECEIPT[k],"query replay "+k)
    def identity(hits):
        return sorted((x["path"],x["blob_sha"],tuple(sorted(x["terms"]))) for x in hits)
    need(identity(q["hits"])==identity(RECEIPT["hits"]),"hit identity")
    sr=(root/SHARD).read_bytes()
    need(blob(sr)==SHARD_SHA,"candidate drift")
    sh=json.loads(sr)
    sources=sh["sources"]
    need(len(sources)==3 and len({x["source_id"] for x in sources})==3 and all(x["physical_glyph_authority"] is False for x in sources) and sorted(x["verification_status"] for x in sources)==["BIBLIOGRAPHIC_METADATA_ONLY"]*2+["RECEIVED_TEXT_VERIFIED"],"candidate scope")
    need(not any(x["path"]==SHARD for x in m["shards"]),"already admitted")
    m["schema_version"],m["date"]="1.264.0","2026-12-01"
    m["shards"].append({"path":SHARD,"schema":sh["schema"],"blob_sha":blob(sr),"source_count":3})
    m["extension_source_count"]+=3
    m["combined_source_count"]+=3
    m["additional_research_evidence_15ff_r11_luoluzi"]=FOCUS+" "+DOC
    s["schema_version"],s["updated_at"]=VERSION,"2026-12-01"
    ha,rs=s["historical_audit"],s["research_execution_strategy"]
    ha["external_source_registry_extension_count"]=m["extension_source_count"]
    ha["external_source_registry_total_unique_count"]=m["combined_source_count"]
    ha["current_focus"].append(FOCUS)
    ha["research_omission_guard"].update(reviewed_state_version=VERSION,open_issues=60)
    rs["next_deliverable"]=NEXT
    rs["breadth_first_progress"]+="\n"+FOCUS
    l["updated_at"]="2026-12-01"
    l["binding"].update(reviewed_state_version=VERSION,source_focus_count=len(ha["current_focus"]))
    l["checkpoint_log"].append({**l["checkpoint_log"][-1],"id":CP,"date":"2026-12-01","state_version":VERSION,"reviewed_issue_ids":[x["id"] for x in l["issues"]],"result":FOCUS,"evidence_refs":[DOC,SHARD,QUERY],"unresolved_breadth_leads":[{"scope":i,"status":"OPEN","next_evidence":NEXT} for i in ("TW-OPEN-0059","TW-OPEN-0060")]})
    old=json.loads(raw[paths["ledger"]])
    need(l["issues"]==old["issues"],"issue drift")
    risk["check_forward_only"](old,l)
    repl={paths[k]:encode(data[k],compact=k=="ledger") for k in ("state","ledger","manifest")}
    bindings={p:blob(repl.get(p,raw[p])) for p in paths.values()}
    repl[ctx["VIEW"]]=ctx["encode"](ctx["project"](data,bindings))
    repl[DOC]=(root/DOC).read_bytes()+("\n## 正式有限准入\n\n"+FOCUS+"\n").encode()
    return repl

def preflight(root):
    ctx=runpy.run_path(str(root/"scripts/project-context-r2.py"))
    repl=prepare(root)
    prior={p:(root/p).read_bytes() for p in repl}
    try:
        for p,raw in repl.items():
            (root/p).write_bytes(raw)
        for cmd in (["python","scripts/verify-project-continuity-state-r1.py"],["python","scripts/verify-historical-source-registry-extensions-r1.py"],["python","scripts/verify-research-omission-risk-ledger-r1.py","--check-parent"],["python","scripts/project-context-r2.py","verify"],["python","scripts/project-context-r2.py","request"],["python","-m","unittest","discover","-s","tests","-p","test_research_omission_risk_ledger_r1.py"],["python","-m","unittest","discover","-s","tests","-p","test_project_context_r2.py"]):
            subprocess.run(cmd,cwd=root,check=True)
        print("TIANWEN_R11_LUOLUZI_PREFLIGHT="+json.dumps({"status":"PASS_PREPARED_NOT_PUBLISHED","version":VERSION,"candidate_blobs":{p:ctx["blob_sha"](v) for p,v in repl.items()}},ensure_ascii=False,separators=(",",":")))
    finally:
        for p,raw in prior.items():
            (root/p).write_bytes(raw)

if __name__=="__main__":
    preflight(ROOT)
