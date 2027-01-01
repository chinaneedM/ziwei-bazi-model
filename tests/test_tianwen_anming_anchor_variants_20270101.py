BRANCHES = "子丑寅卯辰巳午未申酉戌亥"

def output(anchor, month, hour):
    return (anchor - (month - 1) + (3 - hour)) % 12

def test_144_month_hour_pairs_have_fixed_two_branch_offset():
    zi, xu = BRANCHES.index("子"), BRANCHES.index("戌")
    pairs = [(m, h) for m in range(1, 13) for h in range(12)]
    assert len(pairs) == 144
    assert all((output(xu, m, h) - output(zi, m, h)) % 12 == 10 for m, h in pairs)
    assert all(output(xu, m, h) != output(zi, m, h) for m, h in pairs)

def test_textual_examples():
    assert BRANCHES[output(BRANCHES.index("子"), 4, BRANCHES.index("寅"))] == "戌"
    assert BRANCHES[output(BRANCHES.index("戌"), 3, BRANCHES.index("酉"))] == "寅"
    assert BRANCHES[output(BRANCHES.index("戌"), 4, BRANCHES.index("寅"))] == "申"
