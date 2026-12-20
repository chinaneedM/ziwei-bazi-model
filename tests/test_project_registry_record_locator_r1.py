import hashlib
import json
import runpy
import tempfile
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/project-registry-record-locator-r1.py"))


def blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()


class Locator(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.r2 = {"blob_sha": blob, "matching_terms": lambda raw, obj, terms: [q for q in terms if q in raw]}
        self.receipt = {"status": "PASS", "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY", "files": 2, "records": 3, "matching_files": 2, "truncated": False, "hits": []}
        self.write("a.json", {"sources": [{"source_id": "A", "evidence": "mixed.md", "url": "chapter1"}, {"source_id": "B", "url": "chapter1"}]})
        self.write("b.json", {"metadata": "chapter1", "sources": [{"source_id": "C"}]})

    def write(self, path, data):
        raw = json.dumps(data).encode()
        (self.root / path).write_bytes(raw)
        self.receipt["hits"].append({"path": path, "blob_sha": blob(raw), "terms": ["chapter1"]})

    def locate(self, **kw):
        return M["project"](self.root, self.r2, ["chapter1"], self.receipt, **kw)

    def test_exact_records_and_missing_evidence(self):
        result = self.locate()
        self.assertEqual([r["source_id"] for r in result["hits"]], ["A", "B"])
        self.assertEqual(result["hits"][0]["evidence"], "mixed.md")
        self.assertIsNone(result["hits"][1]["evidence"])
        self.assertEqual(result["files_without_record_match"], 1)

    def test_pagination(self):
        self.assertEqual(self.locate(limit=1)["next_offset"], 1)
        self.assertEqual(self.locate(offset=1)["hits"][0]["source_id"], "B")
        self.assertIsNone(self.locate(offset=2)["next_offset"])

    def test_truncated_files_rejected(self):
        self.receipt["truncated"] = True
        with self.assertRaises(ValueError): self.locate()

    def test_changed_blob_rejected(self):
        (self.root / "a.json").write_text("{}")
        with self.assertRaises(ValueError): self.locate()

    def test_oversize_record_rejected(self):
        self.write("large.json", {"sources": [{"source_id": "X", "evidence": "x" * 4000, "url": "chapter1"}]})
        with self.assertRaises(ValueError): self.locate(offset=2)

    def test_invalid_page(self):
        with self.assertRaises(ValueError): self.locate(offset=-1)
        with self.assertRaises(ValueError): self.locate(limit=21)


if __name__ == "__main__":
    unittest.main()
