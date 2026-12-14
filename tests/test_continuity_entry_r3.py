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
    if not all(k in prefix for k in ("专项", "恢复正常实质考据", "P0", "NEXT", "current_focus", "回退")):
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
                    self.raw.replace("恢复正常实质考据".encode(), "暂停新增实质考据及功能开发".encode()),
                    self.raw.replace(b"CLOSED", b""), self.raw.replace(END.encode(), b"")):
            with self.assertRaises(ValueError):
                check(bad, self.original)
        with self.assertRaises(ValueError):
            check(self.raw, self.original + b"\n")
