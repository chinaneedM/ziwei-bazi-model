#!/usr/bin/env python3
"""Bounded R11 Yuzhao registry candidate preflight; no remote writes."""
import json, runpy, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
PINS = json.loads("{\"docs/PROJECT-CURRENT-STATE-R1.json\":\"03aab7097bebf63858f0067b5bef1af918cfefb8\",\"docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json\":\"e9a7437c8d51961ed76f127c88a994e6791333c4\",\"docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json\":\"f61fe51d6f6beacf14d75482ffa691d90b84c570\",\"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json\":\"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60\",\"docs/FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-MATRIX-R1.json\":\"5919e1b6bbc3c4b150507c41a13ccc9e13d20f17\",\"docs/TRANSMISSION-GENEALOGY-GRAPH-R1.json\":\"5ef9ca3e5507df6ea4250453cf7f663b3d2137cc\"}")
SHARD = "docs/research/TIANWEN-15FF-R11-YUZHAO-SOURCE-SHARD-R1.json"
SHARD_SHA = "61850e9d2cc89545b4b80ecc9141b8548c461107"
DOC = "docs/research/TIANWEN-15FF-R11-YUZHAO-BOUNDED-ADMISSION-RECEIPT-R1.md"
QUERY = "docs/PROJECT-REGISTRY-QUERY-R2.json"
QUERY_SHA = "abdf5c6a41c111445ed346fd960ff1e04d10b271"
RECEIPT = json.loads("{\"query_id\":\"15FF-R11-yuzhao-witness-identity-and-variant-20261129\",\"checkpoint_id\":\"TW-CHECKPOINT-15FF-R11-MING-CASE-EVIDENCE-REVISION-20261129\",\"request_blob_sha\":\"abdf5c6a41c111445ed346fd960ff1e04d10b271\",\"registry_manifest_blob_sha\":\"f61fe51d6f6beacf14d75482ffa691d90b84c570\",\"status\":\"PASS\",\"scope\":\"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY\",\"files\":283,\"records\":1519,\"matching_files\":4,\"per_term_matching_files\":{\"1206553\":0,\"玉照定真\":0,\"玉照神應\":0,\"玉照神应\":0,\"玉照神經\":0,\"玉照神经\":0,\"NTUT-9910016157\":0,\"故庫018008\":0,\"故库018008\":0,\"BA78684928\":0,\"NA09025\":0,\"1m6t71w6ec2zu\":0,\"1m83vaqm6pzwm\":0,\"星學綱目正傳\":3,\"星学纲目正传\":0,\"1856007wq\":0,\"190282m\":0,\"190281x\":0,\"NLC511-023031404016761-25273\":1,\"KR3g0034\":0,\"張顒\":0,\"张颙\":0,\"藝術典/第565卷\":0,\"卦逢生氣\":0},\"hits\":[{\"path\":\"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json\",\"blob_sha\":\"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60\",\"terms\":[\"NLC511-023031404016761-25273\"]},{\"path\":\"docs/research/TIANWEN-15CB-XINGXUE-RUSSIA-MINGQING-VARIANTS-SOURCE-SHARD-R1.json\",\"blob_sha\":\"83fc135b83b50efe51e265826216e05e9e8f0a35\",\"terms\":[\"星學綱目正傳\"]},{\"path\":\"docs/research/TIANWEN-15CC-MINGSHI-YIWENZHI-NLC-SCAN-SOURCE-SHARD-R1.json\",\"blob_sha\":\"187ac72d8392323dad26ba7ea04fafe7d2bfd5fe\",\"terms\":[\"星學綱目正傳\"]},{\"path\":\"docs/research/TIANWEN-15CD-MINGSHI-CRITICAL-NOTE-SOURCE-SHARD-R1.json\",\"blob_sha\":\"a46627ee0080653d0596efa3872a878867b8f41e\",\"terms\":[\"星學綱目正傳\"]}],\"truncated\":false}")
VERSION = "1.1593.0"
CP = "TW-CHECKPOINT-15FF-R11-YUZHAO-BOUNDED-ADMISSION-20261129"
FOCUS = "13CU CURRENT ACTION 15FF-R11: four scoped Yuzhao records (one catalog, three received-text/facsimile carriers); 1523 sources/283 shards, 60 OPEN five P0, Matrix222/222, graph819/581, core CLOSED; no ancient physical glyph or direct lineage claim, no final acceptance."
NEXT = "15FF-R11：清理其余已积累候选、核独立明刊原叶与宋元引文；保留喬山堂己丑条件候选、TW-OPEN-0059/0060及五P0；不终验。"

