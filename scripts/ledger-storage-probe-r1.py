#!/usr/bin/env python3
"""Read-only storage experiment: no committed shards and no authority switch.

Split the exact compact R1 JSON into bounded logical records in a temporary
directory, reconstruct in original order, and compare to an external digest.
This is NOT a production reader or a migration command.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

MAX_PART = 256 * 1024
SCHEMA = "TIANWEN-LEDGER-STORAGE-PROBE-R1"
KINDS = ("header", "issues", "history", "checkpoints")


def need(condition, message):
    if not condition:
        raise ValueError(message)


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def unique_object(pairs):
    out = {}
    for key, value in pairs:
        need(key not in out, "duplicate JSON key")
        out[key] = value
    return out


def decode(raw):
    return json.loads(raw, object_pairs_hook=unique_object)


def split(raw, destination: Path):
    data = decode(raw)
    need(encode(data) == raw, "input is not exact compact JSON; do not normalize silently")
    need(isinstance(data, dict) and isinstance(data["issues"], list)
         and isinstance(data["checkpoint_log"], list), "unexpected ledger structure")
    need(len({x["id"] for x in data["issues"]}) == len(data["issues"]), "duplicate issue IDs")
    need(len({x["id"] for x in data["checkpoint_log"]}) == len(data["checkpoint_log"]), "duplicate checkpoint IDs")
    need(not destination.exists(), "probe destination must not exist")
    destination.mkdir(parents=True)
    header = {"keys": list(data), "values": {k:v for k,v in data.items() if k not in ("issues", "checkpoint_log")}}
    issues = [{"keys": list(x), "values": {k:v for k,v in x.items() if k != "history"},
               "history_count": len(x["history"])} for x in data["issues"]]
    history = [[x["id"], n, event] for x in data["issues"] for n,event in enumerate(x["history"])]
    records = {"header": [header], "issues": issues, "history": history, "checkpoints": data["checkpoint_log"]}
    parts = []
    for kind in KINDS:
        offset = 0
        pending = []
        size = 2
        def flush():
            nonlocal offset, pending, size
            if not pending:
                return
            payload = b"[" + b",".join(pending) + b"]"
            need(len(payload) <= MAX_PART, "oversized part")
            name = f"part-{len(parts):04d}.json"
            (destination / name).write_bytes(payload)
            parts.append({"file":name,"kind":kind,"start":offset,"count":len(pending),
                          "bytes":len(payload),"sha256":digest(payload)})
            offset += len(pending)
            pending = []
            size = 2
        for record in records[kind]:
            item = encode(record)
            need(len(item) + 2 <= MAX_PART, "single record exceeds part budget")
            extra = len(item) + bool(pending)
            if size + extra > MAX_PART:
                flush()
                extra = len(item)
            pending.append(item)
            size += extra
        flush()
    manifest = {"schema":SCHEMA,"source_sha256":digest(raw),"source_bytes":len(raw),
                "counts":{k:len(records[k]) for k in KINDS},"parts":parts}
    (destination / "manifest.json").write_bytes(encode(manifest))
    return manifest


def reconstruct(destination: Path, expected_digest):
    manifest = decode((destination / "manifest.json").read_bytes())
    need(set(manifest) == {"schema","source_sha256","source_bytes","counts","parts"}
         and manifest["schema"] == SCHEMA, "manifest schema")
    need(manifest["source_sha256"] == expected_digest, "source digest binding")
    need(set(manifest["counts"]) == set(KINDS), "record counts schema")
    parts = manifest["parts"]
    expected_files = {"manifest.json", *(f"part-{n:04d}.json" for n in range(len(parts)))}
    need({p.name for p in destination.iterdir()} == expected_files, "missing or unexpected part")
    records = {k:[] for k in KINDS}
    last_kind = -1
    for n, part in enumerate(parts):
        need(set(part) == {"file","kind","start","count","bytes","sha256"}, "part schema")
        need(part["file"] == f"part-{n:04d}.json", "duplicate or reordered part")
        kind = part["kind"]
        need(kind in KINDS and KINDS.index(kind) >= last_kind, "part kind order")
        last_kind = KINDS.index(kind)
        need(part["start"] == len(records[kind]), "part offset discontinuity")
        path = destination / part["file"]
        need(path.is_file() and not path.is_symlink(), "invalid part file")
        payload = path.read_bytes()
        need(0 < len(payload) == part["bytes"] <= MAX_PART and digest(payload) == part["sha256"], "part integrity")
        items = decode(payload)
        need(isinstance(items,list) and 0 < len(items) == part["count"], "part count")
        records[kind].extend(items)
    need({k:len(records[k]) for k in KINDS} == manifest["counts"], "incomplete records")
    need(len(records["header"]) == 1, "header count")
    header = records["header"][0]
    histories = {}
    for issue in records["issues"]:
        id_ = issue["values"]["id"]
        need(id_ not in histories, "duplicate issue ID")
        histories[id_] = []
    for id_, ordinal, event in records["history"]:
        need(id_ in histories and ordinal == len(histories[id_]), "missing, duplicate or reordered history")
        histories[id_].append(event)
    issues = []
    for issue in records["issues"]:
        values = dict(issue["values"])
        events = histories[values["id"]]
        need(len(events) == issue["history_count"], "issue history count")
        values["history"] = events
        need(len(set(issue["keys"])) == len(issue["keys"]) and set(values) == set(issue["keys"]), "issue keys")
        issues.append({k:values[k] for k in issue["keys"]})
    checkpoints = records["checkpoints"]
    need(len({x["id"] for x in checkpoints}) == len(checkpoints), "duplicate checkpoint ID")
    values = dict(header["values"], issues=issues, checkpoint_log=checkpoints)
    need(len(set(header["keys"])) == len(header["keys"]) and set(values) == set(header["keys"]), "header keys")
    raw = encode({k:values[k] for k in header["keys"]})
    need(len(raw) == manifest["source_bytes"] and digest(raw) == expected_digest, "reconstructed source mismatch")
    return raw


def read_shadow_ledger(root: Path, destination: Path) -> bytes:
    """Explicit compatibility test against the existing authoritative R1 file.

    A shadow cannot be the authority, supply its own trusted digest, or hide
    a missing/corrupt legacy file. No fallback and no writes.
    """
    canonical = root / "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json"
    return verify_shadow_bytes(canonical.read_bytes(), destination)


def verify_shadow_bytes(raw: bytes, destination: Path) -> bytes:
    """Require exact independently obtained bytes; no self-trusted digest."""
    need(destination.is_dir() and not destination.is_symlink(),
         "invalid shadow directory")
    recovered = reconstruct(destination, digest(raw))
    need(recovered == raw, "shadow differs from canonical bytes")
    return recovered

def read_shadow_json_inputs(root: Path, paths, *, ledger_shadow_parts: Path):
    """Test the real ordered JSON inputs with exactly one explicit shadow.

    Other inputs retain their normal paths and values. The R1 ledger is
    still independently read by read_shadow_ledger; never fall back.
    """
    ledger = Path("docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json")
    paths = tuple(Path(p) for p in paths)
    need(paths.count(ledger) == 1, "expected exactly one canonical ledger input")
    recovered = read_shadow_ledger(root, Path(ledger_shadow_parts))
    return tuple(json.loads(recovered) if p == ledger else
                 json.loads((root / p).read_text(encoding="utf-8"))
                 for p in paths)
