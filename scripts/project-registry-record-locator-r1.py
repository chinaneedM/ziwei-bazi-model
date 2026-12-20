#!/usr/bin/env python3
"""Read-only, bounded source-record navigation; never a semantic dedup verdict."""
import argparse
import json
import runpy
from pathlib import Path

MAX_CHARS = 3000


def project(root, r2, terms, receipt, offset=0, limit=10):
    if not 0 <= offset or not 1 <= limit <= 20:
        raise ValueError("invalid page")
    if receipt["status"] != "PASS" or receipt["scope"] != "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY":
        raise ValueError("invalid scan receipt")
    if receipt["truncated"]:
        raise ValueError("file-level scan truncated; narrow terms before record navigation")
    rows = []
    metadata_only = 0
    for hit in receipt["hits"]:
        raw = (root / hit["path"]).read_bytes()
        if r2["blob_sha"](raw) != hit["blob_sha"]:
            raise ValueError("source changed after scan")
        obj = json.loads(raw)
        matched = False
        for record in obj["sources"]:
            found = r2["matching_terms"](json.dumps(record, ensure_ascii=False), record, terms)
            if not found:
                continue
            matched = True
            rows.append({"source_id": record["source_id"], "evidence": record.get("evidence"), "terms": found, "path": hit["path"]})
        if not matched:
            metadata_only += 1
    result = {"status": "PASS", "scope": "LITERAL_RECORD_NAVIGATION_ONLY", "files_scanned": receipt["files"], "records_scanned": receipt["records"], "matching_files": receipt["matching_files"], "files_without_record_match": metadata_only, "matching_records": len(rows), "offset": offset, "hits": []}
    def encode():
        return json.dumps(result, ensure_ascii=False, separators=(",", ":"))
    for row in rows[offset:offset + limit]:
        result["hits"].append(row)
        result["next_offset"] = offset + len(result["hits"]) if offset + len(result["hits"]) < len(rows) else None
        if len(encode()) > MAX_CHARS:
            result["hits"].pop()
            break
    end = offset + len(result["hits"])
    result["next_offset"] = end if end < len(rows) else None
    if result["next_offset"] is not None and not result["hits"]:
        raise ValueError("one record exceeds output budget; narrow terms")
    if len(encode()) > MAX_CHARS:
        raise ValueError("output budget exceeded")
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("terms", nargs="+")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    if not 1 <= len(args.terms) <= 24 or len(set(args.terms)) != len(args.terms) or any(not 0 < len(t) <= 256 for t in args.terms):
        parser.error("use 1..24 unique nonempty terms, max 256 chars each")
    r2 = runpy.run_path(str(args.root / "scripts/project-context-r2.py"))
    receipt = r2["scan_registry"](args.root, args.terms, limit=100)
    result = project(args.root, r2, args.terms, receipt, args.offset, args.limit)
    print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
