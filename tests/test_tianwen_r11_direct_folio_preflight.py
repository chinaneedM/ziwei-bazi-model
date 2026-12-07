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
