"""Pure arithmetic control for month-anchor variants; no historical inference."""
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"

def mod12(n):
    return n % 12

def output(anchor, month, hour):
    # month 1..12; hour branch index 0..11; stop at 卯 (index 3)
    return mod12(anchor - (month - 1) + (3 - hour))

def run():
    zi, xu = BRANCHES.index("子"), BRANCHES.index("戌")
    assert (zi, xu) == (0, 10)
    count = 0
    for month in range(1, 13):
        for hour in range(12):
            z = output(zi, month, hour)
            x = output(xu, month, hour)
            assert z == mod12(4 - month - hour)
            assert x == mod12(14 - month - hour)
            assert mod12(x - z) == 10
            count += 1
    assert count == 144
    assert BRANCHES[output(zi, 4, BRANCHES.index("寅"))] == "戌"
    assert BRANCHES[output(xu, 3, BRANCHES.index("酉"))] == "寅"
    assert BRANCHES[output(xu, 4, BRANCHES.index("寅"))] == "申"
    print("PASS: 144/144 fixed 10-branch displacement; no same-coordinate equality")
    print("1600 example: 子-start / month 4 / 寅 hour -> 戌")
    print("1697 example: 戌-start / month 3 / 酉 hour -> 寅")

if __name__ == "__main__":
    run()
