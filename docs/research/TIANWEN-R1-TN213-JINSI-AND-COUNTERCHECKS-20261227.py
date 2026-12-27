"""TN213 numbered display images. Check conditional arithmetic only, not readings."""

import json
from itertools import product


BRANCHES = "子丑寅卯辰巳午未申酉戌亥"


def labels(*positions):
    return "".join(BRANCHES[p % 12] for p in positions)


def check(condition, description):
    if not condition:
        raise ValueError(description)


def hours(chang_qu=None, jie_kong=None, fenggao=None, swap=False):
    """Return all hours producing the selected pair or single observations."""
    result = []
    for h in range(12):
        jk = labels(11 + h, 11 - h)
        if chang_qu and labels(10 - h, 4 + h) != chang_qu:
            continue
        if jie_kong and (jk[::-1] if swap else jk) != jie_kong:
            continue
        if fenggao and labels(2 + h) != fenggao:
            continue
        result.append(h)
    return labels(*result)


def gui(q, day):
    # A and B differ in what it means to step back after counting backwards.
    return labels(q - day, q - day + 2, q + day - 2)


def read_hours():
    # Display number, observed 昌曲, observed 劫空, expected model label.
    rows = [
        ("40", "酉巳", "戌子", "swap"),
        ("44", "酉巳", "子戌", "direct"),
        ("45", "寅子", "卯未", "swap"),
        ("59", "亥卯", "戌子", "direct"),
        ("60", "丑丑", "申寅", "direct"),
        ("61", "子寅", "戌子", "neither"),
        ("51+52", "酉巳", "戌子", "swap"),
    ]
    out = {}
    for page, cq, jk, expected in rows:
        by_cq, by_jk = hours(chang_qu=cq), hours(jie_kong=jk)
        check(len(by_cq) == len(by_jk) == 1, page)
        direct = hours(cq, jk)
        reverse = hours(cq, jk, swap=True)
        check(not (direct and reverse), page)
        fit = "direct" if direct else "swap" if reverse else "neither"
        check(fit == expected, page)
        out[page] = [by_cq, by_jk, fit]
    check(hours(jie_kong="戌子", fenggao="丑") == "亥", "61 封诰")
    check(hours(chang_qu="子寅", fenggao="丑") == "", "61 文昌与封诰")
    # Common re-labelling cannot separate glyphs in the same physical cell.
    cross = [h for h in range(12)
             if set(labels(10 - h, 4 + h)) & set(labels(11 + h, 11 - h))]
    check(cross == [], "昌曲 vs 劫空")
    return out, cross


def read_days():
    # Incomplete readings are excluded. The 61 恩光 pair is deliberately unresolved.
    # Display number, day, 昌曲, 恩光 candidate(s), 天贵, expected matches.
    rows = [
        ("40", 3, "酉巳", "戌", "辰", "B"),
        ("43", 17, "午申", "酉", "巳", "B"),
        ("44", 26, "酉巳", "酉", "巳", "BC"),
        ("45", 17, "寅子", "巳", "酉", "B"),
        ("61", 8, "子寅", "午申", "午", "A"),
        ("14+15", 15, "申午", "酉", "巳", "B"),
        ("22+23", 17, "午申", "酉", "巳", "B"),
        ("51+52", 3, "酉巳", "戌", "辰", "B"),
    ]
    out = {}
    for page, day, cq, light, obs, expected in rows:
        check(len(hours(chang_qu=cq)) == 1 and 1 <= day <= 30, page)
        c, q = map(BRANCHES.index, cq)
        abc = gui(q, day)
        matches = "".join(k for k, x in zip("ABC", abc) if x == obs)
        en = labels(c + day - 2)
        check(matches == expected and en in light, page)
        out[page] = [abc, matches, en, light]
    for pair, other in [("22+23", "43"), ("51+52", "40")]:
        check(out[pair] == out[other], pair)
    # Replacing observed 文曲 with the position computed for 亥 changes the answer.
    alt = gui(4 + BRANCHES.index("亥"), 8)
    check(alt == "未酉酉" and "午" not in alt, "61 亥")
    # Require a single choice to fit both unjoined images, even if all others drop.
    check(not set(out["40"][1]) & set(out["61"][1]), "40 vs 61")
    # Test how much the 61 direction finding depends on the day reading.
    possible = {k: [d for d in range(1, 31) if gui(2, d)[i] == "午"]
                for i, k in enumerate("ABC")}
    check(possible == {"A": [8, 20], "B": [10, 22], "C": [6, 18, 30]}, "day")
    return out, alt, possible


def shifted_marks():
    # Positions from previous chart readings are fixed before reading 禄权.
    # Page, 府, offsets of the selected 府-series stars, observed stars,
    # observed marks on those stars, expected shift. For 59 include 禄 only.
    rows = [("59", "申", (3,), "戌", "戌", -1),
            ("61", "丑", (2, 1), "辰卯", "辰卯", 1)]
    out = {}
    for page, fu, offsets, observed, marks, delta in rows:
        f = BRANCHES.index(fu)
        baseline = labels(*(f + x for x in offsets))
        check(labels(*(f + x + delta for x in offsets)) == observed, page)
        check(len(marks) == len(observed), page)
        check(marks == observed and all(a != b for a, b in zip(marks, baseline)), page)
        out[page] = [baseline, observed, marks]
    return out


def check_joins():
    # Paper positions 午/未, 丑/子, from left to right along the two seams.
    out = {}
    for page, top, bottom in [("14+15", "辰卯", "酉戌"), ("22+23", "辰巳", "亥戌")]:
        candidates = [[sign, k] for sign, k in product((1, -1), range(12))
                      if labels(*(sign * p + k for p in (6, 7, 1, 0))) == top + bottom]
        check(len(candidates) == 1, page)
        out[page] = candidates[0]
    return out


def main():
    by_hour, shared_hours = read_hours()
    by_day, alt, possible = read_days()
    print(json.dumps({"hours": by_hour, "cross_pair_shared_hours": shared_hours,
                      "tiangui": by_day, "61_hai_ABC": alt,
                      "61_days_given_qu_yin_gui_wu": possible,
                      "marks": shifted_marks(), "seams": check_joins()},
                     ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
