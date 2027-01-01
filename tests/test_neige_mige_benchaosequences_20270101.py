import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "compare-neige-mige-ben-chao-sequences-20270101.py"
SPEC = importlib.util.spec_from_file_location("neige_mige_lcs", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

NCL_NEIGE = MODULE.NCL_NEIGE
MIGE = MODULE.MIGE
lcs = MODULE.lcs


def test_selected_benchao_sequences_have_reproducible_exact_lcs():
    score, sequence = lcs(NCL_NEIGE, MIGE)
    assert len(NCL_NEIGE) == 45
    assert len(MIGE) == 53
    assert score == 27
    assert sequence[-1] == "天象类集"


def test_conditional_title_normalization_is_explicit_and_separate():
    normalized = ["历代故事" if x == "新编历代故事" else x for x in NCL_NEIGE]
    score, _ = lcs(normalized, MIGE)
    assert score == 28


def test_no_sequence_is_mutated_by_lcs():
    left, right = list(NCL_NEIGE), list(MIGE)
    lcs(left, right)
    assert left == NCL_NEIGE
    assert right == MIGE