def prepare(root):
    helper=runpy.run_path(str(root/"scripts/prepare-tianwen-r11-case-risk.py"))
    need,encode=helper["need"],helper["encode"]
    ctx=runpy.run_path(str(root/"scripts/project-context-r2.py"))
    risk=runpy.run_path(str(root/"scripts/verify-research-omission-risk-ledger-r1.py"))
    paths,blob=ctx["PATHS"],ctx["blob_sha"]
    raw={p:(root/p).read_bytes() for p in PINS}
    need(all(blob(raw[p])==sha for p,sha in PINS.items()),"stale authority")
    need(blob((root/QUERY).read_bytes())==QUERY_SHA,"stale query")
    data={k:json.loads(raw[p]) for k,p in paths.items()}
    s,l,m=(data[k] for k in ("state","ledger","manifest"))
    need(s["schema_version"]=="1.1592.0" and m["schema_version"]=="1.262.0" and m["combined_source_count"]==1519 and len(m["shards"])==282 and len(l["issues"])==60,"baseline")
    q=ctx["scan_registry"](root,list(RECEIPT["per_term_matching_files"]),20)
    for k in ("status","scope","files","records","matching_files","per_term_matching_files","truncated"):
        need(q[k]==RECEIPT[k],"query replay "+k)
    def identity(hits):
        return sorted((x["path"],x["blob_sha"],tuple(sorted(x["terms"]))) for x in hits)
    need(identity(q["hits"])==identity(RECEIPT["hits"]),"hit identity")
    sr=(root/SHARD).read_bytes()
    need(blob(sr)==SHARD_SHA,"candidate drift")
    sh=json.loads(sr)
    sources=sh["sources"]
    need(len(sources)==4 and len({x["source_id"] for x in sources})==4 and all(x["physical_glyph_authority"] is False for x in sources) and sorted(x["verification_status"] for x in sources)==["BIBLIOGRAPHIC_METADATA_ONLY"]+["RECEIVED_TEXT_VERIFIED"]*3,"candidate scope")
    need(not any(x["path"]==SHARD for x in m["shards"]),"already admitted")
    m["schema_version"],m["date"]="1.263.0","2026-11-29"
    m["shards"].append({"path":SHARD,"schema":sh["schema"],"blob_sha":blob(sr),"source_count":4})
    m["extension_source_count"]+=4
    m["combined_source_count"]+=4
    m["additional_research_evidence_15ff_r11_yuzhao"]=FOCUS+" "+DOC
    s["schema_version"],s["updated_at"]=VERSION,"2026-11-29"
    ha,rs=s["historical_audit"],s["research_execution_strategy"]
    ha["external_source_registry_extension_count"]=m["extension_source_count"]
    ha["external_source_registry_total_unique_count"]=m["combined_source_count"]
    ha["current_focus"].append(FOCUS)
    ha["research_omission_guard"].update(reviewed_state_version=VERSION,open_issues=60)
    rs["next_deliverable"]=NEXT
    rs["breadth_first_progress"]+="\n"+FOCUS
    l["updated_at"]="2026-11-29"
    l["binding"].update(reviewed_state_version=VERSION,source_focus_count=len(ha["current_focus"]))
    l["checkpoint_log"].append({**l["checkpoint_log"][-1],"id":CP,"date":"2026-11-29","state_version":VERSION,"reviewed_issue_ids":[x["id"] for x in l["issues"]],"result":FOCUS,"evidence_refs":[DOC,SHARD,QUERY],"unresolved_breadth_leads":[{"scope":i,"status":"OPEN","next_evidence":NEXT} for i in ("TW-OPEN-0059","TW-OPEN-0060")]})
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
        print("TIANWEN_R11_YUZHAO_PREFLIGHT="+json.dumps({"status":"PASS_PREPARED_NOT_PUBLISHED","version":VERSION,"candidate_blobs":{p:ctx["blob_sha"](v) for p,v in repl.items()}},ensure_ascii=False,separators=(",",":")))
    finally:
        for p,raw in prior.items():
            (root/p).write_bytes(raw)

if __name__=="__main__":
    preflight(ROOT)
