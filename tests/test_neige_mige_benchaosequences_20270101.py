from scripts.compare_neige_mige_ben_chao_sequences_20270101 import NCL_NEIGE, MIGE, lcs


def test_selected_benchao_sequences_have_reproducible_lcs():
    score, sequence = lcs(NCL_NEIGE, MIGE)
    assert len(NCL_NEIGE) == 45
    assert len(MIGE) == 53
    assert score == 28
    assert sequence[-1] == "天象类集"


def test_no_sequence_is_mutated_by_lcs():
    left, right = list(NCL_NEIGE), list(MIGE)
    lcs(left, right)
    assert left == NCL_NEIGE
    assert right == MIGE
