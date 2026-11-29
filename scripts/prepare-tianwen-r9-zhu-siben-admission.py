#!/usr/bin/env python3
"""Fixed R9 candidate preparation, read only; not a remote publisher."""
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = "docs/research/TIANWEN-15FF-R9-ZHU-SIBEN-COPY-CATALOG-ACCESSION-ADDENDUM-R1.md"
SHARD = "docs/research/TIANWEN-15FF-R9-ZHU-SIBEN-SOURCE-SHARD-R1.json"
PINS = {
    "docs/PROJECT-CURRENT-STATE-R1.json": "0941556eb2e9831152f827f18bc0a862b9e42778",
    "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json": "36b093fe46b718994b10790c93c4397a34f1519f",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json": "edb1a455670af504c42087d065743a28e3cbc7a9",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-MATRIX-R1.json": "5919e1b6bbc3c4b150507c41a13ccc9e13d20f17",
    "docs/TRANSMISSION-GENEALOGY-GRAPH-R1.json": "5ef9ca3e5507df6ea4250453cf7f663b3d2137cc"
}
QUERY = "docs/PROJECT-REGISTRY-QUERY-R2.json"
QUERY_SHA = "129276dd7fad7da99677785c2522592c285995ae"
VERSION = "1.1589.0"
CP = "TW-CHECKPOINT-15FF-R9-ZHU-SIBEN-ADMISSION-20261129"
OLD_TERMS = ["朱思本","Zhu Siben","貞一齋詩文稿","贞一斋诗文稿","貞一齋文","貞一齋雜著","贞一斋杂著","星命者說","星命者说","SSID-12387888","CADAL02099906","1l4ai49qjpeeq","BC10495393","BC09793882","BB04891843","BB10095693","1009808DC","1009808DD","4803713389","4803713397","443542","1272945","適園叢書第七集","適園叢書第九集"]
NEW_TERMS = ["BA78639184","179354AY","179354AZ","BC10237911","BC09434959","BA67169715","003132007007770","003132007007782","10076755432","10076755433","6402423963","6402423971","4104018413","4104018421","10279146","10279147","貞一齋詩文藳","貞一齋詩文稾","貞一齋雜著二卷","朱錬師文集","適園叢書第7集","適園叢書第9集","E||Id||32","E||Id||2"]
FOCUS = ("13CU CURRENT ACTION 15FF-R9: bounded Zhu Siben admission of four catalog records and one received text "
         "after two full-registry 24-term zero-hit scans and catalog/copy identity review. Five scoped records, "
         "no independent ancient witness increment, no original glyph adjudication or lineage edge. "
         "The ongoing 13CU research-family prefix remains unchanged to preserve G893 action compatibility. "
         "1510 sources/281 shards, 59 OPEN five P0, Matrix222/222, graph819/581, core CLOSED; no final breadth acceptance.")
NEXT = ("15FF-R10：优先清理既有宋元禄命—子平候选，按年干/日干、年月日时及月令/运法独立取证；"
        "朱思本宛委与适园目标原叶及版本关系保留OPEN；不因电子受读推定直接传承。五P0及TW-OPEN-0059保留，不终验。")

def need(ok, message):
    if not ok:
        raise ValueError(message)

def encode(value, compact=False):
    if compact:
        return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode()
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()

