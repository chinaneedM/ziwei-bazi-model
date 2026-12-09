#!/usr/bin/env python3
"""R11 source-only bounded admission preparation. No remote writes.

Cases are pinned data, not executable commands. Historical comparison is
read-only. Only the current checkout's five prescribed files may be changed
temporarily by preflight, and are restored even on gate failure.
"""
import argparse
import json
import re
import runpy
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = "docs/operations/TIANWEN-R11-BOUNDED-SOURCE-ADMISSION-CASES-R1.json"
QUERY = "docs/PROJECT-REGISTRY-QUERY-R2.json"
CASE_FIELDS = {"pins", "shard", "shard_sha", "doc", "doc_sha", "query_sha",
               "receipt", "old_version", "old_manifest_version", "old_sources",
               "old_shards", "open_issues", "version", "manifest_version",
               "checkpoint", "date", "focus", "next", "manifest_key", "grades"}
GRADES = {"BIBLIOGRAPHIC_METADATA_ONLY", "RECEIVED_TEXT_VERIFIED"}

def need(ok, message):
    if not ok:
        raise ValueError(message)

def load_config():
    config=json.loads((ROOT/CONFIG).read_bytes())
    need(set(config)=={"schema","cases"} and config["schema"]=="TIANWEN-R11-BOUNDED-SOURCE-ADMISSION-CASES-R1","config schema")
    cases=config["cases"]
    need(isinstance(cases,dict) and bool(cases) and all(re.fullmatch(r"[a-z][a-z0-9_]*", name) for name in cases), "invalid case names")
    return cases

def load_case(case):
    sp=load_config()[case]
    need(set(sp)-{"expected_blobs","new_issue","next","direct_evidence"} == CASE_FIELDS-{"next"},"case fields")
    if "next" in sp:
        need(isinstance(sp["next"],str) and sp["next"],"invalid next deliverable")
    need("new_issue" not in sp or case in ("fivebureau","zhimifu"), "only fixed scoped risk registrations are authorized")
    return sp

def repin_query_request(raw, checkpoint, manifest_sha):
    """Carry the registry request forward with the exact prepared checkpoint."""
    q=json.loads(raw)
    need(set(q)=={"schema","query_id","checkpoint_id","manifest_blob_sha","terms","limit"}
         and q["schema"]=="TIANWEN-REGISTRY-QUERY-REQUEST-R2"
         and isinstance(q["terms"],list) and type(q["limit"]) is int,
         "registry query request schema")
    need(re.fullmatch(r"TW-CHECKPOINT-15FF-R11-[A-Z0-9-]+",checkpoint),
         "registry query checkpoint")
    need(re.fullmatch(r"[0-9a-f]{40}",manifest_sha), "registry query manifest pin")
    q["query_id"]=checkpoint.replace("TW-CHECKPOINT-","").lower()+"-post-admission"
    q["checkpoint_id"]=checkpoint
    q["manifest_blob_sha"]=manifest_sha
    need(len(q["query_id"])<=120, "registry query id budget")
    return (json.dumps(q,ensure_ascii=False,indent=2)+"\n").encode("utf-8")


DIRECT_GRADE = "DIRECT_SOURCE_IMAGE_GLYPH_COLLATED_EDITION_UNBOUND"

def validate_direct_folio(root, sp, item, blob):
    """Opt-in, pinned, single-folio candidate. Never relax the received-text lane."""
    pin=sp["direct_evidence"]
    need(set(pin)=={"path","blob_sha"} and re.fullmatch(r"docs/research/TIANWEN-[A-Z0-9-]+-EVIDENCE-R1\.json",pin["path"])
         and re.fullmatch(r"[0-9a-f]{40}",pin["blob_sha"]), "direct evidence pin")
    path=root/pin["path"]
    need(path.resolve().is_relative_to(root.resolve()) and not path.is_symlink() and path.is_file(), "direct evidence path")
    raw=path.read_bytes()
    need(blob(raw)==pin["blob_sha"], "direct evidence drift")
    e=json.loads(raw)
    need(e.get("status")=="CANDIDATE_NOT_ADMITTED" and e.get("research_doc")==sp["doc"], "direct evidence scope")
    need(e.get("registry_preflight",{}).get("receipt")==sp["receipt"], "direct evidence query receipt")
    need(sp["grades"]==[DIRECT_GRADE] and item.get("verification_status")==DIRECT_GRADE
         and item.get("physical_glyph_authority") is True and item.get("evidence")==pin["path"], "direct grade")
    a=item.get("direct_image_attestation",{})
    w=e.get("witness",{})
    need(set(a)=={"source_url","source_sha256","page_sha256"}
         and a["source_url"]==w.get("source_url")==item.get("url")
         and a["source_sha256"]==w.get("source_sha256")
         and isinstance(a["source_sha256"],str) and re.fullmatch(r"[0-9a-f]{64}",a["source_sha256"]), "direct source identity")
    need(w.get("edition_impression_date_bound") is False and w.get("physical_copy_catalog_identity_bound") is False, "direct edition boundary")
    pages=w.get("manually_collated_pages")
    need(isinstance(pages,list) and len(pages)==1 and type(pages[0].get("page")) is int
         and type(w.get("pdf_pages")) is int and 1<=pages[0]["page"]<=w["pdf_pages"]
         and isinstance(pages[0].get("sha256"),str) and re.fullmatch(r"[0-9a-f]{64}",pages[0]["sha256"])
         and bool(pages[0].get("scope")) and bool(pages[0].get("transcription")), "direct manually collated page")
    need(a["page_sha256"]=={str(pages[0]["page"]):pages[0]["sha256"]}, "direct page identity")
    ac=e.get("acquisition",{})
    need(ac.get("source_hash_verified_in_receipt") is True and ac.get("rendered_page_hashes_recomputed_on_download") is True
         and ac.get("ocr") is False and ac.get("pdf_retained") is False, "direct acquisition boundary")
    need(isinstance(e.get("limitations"),list) and bool(e["limitations"]), "direct limitations")


