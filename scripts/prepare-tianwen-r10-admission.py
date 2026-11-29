#!/usr/bin/env python3
"""Pinned R10 read-only candidate preparation; no remote writer."""
import json
import runpy
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
DOC = "docs/research/TIANWEN-15FF-R10-BOUNDED-ADMISSION-RECEIPT-R1.md"
SHARD = "docs/research/TIANWEN-15FF-R10-HISTORIOGRAPHY-AND-PATTERN-SOURCE-SHARD-R1.json"
SHARD_SHA = "7098d26c6f64b24cbb9e531905a1673ce0397285"
PINS = {
    "docs/PROJECT-CURRENT-STATE-R1.json": "61f2707d72b96be800c568725404763ab0039e00",
    "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json": "88c60543d36a13918e819cb32592d0f6a75e6e78",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json": "98ecd00aec8d20aed5d0acf81b76eaf78127eb06",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-MATRIX-R1.json": "5919e1b6bbc3c4b150507c41a13ccc9e13d20f17",
    "docs/TRANSMISSION-GENEALOGY-GRAPH-R1.json": "5ef9ca3e5507df6ea4250453cf7f663b3d2137cc"
}
QUERY = "docs/PROJECT-REGISTRY-QUERY-R2.json"
QUERY_SHA = "c057f9dca203f4db0975e6d719b1bb087f748722"
VERSION = "1.1590.0"
CP = "TW-CHECKPOINT-15FF-R10-HISTORIOGRAPHY-AND-PATTERN-ADMISSION-20261129"
RECEIPTS = json.loads("[{\"run\":46245685556,\"job\":141292175548,\"result\":{\"query_id\":\"15FF-R10-liu-yu-yinuebian-day-master-attribution-20261129\",\"checkpoint_id\":\"TW-CHECKPOINT-15FF-R9-ZHU-SIBEN-ADMISSION-20261129\",\"request_blob_sha\":\"41b85fc6330c701b0213098ccabc3b0304b9f9e3\",\"registry_manifest_blob_sha\":\"98ecd00aec8d20aed5d0acf81b76eaf78127eb06\",\"status\":\"PASS\",\"scope\":\"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY\",\"files\":282,\"records\":1510,\"matching_files\":0,\"per_term_matching_files\":{\"已瘧編\":0,\"己瘧編\":0,\"巳瘧編\":0,\"已疟编\":0,\"己疟编\":0,\"巳疟编\":0,\"HY5912\":0,\"1kuso97ilswf9\":0,\"15226-1449\":0,\"00/08/71/55\":0,\"BA63412764\":0,\"徐彦昇\":0,\"徐彥昇\":0,\"徐彥章\":0,\"徐彦章\":0,\"十二時皆生於日\":0,\"十二时皆生于日\":0,\"日干最為重\":0,\"日于最爲重\":0,\"歸重于日主\":0,\"歸重於日主\":0,\"第630卷\":0,\"藝術典630\":0,\"星命部雜錄\":0},\"hits\":[],\"truncated\":false}},{\"run\":46246189573,\"job\":141293761522,\"result\":{\"query_id\":\"15FF-R10-zhu-bian-luoluzi-and-modern-debate-20261129\",\"checkpoint_id\":\"TW-CHECKPOINT-15FF-R9-ZHU-SIBEN-ADMISSION-20261129\",\"request_blob_sha\":\"e5335f8c38ad264bdfa118d43b32976866fd9a5f\",\"registry_manifest_blob_sha\":\"98ecd00aec8d20aed5d0acf81b76eaf78127eb06\",\"status\":\"PASS\",\"scope\":\"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY\",\"files\":282,\"records\":1510,\"matching_files\":0,\"per_term_matching_files\":{\"103460\":0,\"103501\":0,\"曲洧舊聞\":0,\"曲洧旧闻\":0,\"朱弁\":0,\"珞錄三命賦\":0,\"珞录三命赋\":0,\"周靈王太子晉\":0,\"周灵王太子晋\":0,\"06904\":0,\"411999013162\":0,\"CADAL06063201\":0,\"BB03334331\":0,\"徐子平相关事迹辨证\":0,\"徐子平相关事迹辩证\":0,\"72ba655ac5704901e32ba76f2d1e4d3b\":0,\"董向慧\":0,\"徐子平与“子平术”考证\":0,\"10.15981/j.cnki.dongyueluncong.2011.02.013\":0,\"ec7674a0155c74d1af85936fba3ff7e2\":0,\"四庫本〈珞琭子賦注〉研究\":0,\"四库本〈珞琭子赋注〉研究\":0,\"五行精纪〉与〈三命通会\":0,\"沈敕楚山書屋\":0},\"hits\":[],\"truncated\":false}},{\"run\":46246482008,\"job\":141294667514,\"result\":{\"query_id\":\"15FF-R10-quwei-1936-printed-reading-and-surrogate-identity-20261129\",\"checkpoint_id\":\"TW-CHECKPOINT-15FF-R9-ZHU-SIBEN-ADMISSION-20261129\",\"request_blob_sha\":\"ed587e992bf87168d0ad168b75935ea4602e43a6\",\"registry_manifest_blob_sha\":\"98ecd00aec8d20aed5d0acf81b76eaf78127eb06\",\"status\":\"PASS\",\"scope\":\"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY\",\"files\":282,\"records\":1510,\"matching_files\":1,\"per_term_matching_files\":{\"96229\":1,\"712931\":0,\"3526132\":0,\"12518671\":0,\"NLC416-06jh008784-96229\":0,\"06jh008784\":0,\"珞琭三命賦\":0,\"珞琭三命赋\":0,\"懸壺化杖\":0,\"悬壶化杖\":0,\"世傳珞琭\":0,\"世传珞琭\":0,\"氣質卑弱\":0,\"气质卑弱\":0,\"辭語侵淺\":0,\"辞语侵浅\":0,\"GJ2303249\":0,\"NA09561\":0,\"1m588tuy22xhm\":0,\"SK1856\":0,\"1juriqz0kni9e\":0,\"NGJ89241199902262773258\":0,\"1lvi9b05yemne\":0,\"NLC892-411999013162-103501\":0},\"hits\":[{\"path\":\"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json\",\"blob_sha\":\"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60\",\"terms\":[\"96229\"]}],\"truncated\":false}},{\"run\":46246827457,\"job\":141295761141,\"result\":{\"query_id\":\"15FF-R10-joseon-yuanyuan-pattern-structure-study-identities-20261129\",\"checkpoint_id\":\"TW-CHECKPOINT-15FF-R9-ZHU-SIBEN-ADMISSION-20261129\",\"request_blob_sha\":\"c057f9dca203f4db0975e6d719b1bb087f748722\",\"registry_manifest_blob_sha\":\"98ecd00aec8d20aed5d0acf81b76eaf78127eb06\",\"status\":\"PASS\",\"scope\":\"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY\",\"files\":282,\"records\":1510,\"matching_files\":3,\"per_term_matching_files\":{\"461225367\":0,\"461225369\":0,\"ART003053572\":0,\"10.55793/jkhc.2024.18.227\":0,\"우연화\":0,\"Woo Yeon-Hwa\":0,\"자평삼명통변연원』의 관격론 고찰\":0,\"ART003272446\":0,\"김경혜\":0,\"재격론 비교\":0,\"KINX2025240600\":0,\"MONO12023000012674\":1,\"9788962910131\":1,\"이명재\":1,\"0002973062\":0,\"0002973063\":0,\"B000071933\":0,\"서자평과 서대승 동일인설\":0,\"김미석\":0,\"看命入式에 관한 硏究\":0,\"박재규\":0,\"김효중\":0,\"000000134095\":2,\"000000724230\":1},\"hits\":[{\"path\":\"docs/research/TIANWEN-13ZU-JOSEON-ZIWEI-BAZI-SOURCE-SHARD-R1.json\",\"blob_sha\":\"2e2f1d364b2d3239f9fb2ebf98385ed14f0faea4\",\"terms\":[\"000000134095\",\"000000724230\"]},{\"path\":\"docs/research/TIANWEN-14G-JIELAN-NLK-ZIPING-SOURCE-SHARD-R1.json\",\"blob_sha\":\"4236f7db18bb5cf3560466688ed503410e79a7fd\",\"terms\":[\"MONO12023000012674\",\"9788962910131\",\"이명재\"]},{\"path\":\"docs/research/TIANWEN-14X-KU-SANCHE-1518-CATALOG-SOURCE-SHARD-R1.json\",\"blob_sha\":\"e4b0563d60a2dad0eadd0492bae72caed7a85adf\",\"terms\":[\"000000134095\"]}],\"truncated\":false}}]")
FOCUS = ("13CU CURRENT ACTION 15FF-R10: bounded admission of nine records after four full registry scans "
         "and identity review: three catalog records, two received/modern print readings, four modern scholarship indices. "
         "Existing Joseon catalog and translation reused. No ancient glyph authority, independent ancient witness, "
         "lineage edge or new algorithm ruling. 1519 sources/282 shards, 59 OPEN five P0, Matrix222/222, "
         "graph819/581, core CLOSED; no final breadth acceptance.")
