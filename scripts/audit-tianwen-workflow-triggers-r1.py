#!/usr/bin/env python3
"""Read-only trigger inventory. Conservative classification; never edits workflows."""
import argparse
import collections
import json
import re
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
BRANCH = "agent/fusion-chart-core-r1-20260822"
STATE = "docs/PROJECT-CURRENT-STATE-R1.json"
LEDGER = "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json"
STORAGE = "docs/RESEARCH-OMISSION-RISK-LEDGER-STORAGE-R1.json"
PARTS = "docs/RESEARCH-OMISSION-RISK-LEDGER-PARTS-R1/"

def git(*args):
    return subprocess.check_output(["git", "--no-replace-objects", "-C", str(ROOT), *args])

def need(ok, msg):
    if not ok:
        raise ValueError(msg)

def match(pattern, value):
    # Support only literal and straightforward * / ** patterns.
    # Complex ordered exclusions, +, ?, character classes and **/ are unknown.
    if not isinstance(pattern, str) or not pattern or any(c in pattern for c in "!+?[]\\") or "**/" in pattern or "***" in pattern:
        return None
    expr = "".join(".*" if x == "**" else "[^/]*" if x == "*" else re.escape(x)
                   for x in re.split(r"(\*\*|\*)", pattern))
    return re.fullmatch(expr, value) is not None

def patterns(values, target):
    if not isinstance(values, list) or not values:
        return None
    result = [match(p, target) for p in values]
    if any(x is None for x in result):
        return None
    return any(result)

def push_spec(events):
    if isinstance(events, str):
        return {} if events == "push" else None
    if isinstance(events, list):
        return {} if "push" in events else None
    if isinstance(events, dict):
        if "push" not in events:
            return None
        v = events["push"]
        return {} if v in ("", None, "null", "Null", "NULL", "~") else v
    return False

def branch_filter(spec):
    if not isinstance(spec, dict):
        return None
    if "branches" in spec and "branches-ignore" in spec:
        return None
    if "branches" in spec:
        return patterns(spec["branches"], BRANCH)
    if "branches-ignore" in spec:
        value = patterns(spec["branches-ignore"], BRANCH)
        return None if value is None else not value
    if "tags" in spec or "tags-ignore" in spec:
        return False
    return True

def path_filter(spec, changed):
    if "paths" in spec and "paths-ignore" in spec:
        return None, []
    if "paths" in spec:
        values = [patterns(spec["paths"], p) for p in changed]
        if any(x is None for x in values):
            return None, []
        hits = [p for p, v in zip(changed, values) if v]
        return bool(hits), hits
    if "paths-ignore" in spec:
        values = [patterns(spec["paths-ignore"], p) for p in changed]
        if any(x is None for x in values):
            return None, []
        hits = [p for p, v in zip(changed, values) if not v]
        return bool(hits), hits
    return True, []

def scripts(data):
    # Literal script references only, not a dependency closure or test equivalence.
    refs, inline, status_api = set(), 0, False
    jobs = data.get("jobs", {})
    if isinstance(jobs, dict):
        for job in jobs.values():
            if not isinstance(job, dict):
                continue
            for step in job.get("steps", []):
                if not isinstance(step, dict):
                    continue
                run = step.get("run", "")
                if isinstance(run, str):
                    refs.update(re.findall(r"(?<![\w/])scripts/[A-Za-z0-9_./-]+\.py\b", run))
                    inline += bool(re.search(r"python[^\n]*<<", run))
                with_ = step.get("with", {})
                if isinstance(with_, dict):
                    status_api |= "createCommitStatus" in str(with_.get("script", ""))
    return sorted(refs), inline, status_api