def validate_replacement_payload(repl, expected, ledger, *, sharded_ledger=False):
    """The legacy per-blob cap applies to physical outputs, not a sharded projection.

    Only the verified SHARDED preflight lane may exempt its logical ledger.
    That lane must still split it, verify exact reconstruction, and enforce
    the existing 256 KiB limit on every physical storage blob.
    """
    need(set(repl)==expected and len(repl)==6 and ledger in expected,
         "bounded output scope")
    need(all(len(raw)<=5000000
             for path, raw in repl.items()
             if not (sharded_ledger and path==ledger)),
         "bounded output")


def prepare(root, sp, *, sharded_ledger=False):
    helper=runpy.run_path(str(root/"scripts/prepare-tianwen-r11-case-risk.py"))
    encode=helper["encode"]
    ctx=runpy.run_path(str(root/"scripts/project-context-r2.py"))
    risk=runpy.run_path(str(root/"scripts/verify-research-omission-risk-ledger-r1.py"))
    paths,blob=ctx["PATHS"],ctx["blob_sha"]
    pins=sp["pins"]
    need(set(pins)==set(paths.values()) and len(pins)==6,"authority pin set")
    shard,doc=sp["shard"],sp["doc"]
    for p,ext in ((shard,"json"),(doc,"md")):
        need(re.fullmatch(r"docs/research/TIANWEN-[A-Z0-9-]+-R1\."+ext,p) and (root/p).resolve().is_relative_to(root.resolve()),"candidate path")
    need(re.fullmatch(r"additional_research_evidence_15ff_r11_[a-z0-9_]+",sp["manifest_key"]),"manifest key")
    need(re.fullmatch(r"TW-CHECKPOINT-15FF-R11-[A-Z0-9-]+",sp["checkpoint"]),"checkpoint")
    need(re.fullmatch(r"\d{4}-\d{2}-\d{2}",sp["date"]),"date")
    need(sp["version"]!=sp["old_version"] and sp["manifest_version"]!=sp["old_manifest_version"],"version advance")
    raw={p:(root/p).read_bytes() for p in pins}
    need(all(blob(raw[p])==sha for p,sha in pins.items()),"stale authority")
    need(blob((root/QUERY).read_bytes())==sp["query_sha"],"stale query")
    need(blob((root/doc).read_bytes())==sp["doc_sha"],"stale evidence document")
    data={k:json.loads(raw[p]) for k,p in paths.items()}
    s,l,m=(data[k] for k in ("state","ledger","manifest"))
    need(s["schema_version"]==sp["old_version"] and m["schema_version"]==sp["old_manifest_version"] and m["combined_source_count"]==sp["old_sources"] and len(m["shards"])==sp["old_shards"] and len(l["issues"])==sp["open_issues"],"baseline")
    q=ctx["run_request"](root)
    receipt=sp["receipt"]
    need(receipt["status"]=="PASS" and receipt["scope"]=="ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY" and not receipt["truncated"] and receipt["records"]==sp["old_sources"] and receipt["files"]==sp["old_shards"]+1,"receipt scope")
    for k in ("query_id","checkpoint_id","request_blob_sha","registry_manifest_blob_sha","status","scope","files","records","matching_files","per_term_matching_files","truncated"):
        need(q[k]==receipt[k],"query replay "+k)
    def identity(hits):
        return sorted((x["path"],x["blob_sha"],tuple(sorted(x["terms"]))) for x in hits)
    need(identity(q["hits"])==identity(receipt["hits"]),"hit identity")
    sr=(root/shard).read_bytes()
    need(blob(sr)==sp["shard_sha"],"candidate drift")
    sh=json.loads(sr)
    sources=sh["sources"]
    count=len(sources)
    grades=sp["grades"]
    required={"source_id","title","provider","url","historical_period","source_role","quality_notes","physical_glyph_authority","access_date","evidence","verification_status"}
    if "direct_evidence" in sp:
        need(count==1 and required<=set(sources[0]), "direct folio candidate scope")
        validate_direct_folio(root, sp, sources[0], blob)
    else:
        need(1<=count<=20 and len({x["source_id"] for x in sources})==count and all(required<=set(x) and x["physical_glyph_authority"] is False and x["evidence"]==doc for x in sources) and set(grades)<=GRADES and sorted(x["verification_status"] for x in sources)==sorted(grades),"candidate scope")
    need(not any(x["path"]==shard for x in m["shards"]),"already admitted")
    need(sp["manifest_key"] not in m and not any(x["id"]==sp["checkpoint"] for x in l["checkpoint_log"]),"already consumed")
    m["schema_version"],m["date"]=sp["manifest_version"],sp["date"]
    m["shards"].append({"path":shard,"schema":sh["schema"],"blob_sha":blob(sr),"source_count":count})
    m["extension_source_count"]+=count
    m["combined_source_count"]+=count
    focus=sp["focus"]
    nxt=sp.get("next",s["research_execution_strategy"]["next_deliverable"])
    need(isinstance(nxt,str) and nxt,"invalid next deliverable")
    m[sp["manifest_key"]]=focus+" "+doc
    s["schema_version"],s["updated_at"]=sp["version"],sp["date"]
    ha,rs=s["historical_audit"],s["research_execution_strategy"]
    ha["external_source_registry_extension_count"]=m["extension_source_count"]
    ha["external_source_registry_total_unique_count"]=m["combined_source_count"]
    ha["current_focus"].append(focus)
    new_issue=sp.get("new_issue")
    if new_issue is not None:
        need((sp["checkpoint"],new_issue["id"],new_issue["matrix_rule_ids"]) in (("TW-CHECKPOINT-15FF-R11-FIVE-BUREAU-RECEIVED-ADMISSION-20261204","TW-OPEN-0061",["HPA-ZIWEI-006"]),("TW-CHECKPOINT-15FF-R11-ZHIMIFU-ADMISSION-20261204","TW-OPEN-0062",[])) and new_issue["priority"]=="P1" and new_issue["status"]=="OPEN", "unexpected new risk scope")
        need(new_issue["source_refs"]==[doc,shard] and new_issue["resolution_evidence"]==[] and len(new_issue["history"])==1 and new_issue["history"][0]["event"]=="REGISTERED_UNRESOLVED", "new risk evidence contract")
        need(new_issue["id"] not in {x["id"] for x in l["issues"]}, "already registered")
        l["issues"].append(new_issue)
    ha["research_omission_guard"].update(reviewed_state_version=sp["version"],open_issues=sp["open_issues"]+int(new_issue is not None))
    rs["next_deliverable"]=nxt
    rs["breadth_first_progress"]+="\n"+focus
    l["updated_at"]=sp["date"]
    l["binding"].update(reviewed_state_version=sp["version"],source_focus_count=len(ha["current_focus"]))
    l["checkpoint_log"].append({**l["checkpoint_log"][-1],"id":sp["checkpoint"],"date":sp["date"],"state_version":sp["version"],"reviewed_issue_ids":[x["id"] for x in l["issues"]],"result":focus,"evidence_refs":[doc,shard,QUERY],"unresolved_breadth_leads":[{"scope":i,"status":"OPEN","next_evidence":nxt} for i in ("TW-OPEN-0059","TW-OPEN-0060")+((new_issue["id"],) if new_issue is not None else ())]})
    old=json.loads(raw[paths["ledger"]])
    need(l["issues"]==old["issues"]+([new_issue] if new_issue is not None else []),"issue drift")
    risk["check_forward_only"](old,l)
    repl={paths[k]:encode(data[k],compact=k=="ledger") for k in ("state","ledger","manifest")}
    bindings={p:blob(repl.get(p,raw[p])) for p in paths.values()}
    repl[ctx["VIEW"]]=ctx["encode"](ctx["project"](data,bindings))
    repl[QUERY]=repin_query_request((root/QUERY).read_bytes(),sp["checkpoint"],bindings[paths["manifest"]])
    repl[doc]=(root/doc).read_bytes()+("\n## 正式有限准入\n\n"+focus+"\n").encode()
    validate_replacement_payload(
        repl, {paths["state"],paths["ledger"],paths["manifest"],ctx["VIEW"],QUERY,doc},
        paths["ledger"], sharded_ledger=sharded_ledger)

    return repl