NEXT = ("15FF-R11：优先宋元实际命例年干/日干参照、1600明刊月令与格局取用原文及早期紫微术式证据，"
        "不继续重复同题馆目；保留朱弁/刘玉/朝鲜未获原叶、五P0及TW-OPEN-0059，不终验。")
def need(ok, message):
    if not ok:
        raise ValueError(message)
def encode(value, compact=False):
    if compact:
        return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode()
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
def prepare(root):
    ctx = runpy.run_path(str(root / "scripts/project-context-r2.py"))
    paths, blob = ctx["PATHS"], ctx["blob_sha"]
    raw = {p: (root / p).read_bytes() for p in PINS}
    need(all(blob(raw[p]) == sha for p, sha in PINS.items()), "stale R10 authoritative inputs")
    need(blob((root / QUERY).read_bytes()) == QUERY_SHA, "R10 query changed")
    data = {k: json.loads(raw[p]) for k, p in paths.items()}
    s, l, m = (data[k] for k in ("state", "ledger", "manifest"))
    need(s["schema_version"] == "1.1589.0" and m["schema_version"] == "1.261.0"
         and m["combined_source_count"] == 1510 and len(m["shards"]) == 281, "R10 baseline")
    need(len(l["issues"]) == 59 and len(l["checkpoint_log"]) == 1020
         and l["binding"]["latest_research_focus_prefix"] == "13CU", "R10 ledger baseline")
    for row in RECEIPTS:
        expected = row["result"]
        result = ctx["scan_registry"](root, list(expected["per_term_matching_files"]), 20)
        # JSON numeric keys can be reordered in transport; compare hit identities and sorted terms.
        for k in ("status", "scope", "files", "records", "matching_files", "per_term_matching_files", "truncated"):
            need(result[k] == expected[k], "R10 query replay drift " + k)
        def identity(hits):
            return sorted((x["path"], x["blob_sha"], tuple(sorted(x["terms"]))) for x in hits)
        need(identity(result["hits"]) == identity(expected["hits"]), "R10 hit identity drift")
    shard_raw = (root / SHARD).read_bytes()
    need(blob(shard_raw) == SHARD_SHA, "R10 candidate changed")
    shard = json.loads(shard_raw)
    sources = shard["sources"]
    need(shard["schema"] == "TIANWEN-15FF-R10-HISTORIOGRAPHY-AND-PATTERN-SOURCE-SHARD-R1"
         and len(sources) == 9 and len({x["source_id"] for x in sources}) == 9
         and all(x["physical_glyph_authority"] is False for x in sources)
         and sorted(x["verification_status"] for x in sources) == ["BIBLIOGRAPHIC_METADATA_ONLY"]*7+["RECEIVED_TEXT_VERIFIED"]*2,
         "R10 exact candidate grades")
    need(not any(x["path"] == SHARD for x in m["shards"]), "already admitted")
    m["schema_version"], m["date"] = "1.262.0", "2026-11-29"
    m["shards"].append({"path": SHARD, "schema": shard["schema"], "blob_sha": blob(shard_raw), "source_count": 9})
    m["extension_source_count"] += 9
    m["combined_source_count"] += 9
    m["additional_research_evidence_15ff_r10"] = FOCUS + " " + DOC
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
    issue["evidence_boundary"] += " R10: nine bounded sources after four queries and deduplication; no ancient glyph or lineage adjudication. " + DOC
    issue["next_action"] = NEXT
    issue["source_refs"].extend(p for p in (DOC, SHARD) if p not in issue["source_refs"])
    issue["history"].append({"event": "EVIDENCE_SCOPE_REVISION", "date": "2026-11-29",
        "changed_fields": ["evidence_boundary", "next_action"], "previous_fields": previous,
        "reason": "Bounded R10 catalog, received text and scholarship admission, not historical resolution.",
        "evidence_refs": [DOC, SHARD]})
    l["checkpoint_log"].append({**l["checkpoint_log"][-1], "id": CP, "date": "2026-11-29",
        "state_version": VERSION, "result": FOCUS, "evidence_refs": [DOC, SHARD, QUERY],
        "unresolved_breadth_leads": [{"scope": "TW-OPEN-0059", "status": "OPEN", "next_evidence": NEXT}]})
    risk = runpy.run_path(str(root / "scripts/verify-research-omission-risk-ledger-r1.py"))
    risk["check_forward_only"](json.loads(raw[paths["ledger"]]), l)
    replacements = {paths[k]: encode(data[k], compact=k=="ledger") for k in ("state", "ledger", "manifest")}
    bindings = {p: blob(replacements.get(p, raw[p])) for p in paths.values()}
    replacements[ctx["VIEW"]] = ctx["encode"](ctx["project"](data, bindings))
    replacements[DOC] = (root / DOC).read_bytes() + ("\n## 正式有限准入\n\n" + FOCUS + "\n").encode()
    for p in ("docs/TIANWEN-BAZI-HISTORICAL-OUTLINE-R1.md", "docs/TIANWEN-DUAL-HISTORY-COVERAGE-ATLAS-R1.md"):
        replacements[p] = (root / p).read_bytes() + ("\n\n### 15FF-R10｜早期子平归属与格局文献\n\n"
            "[有限准入记录](research/TIANWEN-15FF-R10-BOUNDED-ADMISSION-RECEIPT-R1.md)；"
            "刘玉、朱弁传本与现代史学争论分层，朝鲜目录复用，目标原叶和具体术法传承仍待证。\n").encode()
    return replacements
