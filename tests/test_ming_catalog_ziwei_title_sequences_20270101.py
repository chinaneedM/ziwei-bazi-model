import unittest

from scripts.compare_ming_catalog_ziwei_title_sequences_20270101 import (
    LUZHUTANG_2970072, MIGE_RECEIVED, WENYUANGE,
    longest_common_subsequence, variant_aware_mige,
)

class MingCatalogSequenceTests(unittest.TestCase):
    def test_exact_excerpt_lcs_counts(self):
        self.assertEqual(longest_common_subsequence(WENYUANGE, MIGE_RECEIVED)[0], 7)
        self.assertEqual(longest_common_subsequence(LUZHUTANG_2970072, MIGE_RECEIVED)[0], 8)
        self.assertEqual(longest_common_subsequence(WENYUANGE, LUZHUTANG_2970072)[0], 6)

    def test_qizheng_variant_is_conditional_only(self):
        self.assertEqual(longest_common_subsequence(WENYUANGE, variant_aware_mige(MIGE_RECEIVED))[0], 8)
        self.assertIn("七政緒餘", MIGE_RECEIVED)
        self.assertIn("七政續論", WENYUANGE)

    def test_title_occurs_in_all_three_received_or_copy_scopes(self):
        self.assertIn("紫微照膽經", WENYUANGE)
        self.assertIn("紫微照膽經", LUZHUTANG_2970072)
        self.assertIn("紫微照膽經", MIGE_RECEIVED)

if __name__ == "__main__":
    unittest.main()