def candidate_blobs(root, repl):
    ctx=runpy.run_path(str(root/"scripts/project-context-r2.py"))
    return {p:ctx["blob_sha"](v) for p,v in repl.items()}

def preflight(root, sp):
    need(root.resolve()==ROOT.resolve(),"preflight only in current checkout")
    repl=prepare(root,sp)
    prior={p:(root/p).read_bytes() for p in repl}
    try:
        for p,raw in repl.items():
            (root/p).write_bytes(raw)
        for cmd in (["python","scripts/verify-project-continuity-state-r1.py"],["python","scripts/verify-historical-source-registry-extensions-r1.py"],["python","scripts/verify-research-omission-risk-ledger-r1.py","--check-parent"],["python","scripts/project-context-r2.py","verify"],["python","scripts/project-context-r2.py","request"],["python","-m","unittest","discover","-s","tests","-p","test_research_omission_risk_ledger_r1.py"],["python","-m","unittest","discover","-s","tests","-p","test_project_context_r2.py"]):
            subprocess.run(cmd,cwd=root,check=True)
        print("TIANWEN_R11_BOUNDED_PREFLIGHT="+json.dumps({"status":"PASS_PREPARED_NOT_PUBLISHED","version":sp["version"],"candidate_blobs":candidate_blobs(root,repl)},ensure_ascii=False,separators=(",",":")))
    finally:
        for p,raw in prior.items():
            (root/p).write_bytes(raw)


