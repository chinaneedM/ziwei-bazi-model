#!/usr/bin/env python3
"""Read-only workflow inventory. Static observations, not permission to narrow triggers."""
import argparse
import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "docs/operations/TIANWEN-CI-FANOUT-BASELINE-R1.json"

def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])

def blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()

def strings(value):
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, list) and all(isinstance(x, str) for x in value):
        return value
    raise ValueError("unexpected scalar/list")

def inspect(path, raw):
    # BaseLoader preserves YAML 1.2 event key "on" as text, not boolean.
    data = yaml.load(raw, Loader=yaml.BaseLoader)
    if not isinstance(data, dict) or "on" not in data or not isinstance(data.get("jobs"), dict):
        raise ValueError("workflow structure")
    event = data["on"]
    if isinstance(event, (str, list)):
        events = dict.fromkeys(strings(event))
    elif isinstance(event, dict):
        events = event
    else:
        raise ValueError("event structure")
    push = events.get("push") or {}
    if not isinstance(push, dict):
        raise ValueError("push structure")
    paths, ignored = strings(push.get("paths")), strings(push.get("paths-ignore"))
    commands, actions, reusable = [], [], []
    conditional = False
    for job_id, job in data["jobs"].items():
        if not isinstance(job, dict):
            raise ValueError("job structure")
        conditional |= "if" in job or "strategy" in job
        if "uses" in job:
            reusable.append(job["uses"])
        for step in job.get("steps", []):
            if not isinstance(step, dict):
                raise ValueError("step structure")
            conditional |= "if" in step
            if "run" in step:
                commands.append(step["run"])
            if "uses" in step:
                actions.append(step["uses"])
    command_text = "\n".join(commands)
    static_paths = sorted(set(re.findall(r"(?:scripts|tests|docs|src)/[A-Za-z0-9_./-]+", command_text)))
    category = ("NO_PUSH" if "push" not in events else
                "PUSH_PATH_FILTER" if paths else
                "PUSH_PATH_IGNORE" if ignored else "PUSH_NO_PATH_FILTER")
    return {"path": path, "blob_sha": blob(raw), "events": sorted(events),
            "push_class": category, "push_paths": paths, "push_paths_ignore": ignored,
            "push_branches": strings(push.get("branches")), "push_branches_ignore": strings(push.get("branches-ignore")),
            "state_trigger_literal": "docs/PROJECT-CURRENT-STATE-R1.json" in paths,
            "step_count": len(commands) + len(actions), "run_steps": len(commands),
            "actions": sorted(set(actions)), "reusable_workflows": sorted(set(reusable)),
            "static_command_paths": static_paths, "conditional_or_matrix": conditional,
            "permissions_declared": "permissions" in data,
            "has_dynamic_expressions": "${{" in command_text or any("${{" in x for x in actions + reusable),
            "dependency_status": "STATIC_HINTS_ONLY_NOT_TRANSITIVE_OR_GATE_EQUIVALENCE"}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--output", required=True, type=Path)
    args = p.parse_args()
    baseline = json.loads(BASELINE.read_bytes())
    revision = baseline["head"]
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("invalid baseline")
    tree = git("rev-parse", revision + "^{tree}").decode().strip()
    workflow_tree = git("rev-parse", revision + ":.github/workflows").decode().strip()
    if (tree, workflow_tree) != (baseline["tree"], baseline["workflow_tree"]):
        raise ValueError("baseline tree mismatch")
    actual = {}
    for line in git("ls-tree", "-r", "-z", revision, "--", ".github/workflows").split(b"\0"):
        if not line:
            continue
        meta, path = line.decode().split("\t", 1)
        mode, kind, sha = meta.split()
        if mode != "100644" or kind != "blob":
            raise ValueError("unexpected workflow entry")
        actual[path] = sha
    expected = {r["path"]: r["blob_sha"] for r in baseline["records"]}
    if actual != expected or len(actual) != baseline["workflow_count"]:
        raise ValueError("workflow set mismatch")
    observed = {r["path"] for r in baseline["records"] if r["observed_run"] is not None}
    if len(observed) != baseline["observed_push_runs"]:
        raise ValueError("observed run set mismatch")
    rows, errors = [], []
    for path, sha in sorted(actual.items()):
        raw = git("cat-file", "blob", sha)
        if blob(raw) != sha:
            raise ValueError("blob mismatch: " + path)
        try:
            row = inspect(path, raw)
        except (ValueError, TypeError, yaml.YAMLError) as exc:
            errors.append({"path": path, "error": str(exc)[:500]})
            continue
        row["observed_push"] = path in observed
        rows.append(row)
    summary = {"baseline": revision, "workflow_tree": workflow_tree,
               "total": len(actual), "parsed": len(rows), "errors": len(errors),
               "push_classes": dict(Counter(r["push_class"] for r in rows)),
               "observed_push_classes": dict(Counter(r["push_class"] for r in rows if r["observed_push"])),
               "literal_state_filter_count": sum(r["state_trigger_literal"] for r in rows),
               "literal_state_filter_observed": sum(r["state_trigger_literal"] and r["observed_push"] for r in rows),
               "scope": "STATIC_INVENTORY_ONLY_NO_TRIGGER_CHANGE"}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"summary": summary, "errors": errors, "workflows": rows},
                                     ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("TIANWEN_CI_DEPENDENCY_INVENTORY=" + json.dumps(summary, sort_keys=True))
    if errors:
        raise SystemExit("incomplete inventory; inspect errors before any policy change")

if __name__ == "__main__":
    main()
