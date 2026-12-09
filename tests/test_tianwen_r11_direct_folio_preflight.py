import copy
import hashlib
import json
import runpy
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
MOD=runpy.run_path(str(ROOT/"scripts/prepare-tianwen-r11-bounded-source-admission.py"))

def blob(raw):
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()

class DirectFolioScope(unittest.TestCase):
    def setUp(self):
        self.sp=copy.deepcopy(MOD["load_case"]("luwengui_folio"))
        self.pin=self.sp["direct_evidence"]
        self.raw=(ROOT/self.pin["path"]).read_bytes()
        self.ev=json.loads(self.raw)
        self.item=json.loads((ROOT/self.sp["shard"]).read_bytes())["sources"][0]
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.path=self.root/self.pin["path"]
        self.path.parent.mkdir(parents=True)
        self.path.write_bytes(self.raw)

    def check(self):
        MOD["validate_direct_folio"](self.root,self.sp,self.item,blob)

    def repin(self):
        raw=json.dumps(self.ev).encode()
        self.path.write_bytes(raw)
        self.pin["blob_sha"]=blob(raw)

    def test_real_pinned_candidate(self):
        self.check()

    def test_reject_evidence_drift(self):
        self.path.write_bytes(self.raw+b" ")
        with self.assertRaisesRegex(ValueError,"direct evidence drift"):
            self.check()

    def test_reject_page_mismatch(self):
        self.item["direct_image_attestation"]["page_sha256"]={"95":"a"*64}
        with self.assertRaisesRegex(ValueError,"direct page identity"):
            self.check()

    def test_reject_forged_edition_binding_even_if_repinned(self):
        self.ev["witness"]["edition_impression_date_bound"]=True
        self.repin()
        with self.assertRaisesRegex(ValueError,"direct edition boundary"):
            self.check()

    def test_reject_source_mismatch(self):
        self.item["direct_image_attestation"]["source_sha256"]="a"*64
        with self.assertRaisesRegex(ValueError,"direct source identity"):
            self.check()

    def test_reject_mixed_grade(self):
        self.item["physical_glyph_authority"]=False
        with self.assertRaisesRegex(ValueError,"direct grade"):
            self.check()

    def test_reject_unverified_acquisition(self):
        self.ev["acquisition"]["rendered_page_hashes_recomputed_on_download"]=False
        self.repin()
        with self.assertRaisesRegex(ValueError,"direct acquisition boundary"):
            self.check()

    def test_reject_wrong_registry_receipt(self):
        self.ev["registry_preflight"]["receipt"]["records"]=1
        self.repin()
        with self.assertRaisesRegex(ValueError,"direct evidence query receipt"):
            self.check()


class HistoricalEquivalenceScope(unittest.TestCase):
    def setUp(self):
        self.old={f"file-{i}":str(i)*40 for i in range(5)}
        self.query=MOD["QUERY"]
        self.actual={**self.old,self.query:"a"*40}

    def test_legacy_five_blobs_with_query(self):
        MOD["verify_historical_equivalence"](self.actual,self.old)

    def test_reject_wrong_historical_blob(self):
        self.actual["file-0"]="b"*40
        with self.assertRaisesRegex(ValueError,"historical equivalence mismatch"):
            MOD["verify_historical_equivalence"](self.actual,self.old)

    def test_reject_unexpected_extra(self):
        self.actual["extra"]="b"*40
        with self.assertRaisesRegex(ValueError,"historical output scope mismatch"):
            MOD["verify_historical_equivalence"](self.actual,self.old)

    def test_reject_missing_derived_query(self):
        with self.assertRaisesRegex(ValueError,"historical output scope mismatch"):
            MOD["verify_historical_equivalence"](self.old,self.old)

    def test_strict_six_blob_case(self):
        expected=dict(self.actual)
        MOD["verify_historical_equivalence"](self.actual,expected)
        self.actual[self.query]="b"*40
        with self.assertRaisesRegex(ValueError,"historical equivalence mismatch"):
            MOD["verify_historical_equivalence"](self.actual,expected)


class ShardedPayloadBoundary(unittest.TestCase):
    def setUp(self):
        self.ledger="logical-ledger"
        self.repl={self.ledger:b"x", **{f"file-{i}":b"x" for i in range(5)}}
        self.expected=set(self.repl)

    def check(self, *, sharded=False):
        MOD["validate_replacement_payload"](
            self.repl, self.expected, self.ledger, sharded_ledger=sharded)

    def test_exact_legacy_limit(self):
        self.repl[self.ledger]=b"x"*5000000
        self.check()

    def test_legacy_rejects_above_limit(self):
        self.repl[self.ledger]=b"x"*5000001
        with self.assertRaisesRegex(ValueError,"bounded output"):
            self.check()

    def test_sharded_accepts_large_logical_projection(self):
        self.repl[self.ledger]=b"x"*5000001
        self.check(sharded=True)

    def test_sharded_keeps_other_blob_limits(self):
        self.repl["file-0"]=b"x"*5000001
        with self.assertRaisesRegex(ValueError,"bounded output"):
            self.check(sharded=True)

    def test_sharded_rejects_unexpected_path(self):
        self.repl["extra"]=b"x"
        with self.assertRaisesRegex(ValueError,"bounded output scope"):
            self.check(sharded=True)

    def test_sharded_rejects_missing_path(self):
        del self.repl["file-0"]
        with self.assertRaisesRegex(ValueError,"bounded output scope"):
            self.check(sharded=True)
