#!/usr/bin/env python3
"""CI-only, local fixed-path storage rehearsal; never publishes anything.

Run only in a disposable detached Actions checkout, with read-only workflow
permissions and no persisted checkout credentials. The parent is GITHUB_SHA.
All existing main CI gates run against the resulting local storage-only commit.
"""
from __future__ import annotations

import json
import os
import runpy
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ctx = runpy.run_path(str(ROOT / "scripts/project-context-r2.py"))
need = ctx["need"]


def git(*args):
    return ctx["git"](ROOT, *args)


def main():
    need(os.environ.get("GITHUB_ACTIONS") == "true", "disposable Actions checkout required")
    head = os.environ.get("GITHUB_SHA", "")
    tree = ctx["commit_tree"](ROOT, head)
    need(git("rev-parse", "HEAD").decode().strip() == head, "unexpected checkout HEAD")
    need(subprocess.run(["git", "symbolic-ref", "-q", "HEAD"], cwd=ROOT,
                        capture_output=True).returncode == 1, "detached checkout required")
    need(not git("status", "--porcelain"), "clean disposable checkout required")
    need(ctx["ledger_storage_mode"](ROOT, tree) == "MONOLITHIC", "rehearsal requires original layout")
    original = ctx["read_revision_ledger"](ROOT, head)
    ledger = ctx["PATHS"]["ledger"]
    payload = ctx["prepare_ledger_storage_payload"](original)
    # No remote mutation, no caller-selected paths, no generic command input.
    need(not any((ROOT / p).exists() or (ROOT / p).is_symlink() for p in payload),
         "unexpected existing storage path")
    (ROOT / ledger).unlink()
    for path, raw in payload.items():
        target = ROOT / path
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as f:
            f.write(raw)
    git("add", "--", ledger, ctx["LEDGER_STORAGE_BINDING"], ctx["LEDGER_STORAGE_PARTS"])
    git("-c", "user.name=Ledger storage rehearsal",
        "-c", "user.email=ledger-rehearsal@example.invalid",
        "commit", "--no-gpg-sign", "-m", "Local isolated storage-only rehearsal")
    candidate = git("rev-parse", "HEAD").decode().strip()
    gate = ctx["verify_first_ledger_migration"](ROOT, candidate)
    need(gate["parent"] == head, "unexpected rehearsal parent")
    need(ctx["recover_commit"](ROOT, candidate) == ctx["recover_commit"](ROOT, head),
         "rehearsal recovery view differs")
    need(not git("status", "--porcelain"), "rehearsal commit not clean")
    print("TIANWEN_LEDGER_FULL_REHEARSAL=" + json.dumps({
        **gate, "status": "PASS_LOCAL_STORAGE_TRANSITION_READY_FOR_FULL_CI",
        "remote_write": False, "original_head": head,
        "logical_ledger_equal": True, "tracked_legacy_path": False,
    }, separators=(",", ":")), flush=True)


if __name__ == "__main__":
    main()