def self_test():
    need(match("docs/research/TIANWEN-*", "docs/research/TIANWEN-X.md") is True, "simple star")
    need(match("docs/research/*", "docs/research/nested/a") is False, "star slash")
    need(match(PARTS + "**", PARTS + "part-0000.json") is True, "double star")
    need(match("!docs/**", STATE) is None, "exclusion must be unknown")
    need(path_filter({"paths": [STATE, PARTS+"**"]}, [STATE, STORAGE]) == (True,[STATE]), "positive paths")
    need(path_filter({"paths-ignore": [STATE]}, [STATE, STORAGE]) == (True,[STORAGE]), "ignore paths")
    need(path_filter({"paths": [STATE, "!docs/**"]}, [STATE])[0] is None, "ordered filters")
    need(branch_filter({"branches": [BRANCH]}) is True, "exact branch")
    need(branch_filter({"tags": ["v*"]}) is False, "tag-only")
    need(push_spec(yaml.load("on: {push: null}", Loader=yaml.BaseLoader)["on"]) == {}, "YAML on key")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--head", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    self_test()
    head = args.head
    need(re.fullmatch(r"[0-9a-f]{40}", head), "full SHA required")
    actual = git("rev-parse", head+"^{commit}").decode().strip()
    need(head == actual, "not a commit SHA")
    parents = git("rev-list","--parents","-n","1",head).decode().split()
    need(len(parents) == 2, "one parent required")
    parent = parents[1]
    changed = sorted(filter(None, git("diff","--name-only","-z",parent,head).decode().split(chr(0))))
    need(len(changed) == 8 and STATE in changed and STORAGE in changed, "unexpected pinned admission delta")
    raw = git("ls-tree","-rz",head,"--",".github/workflows")
    entries = []
    for row in filter(None, raw.split(b"\0")):
        info, path = row.decode().split("\t",1)
        mode, kind, sha = info.split()
        if kind == "blob" and path.endswith((".yml",".yaml")):
            entries.append((path,sha))
    rows = []
    for path,sha in entries:
        row = {"path":path,"blob":sha}
        try:
            data = yaml.load(git("cat-file","blob",sha), Loader=yaml.BaseLoader)
            need(isinstance(data,dict), "workflow mapping required")
            row["name"] = data.get("name",path)
            spec = push_spec(data.get("on"))
            row["literal_scripts"],row["inline_python_count"],row["commit_status_api"] = scripts(data)
            permissions = data.get("permissions",{})
            row["permissions"] = permissions
            if spec is None:
                row["class"] = "NO_PUSH"
            elif not isinstance(spec,dict):
                row["class"] = "UNKNOWN_PUSH_SPEC"
            elif branch_filter(spec) is False:
                row["class"] = "OTHER_BRANCH"
            elif branch_filter(spec) is None:
                row["class"] = "UNKNOWN_BRANCH_FILTER"
            else:
                row["paths"] = spec.get("paths")
                row["paths_ignore"] = spec.get("paths-ignore")
                active,hits = path_filter(spec,changed)
                row["matched_paths"] = hits
                if active is None:
                    row["class"] = "UNKNOWN_PATH_FILTER"
                elif not active:
                    row["class"] = "NO_PATH_MATCH"
                elif "paths" not in spec and "paths-ignore" not in spec:
                    row["class"] = "NO_PATH_FILTER"
                elif "paths-ignore" in spec:
                    row["class"] = "PATH_IGNORE_MATCH"
                else:
                    row["class"] = "PATH_MATCH"
        except Exception as e:
            row["class"] = "UNPARSED"
            row["error"] = type(e).__name__
        rows.append(row)
    main_ci = next(x for x in rows if x["path"] == ".github/workflows/ci.yml")
    main_scripts = set(main_ci["literal_scripts"])
    for row in rows:
        row["literal_scripts_not_in_main_ci"] = sorted(set(row.get("literal_scripts",[]))-main_scripts)
    candidates = [x for x in rows if x["class"] in {"NO_PATH_FILTER","PATH_MATCH","PATH_IGNORE_MATCH"}]
    match_counts = collections.Counter(p for x in candidates for p in x.get("matched_paths",[]))
    result = {
        "schema":"TIANWEN-WORKFLOW-TRIGGER-INVENTORY-R1",
        "head":head,"parent":parent,"branch":BRANCH,"changed_paths":changed,
        "workflow_count":len(rows),"classes":dict(collections.Counter(x["class"] for x in rows)),
        "static_match_count":len(candidates),"per_changed_path_matches":dict(match_counts),
        "state_only_matches":sum(x.get("matched_paths")==[STATE] for x in candidates),
        "storage_match_count":sum(any(p==STORAGE or p.startswith(PARTS) for p in x.get("matched_paths",[])) for x in candidates),
        "inline_python_workflows":sum(bool(x.get("inline_python_count")) for x in candidates),
        "commit_status_api_workflows":sum(bool(x.get("commit_status_api")) for x in candidates),
        "unmatched_literal_scripts_workflows":sum(bool(x.get("literal_scripts_not_in_main_ci")) for x in candidates),
        "limitation":"Static conservative simple-glob matching only; unknown syntax, GitHub event scheduling, dynamic dependencies, implicit full unittest and status protection are not established. No trigger removals authorized.",
        "rows":rows}
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("TIANWEN_WORKFLOW_TRIGGER_INVENTORY="+json.dumps({k:v for k,v in result.items() if k!="rows"},ensure_ascii=False,separators=(",",":")),flush=True)

if __name__ == "__main__":
    main()