def prepare(root):
    ctx = runpy.run_path(str(root / "scripts/project-context-r2.py"))
    paths = ctx["PATHS"]
    blob = ctx["blob_sha"]
    raw = {p: (root / p).read_bytes() for p in PINS}
    need(all(blob(raw[p]) == sha for p, sha in PINS.items()), "stale R9 authoritative inputs")
    need(blob((root / QUERY).read_bytes()) == QUERY_SHA, "R9 query changed")
    data = {k: json.loads(raw[p]) for k, p in paths.items()}
    s, l, m = (data[k] for k in ("state", "ledger", "manifest"))
    need(s["schema_version"] == "1.1588.0" and m["schema_version"] == "1.260.0"
         and m["combined_source_count"] == 1505 and len(m["shards"]) == 280, "R9 baseline")
    need(len(l["issues"]) == 59 and len(l["checkpoint_log"]) == 1019
         and l["binding"]["latest_research_focus_prefix"] == "13CU", "R9 ledger baseline")
    for terms in (OLD_TERMS, NEW_TERMS):
        result = ctx["scan_registry"](root, terms, 20)
        need(result["files"] == 281 and result["records"] == 1505
             and result["matching_files"] == 0 and not result["truncated"], "R9 duplicate candidate")
    shard_raw = (root / SHARD).read_bytes()
    shard = json.loads(shard_raw)
    sources = shard["sources"]
    need(shard["schema"] == "TIANWEN-15FF-R9-ZHU-SIBEN-SOURCE-SHARD-R1"
         and len(sources) == 5 and len({x["source_id"] for x in sources}) == 5
         and all(x["physical_glyph_authority"] is False and x["evidence"] == DOC for x in sources)
         and sorted(x["verification_status"] for x in sources) == ["BIBLIOGRAPHIC_METADATA_ONLY"]*4+["RECEIVED_TEXT_VERIFIED"],
         "R9 exact candidate grades")
    need(not any(x["path"] == SHARD for x in m["shards"]), "already admitted")
    m["schema_version"], m["date"] = "1.261.0", "2026-11-29"
    m["shards"].append({"path": SHARD, "schema": shard["schema"], "blob_sha": blob(shard_raw), "source_count": 5})
    m["extension_source_count"] += 5
    m["combined_source_count"] += 5
    m["additional_research_evidence_15ff_r9"] = "Four catalog records and one received text; no ancient glyph or direct-lineage authority. " + DOC
    s["schema_version"], s["updated_at"] = VERSION, "2026-11-29"
    ha, rs = s["historical_audit"], s["research_execution_strategy"]
    ha["external_source_registry_extension_count"] = m["extension_source_count"]
    ha["external_source_registry_total_unique_count"] = m["combined_source_count"]
    ha["current_focus"].append(FOCUS)
    ha["research_omission_guard"]["reviewed_state_version"] = VERSION
    rs["next_deliverable"] = NEXT
    rs["breadth_first_progress"] += "\n" + FOCUS
    l["updated_at"] = "2026-11-29"
    l["binding"].update(reviewed_state_version=VERSION, source_focus_count=len(ha["current_focus"]))
    issue = next(x for x in l["issues"] if x["id"] == "TW-OPEN-0059")
    previous = {k: issue[k] for k in ("evidence_boundary", "next_action")}
    issue["evidence_boundary"] += " R9: two complete literal rounds and identity review support four catalog records and one received text, not original glyphs or independent ancient witnesses. " + DOC
    issue["next_action"] = NEXT
    issue["source_refs"].extend(p for p in (DOC, SHARD) if p not in issue["source_refs"])
    issue["history"].append({"event": "EVIDENCE_SCOPE_REVISION", "date": "2026-11-29",
        "changed_fields": ["evidence_boundary", "next_action"], "previous_fields": previous,
        "reason": "Bounded R9 catalog and received-text admission, not historical resolution.",
        "evidence_refs": [DOC, SHARD]})
    l["checkpoint_log"].append({**l["checkpoint_log"][-1], "id": CP, "date": "2026-11-29",
        "state_version": VERSION, "result": FOCUS, "evidence_refs": [DOC, SHARD, QUERY],
        "unresolved_breadth_leads": [{"scope": "TW-OPEN-0059", "status": "OPEN", "next_evidence": NEXT}]})
    risk = runpy.run_path(str(root / "scripts/verify-research-omission-risk-ledger-r1.py"))
    risk["check_forward_only"](json.loads(raw[paths["ledger"]]), l)
    replacements = {paths[k]: encode(data[k], compact=k=="ledger") for k in ("state", "ledger", "manifest")}
    bindings = {p: blob(replacements.get(p, raw[p])) for p in paths.values()}
    replacements[ctx["VIEW"]] = ctx["encode"](ctx["project"](data, bindings))
    replacements[DOC] = (root / DOC).read_bytes() + ("\n## 4. R9正式有限准入\n\n" + FOCUS + "\n").encode()
    for p in ("docs/TIANWEN-BAZI-HISTORICAL-OUTLINE-R1.md", "docs/TIANWEN-DUAL-HISTORY-COVERAGE-ATLAS-R1.md"):
        replacements[p] = (root / p).read_bytes() + ("\n\n### 15FF-R9｜朱思本星命分类的书目和受读证据\n\n"
            "[考据记录](research/TIANWEN-15FF-R9-ZHU-SIBEN-COPY-CATALOG-ACCESSION-ADDENDUM-R1.md)；"
            "五星与三命输入区分，原叶、日主机制及传承关系仍未定。四馆目一受读，非五份独立古代证言。\n").encode()
    return replacements