def preflight_sharded(root, sp, case="catalogwenshan"):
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
    repl=prepare(root,sp,sharded_ledger=True)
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
    git("-c","user.name=R11 admission rehearsal","-c","user.email=admission-rehearsal@example.invalid","commit","--no-gpg-sign","-m","Local isolated R11 sharded admission rehearsal")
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
    print("TIANWEN_R11_SHARDED_PREFLIGHT="+json.dumps(result,ensure_ascii=False,separators=(",",":")),flush=True)
    target.unlink()
    need(not git("status","--porcelain"), "candidate checkout not clean after projection removal")

def dispatch_current_preflight(root, sp, case):
    """Select the pinned checkout layout, not a growing case-name allowlist."""
    ctx = runpy.run_path(str(root / "scripts/project-context-r2.py"))
    head = ctx["git"](root, "rev-parse", "HEAD").decode("ascii").strip()
    tree = ctx["commit_tree"](root, head)
    mode = ctx["ledger_storage_mode"](root, tree)
    if mode == "SHARDED":
        preflight_sharded(root, sp, case)
    elif mode == "MONOLITHIC":
        preflight(root, sp)
    else:
        raise ValueError("unknown ledger storage mode")


def verify_historical_equivalence(actual, expected):
    """Old cases predate query repinning. Preserve exact five-blob history.
    The derived query is checked separately by its caller; no other extra
    or missing output may be accepted.
    """
    if QUERY not in expected:
        need(len(expected)==5 and set(actual)==set(expected)|{QUERY},
             "historical output scope mismatch")
        need({p:actual[p] for p in expected}==expected,
             "historical equivalence mismatch")
    else:
        need(actual==expected, "historical equivalence mismatch")


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--case",required=True,choices=tuple(load_config()))
    parser.add_argument("--historical-root",type=Path)
    a=parser.parse_args()
    sp=load_case(a.case)
    if a.historical_root is not None:
        need("expected_blobs" in sp,"historical expected blobs required")
        root=a.historical_root.resolve()
        repl=prepare(root,sp)
        actual=candidate_blobs(root,repl)
        verify_historical_equivalence(actual,sp["expected_blobs"])
        # Independently check the new query against the old pinned request.
        if QUERY not in sp["expected_blobs"]:
            before=json.loads((root/QUERY).read_bytes())
            after=json.loads(repl[QUERY])
            expected_query=dict(before)
            expected_query.update(query_id=sp["checkpoint"].replace("TW-CHECKPOINT-","").lower()+"-post-admission",
                                  checkpoint_id=sp["checkpoint"],
                                  manifest_blob_sha=actual["docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json"])
            need(after==expected_query,"historical derived query mismatch")
        print("TIANWEN_R11_BOUNDED_HISTORICAL_EQUIVALENCE="+json.dumps({"case":a.case,"status":"PASS","blobs":actual},separators=(",",":")))
    else:
        need("expected_blobs" not in sp,"consumed historical case")
        dispatch_current_preflight(ROOT, sp, a.case)

if __name__=="__main__":
    main()
