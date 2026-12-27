"""Recompute finite chart controls from the readings in the adjacent note."""

import json
from itertools import product
from math import prod


BRANCH = "子丑寅卯辰巳午未申酉戌亥"
STEM = "甲乙丙丁戊己庚辛壬癸"
LU = "寅卯巳午巳午申酉亥子"
PAIR = ("丑未", "子申", "亥酉", "亥酉", "丑未", "子申", "丑未", "午寅", "卯巳", "卯巳")
# Five-element numbers for successive pairs from jiazi. Not a diplomatic text.
NAYIN = (4, 6, 3, 5, 4, 6, 2, 5, 4, 3, 2, 5, 6, 3, 2,
         4, 6, 3, 5, 4, 6, 2, 5, 4, 3, 2, 5, 6, 3, 2)
STARTS = range(1, 11)
OLD = (("孔", "子", 1, 5, 73, "未"), ("颜", "寅", -1, 3, 32, "亥"),
       ("吕", "寅", -1, 6, 68, "未"), ("貂", "未", -1, 2, 28, "辰"),
       ("杨", "未", -1, 5, 40, "卯"))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def b(index):
    return BRANCH[index % 12]


def palace(stem, life):
    index = BRANCH.index(life)
    g = (2 * STEM.index(stem) + 2 + (index - 2) % 12) % 10
    number = next(i for i in range(60) if i % 10 == g and i % 12 == index)
    return STEM[g] + life, NAYIN[number // 2]


def major(row, k, start):
    _, life, d, j, age, _ = row
    first = j if start is None else start
    return b(BRANCH.index(life) + d * (k + (age - first) // 10))


def fits(rows, k, start):
    return all(major(row, k, start) == row[-1] for row in rows)


def fixed(rows):
    return [[k, s] for k, s in product((0, 1), STARTS) if fits(rows, k, s)]


def minor(y, age, d):
    return b(10 - 3 * BRANCH.index(y) + d * (age - 1))


def minor_inputs(age, target, d):
    return "".join(y for y in BRANCH if minor(y, age, d) == target)


def inverse(target, d, age, start, k=1):
    return b(BRANCH.index(target) - d * (k + (age - start) // 10))


def water(day):
    return (1 + day // 2) % 12


def probe(name, d, target, small, anchor):
    """Conditional life-palace filter. Test the anchor before enforcing water."""
    options = []
    for s in STARTS:
        life = inverse(target, d, 32, s)
        stems = "".join(g for i, g in enumerate(STEM)
                        if (-1) ** i == d and life in anchor[i])
        water_stems = "".join(g for g in stems if palace(g, life)[1] == 2)
        options.append([s, life, stems, water_stems])
    keep = [s for s, _, stems, _ in options if stems]
    forward = minor_inputs(32, small, 1)
    reverse = minor_inputs(32, small, -1)
    check(keep == [1, 2] and not reverse, name)
    sensitivity = {
        age: [s for s in STARTS if any(
            (-1) ** i == d and inverse(target, d, age, s) in anchored
            for i, anchored in enumerate(anchor)
        )] for age in (31, 32, 33, 34)
    }
    check(sensitivity == {a: list(range(1, a - 29)) for a in sensitivity}, "age offsets")
    return {"by_s": options, "eligible_s": keep, "forward": forward, "reverse": reverse,
            "sensitivity": sensitivity}


def main():
    old = fixed(OLD)
    check(old == [[1, n] for n in range(4, 9)] and fits(OLD, 1, None), "five charts")
    xiang = probe("项羽", -1, "寅", "申", LU)
    liu = probe("刘伶", 1, "巳", "巳", PAIR)
    check(xiang["by_s"][1][1:] == ["午", "丁己", "丁"], "lu")
    check(liu["by_s"][1][1:] == ["丑", "甲戊庚", "甲"], "kui/yue")
    check(xiang["forward"] == "卯未亥" and liu["forward"] == "子辰申", "minor signs")
    opposition = [y for y in liu["forward"] if b(BRANCH.index(y) + 31) == "亥"]
    check(opposition == ["辰"], "conditional annual opposition")
    samples = []
    for month, h, day in product(range(1, 13), range(12), range(1, 31)):
        z = water(day)
        f = 4 - z
        if (b(1 + month - h), b(11 + h), b(11 - h), b(f + 3)) == ("午", "寅", "申", "子"):
            samples.append([month, b(h), day, b(z), b(f), b(f + 1), b(z - 5)])
    check(samples == [[8, "卯", day, "未", "酉", "戌", "寅"] for day in (12, 13)], "extra")
    # Modern comparison fields, deliberately separate from the two inverse tests.
    modern = []
    supplemental = []
    for name, year, month, age, target in (("孔允夫", "丁丑", 9, 32, "寅"),
                                          ("伍明辅", "己酉", 3, 62, "巳")):
        life = b(1 + month - BRANCH.index("辰"))
        stem_branch, bureau = palace(year[0], life)
        row = name, life, -1, bureau, age, target
        modern.append(row)
        supplemental.append([name, stem_branch, bureau, major(row, 1, None),
                             sorted({major(row, 1, s) for _, s in old}),
                             minor(year[1], age, 1), minor(year[1], age, -1),
                             b(BRANCH.index(year[1]) + age - 1)])
    check(supplemental == [["孔允夫", "丙午", 2, "寅", ["卯"], "寅", "子", "申"],
                           ["伍明辅", "丙子", 2, "巳", ["午"], "申", "午", "戌"]], "secondary")
    z = water(18)
    f = 4 - z
    stars = [b(z), b(f + 6), b(f + 1), b(z - 5), b(0 + 5), b(BRANCH.index(LU[5]) - 1)]
    check(stars == list("戌子未巳巳巳"), "day 18")
    combined = OLD + tuple(modern)
    check(fixed(modern) == [[1, 1], [1, 2]] and not fixed(combined), "no common s")
    check(fits(combined, 1, None), "adjacent, starting by bureau")
    per = {j: [s for s in STARTS if fits([r for r in combined if r[3] == j], 1, s)]
           for j in range(2, 7)}
    total = prod(map(len, per.values()))
    check(total == 8960, "remaining starts")
    zilu = ("子路", "申", -1, 3, 32, "巳")
    zilu_pair = [minor("丑", 32, d) for d in (1, -1)]
    check(zilu_pair == ["寅", "子"] and fixed(OLD + (zilu,)) == old, "194R")
    check(major(zilu, 1, None) == "巳" and b(BRANCH.index("丑") + 31) == "申", "194R year")
    # Keep the adverse case out of the positive test. Count it separately.
    duan = ("端木赐", "未", -1, 5, 35, "亥")
    outputs = {k: "".join(sorted({major(duan, k, s) for s in STARTS}, key=BRANCH.index))
               for k in (0, 1)}
    small = [minor("卯", 41, d) for d in (1, -1)]
    check(not fixed((duan,)) and outputs == {0: "辰巳", 1: "卯辰"}, "negative case")
    check(small == ["巳", "酉"] and "未" not in LU, "other controls")
    print(json.dumps({
        "old_fixed": old, "194R_minor": zilu_pair, "xiang": xiang, "liu": liu,
        "liu_if_annual_opposition": opposition, "xiang_stronger_conditions": samples,
        "secondary": supplemental, "day18": stars, "secondary_fixed": fixed(modern),
        "common_fixed": fixed(combined), "adjacent_by_bureau": fits(combined, 1, None),
        "allowed_by_bureau": per, "combinations": total, "duan_major": outputs,
        "duan_minor": small, "duan_fixed": fixed((duan,)),
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
