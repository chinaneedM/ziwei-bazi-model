"""Guard the small entry and the original policy against the pinned Git tree."""
import hashlib
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENTRY = "docs/PROJECT-CONTINUITY-PROTOCOL-R1.md"
ARCHIVE = "docs/PROJECT-CONTINUITY-PROTOCOL-R1-FULL-20261214.md"
DIGEST = "5680150c3ddad223f9903c5fb4be632c7b44e65d9792df740634215af26f9c80"
END = "<!-- TW-ACTIVE-GOVERNANCE-END -->"


def check(raw, original):
    if len(raw) > 4096 or hashlib.sha256(original).hexdigest() != DIGEST:
        raise ValueError("review entry size and original policy identity")
    text = raw.decode("utf-8")
    if text.splitlines().count(END) != 1:
        raise ValueError("ambiguous governance boundary")
    prefix = text.split(END)[0]
    guard = "FIRST TOOL: HEAD SHA/tree only, then pinned R1. Never print raw connector envelopes/state/tree/logs."
    if guard not in prefix or "reject >3000 code points" not in prefix:
        raise ValueError("missing pre-fetch output guard")
    if not all(k in prefix for k in ("专项", "暂停新增实质考据及功能开发", "P0", "NEXT", "current_focus", "回退")):
        raise ValueError("missing active obligations")
    for key in (Path(ARCHIVE).name, "PROJECT-CONTINUITY-PROTOCOL-R2.md",
                "agent/fusion-chart-core-r1-20260822", "专题语义查重前置门",
                "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json", "docs/TIANWEN-SYSTEM-CHARTER-R1.md",
                "Research omission and interruption recovery gate", "Philological continuity rule",
                "## Tianwen transmission-genealogy continuity rule",
                "DETERMINISTIC_FUSION_CHART_PRODUCT_R1=CLOSED",
                "PREDICTION_AI_INTERPRETATION=CURRENTLY_OUT_OF_SCOPE",
                "TIANWEN_TRANSMISSION_GENEALOGY_R1=ACTIVE_INCREMENTAL"):
        if key not in text:
            raise ValueError("missing policy reference: " + key)


class ContinuityEntryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def git(*args):
            return subprocess.check_output(["git", "--no-replace-objects", *args], cwd=ROOT)
        head = git("rev-parse", "HEAD").decode().strip()
        cls.raw, cls.original = (git("cat-file", "blob", head + ":" + path)
                                 for path in (ENTRY, ARCHIVE))

    def test_exact_entry(self):
        check(self.raw, self.original)

    def test_entry_refusals(self):
        for bad in (self.raw + b"\xff", self.raw + "𠮷".encode()*1025,
                    self.raw.replace(b"FIRST TOOL:", b""),
                    self.raw.replace(b"P0", b""), self.raw + END.encode(),
                    self.raw.replace(b"CLOSED", b""), self.raw.replace(END.encode(), b"")):
            with self.assertRaises(ValueError):
                check(bad, self.original)
        with self.assertRaises(ValueError):
            check(self.raw, self.original + b"\n")


R2 = "docs/PROJECT-CONTINUITY-PROTOCOL-R2.md"
R2_ARCHIVE = "docs/PROJECT-CONTINUITY-PROTOCOL-R2-STARTUP-FULL-20261214.md"
R2_OLD_BLOB = "2c11d96c2156a630568d56cf35e5d80c5269895d"
R2_ARCHIVE_BLOB = "e8fc929cf6b770dd3fd0ba7efdefc4da4249e1b0"
R2_END = "<!-- TIANWEN-R2-STARTUP-END -->"
R2_RECEIPT = "<!-- TW-R2-COMPACT-RECEIPT-20261214 -->"


def git_blob_id(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()


def check_r2(raw, original):
    if git_blob_id(original) != R2_ARCHIVE_BLOB:
        raise ValueError("R2 archive changed")
    text = raw.decode("utf-8")
    if text.splitlines().count(R2_END) != 1 or text.splitlines().count(R2_RECEIPT) != 1:
        raise ValueError("R2 boundary mismatch")
    prefix, rest = text.split(R2_END + "\n", 1)
    if len(prefix + R2_END + "\n") > 3000:
        raise ValueError("R2 active entry exceeds budget")
    for token in (Path(R2_ARCHIVE).name, "五P0", "完整focus/NEXT", "12000",
                  "forward-only", "SHARDED", "3000", "6000", "24词/20结果",
                  "常规15", "低复杂20–25", "高复杂5–10", "三个可比真实新对话",
                  "回退", "CLOSED", "紫微/八字独立"):
        if token not in prefix:
            raise ValueError("missing R2 active obligation: " + token)
    prior_suffix = rest.split("\n" + R2_RECEIPT + "\n", 1)[0].encode("utf-8")
    if git_blob_id(original + prior_suffix) != R2_OLD_BLOB:
        raise ValueError("R2 prior text not losslessly retained")


class R2CompactEntryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def git(*args):
            return subprocess.check_output(["git", "--no-replace-objects", *args], cwd=ROOT)
        head = git("rev-parse", "HEAD").decode().strip()
        cls.raw, cls.original = (git("cat-file", "blob", head + ":" + path)
                                 for path in (R2, R2_ARCHIVE))

    def test_r2_exact_original_and_compact_entry(self):
        check_r2(self.raw, self.original)

    def test_r2_refusals(self):
        prefix, rest = self.raw.split((R2_END + "\n").encode(), 1)
        for bad in (prefix + b"x" * 3001 + (R2_END + "\n").encode() + rest,
                    self.raw.replace(Path(R2_ARCHIVE).name.encode(), b"missing"),
                    self.raw.replace("五P0".encode(), b""),
                    self.raw + R2_END.encode() + b"\n",
                    prefix + (R2_END + "\n").encode() + b"x" + rest):
            with self.subTest(), self.assertRaises(ValueError):
                check_r2(bad, self.original)
        with self.assertRaises(ValueError):
            check_r2(self.raw, self.original + b"\n")
