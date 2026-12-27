"""《五行精紀》卷十六三例的候选参照、同值反例与条件历日复算。"""
import json
from itertools import product

G = "甲乙丙丁戊己庚辛壬癸"
Z = "子丑寅卯辰巳午未申酉戌亥"
CYCLE = tuple(G[i % 10] + Z[i % 12] for i in range(60))
LU = dict(zip(G, "寅卯巳午巳午申酉亥子"))
HORSE = {z: m for group, m in (("寅午戌", "申"), ("申子辰", "寅"),
                                ("巳酉丑", "亥"), ("亥卯未", "巳")) for z in group}
SOIL = "辰戌丑未"
AXES = "年月日时"
CHEN = ("壬申", "甲辰", "庚辰", "丁亥")
OU = ("丁未", "丁未", "丙辰", "庚寅")
XIAO = ("壬寅", "丁未", "乙酉", "庚辰")


def require(got, expected):
    if got != expected:
        raise ValueError(f"复算不合，得 {got!r}，预期 {expected!r}")


def hour(stem, branch):
    return G[(2 * G.index(stem) + Z.index(branch)) % 10] + branch


def month(stem, branch):
    # 年干分五组，按建寅顺行，子丑在亥之后。
    first = "丙戊庚壬甲"[G.index(stem) % 5]
    return G[(G.index(first) + "寅卯辰巳午未申酉戌亥子丑".index(branch)) % 10] + branch


def flight(chart, target, vector, outside):
    values = [hour(p[0], "午")[0] for p in chart]
    require("".join(values), vector)
    require([a for a, v in zip(AXES, values) if v == target], ["日"])
    require("".join(g for g in G if hour(g, "午")[0] == target), outside)
    return values


def birthday(start, ordinal):
    return CYCLE[(CYCLE.index(start) + ordinal - 1) % 60]


def main():
    require(len(set(CYCLE)), 60)
    require(len(HORSE), 12)
    for chart in (CHEN, OU, XIAO):
        y, m, d, h = chart
        require(all(p in CYCLE for p in chart), True)
        require(month(y[0], m[1]), m)
        require(hour(d[0], h[1]), h)
    chen = flight(CHEN, CHEN[0][0], "丙庚壬丙", "乙庚")
    ou = flight(OU, "甲", "丙丙甲壬", "丙辛")
    require([LU[g] for g in ou], ["巳", "巳", OU[3][1], "亥"])
    require([[a for a, p in zip(AXES, row) if p[1] in SOIL]
             for row in (CHEN, OU)], [["月", "日"], ["年", "月", "日"]])
    # 只比较同一个给定干的两个顺排函数，不把年干当日干。
    mismatches = [(g, z) for g, z in product(G, Z) if hour(g, z) != month(g, z)]
    require(mismatches, list(product(G, "子丑")))

    # 候选组合允许同柱。先只约束马禄同支，再加文中明举的申、乙、合。
    horses = [HORSE[p[1]] for p in XIAO]
    stipends = [LU[p[0]] for p in XIAO]
    require("".join(horses), "申巳亥寅")
    require("".join(stipends), "亥午卯申")
    pairs = [(i, j) for i, j in product(range(4), repeat=2) if horses[i] == stipends[j]]
    require(pairs, [(0, 3), (2, 0)])
    both = [(i, j, k) for i, j in pairs for k, p in enumerate(XIAO)
            if (G.index(XIAO[j][0]) - G.index(p[0])) % 10 == 5]
    require(both, [(0, 3, 2), (2, 0, 1)])
    triples = [(i, j, k) for i, j, k in both if horses[i] == "申" and XIAO[k][0] == "乙"]
    require(triples, [(0, 3, 2)])

    # 朔干支是外部条件。没有根据命例推朔，也不转换成公历。
    require(birthday("戊申", 21), "戊辰")
    tests = {}
    for n in (21, 22, 26):
        d = birthday("乙未", n)
        mid = hour(d[0], "午")
        tests[n] = (d, hour(d[0], "寅"), d[1] in SOIL, mid, LU[mid[0]])
    require(tests, {21: ("乙卯", "戊寅", False, "壬午", "亥"),
                    22: ("丙辰", "庚寅", True, "甲午", "寅"),
                    26: ("庚申", "戊寅", False, "壬午", "亥")})
    for length in (29, 30):
        possible = []
        for n in range(1, length + 1):
            d = birthday("乙未", n)
            if d[1] in SOIL and hour(d[0], "寅") == "庚寅" and LU[hour(d[0], "午")[0]] == "寅":
                possible.append((n, d))
        require(possible, [(7, "辛丑"), (22, "丙辰")])
        require([n for n, d in possible if d[1] == "辰"], [22])
    require([first for first in CYCLE if birthday(first, 21) == "丙辰"], ["丙申"])
    print(json.dumps({"陈午干": chen, "欧阳午干": ou, "两遁同值": 120 - len(mismatches),
                      "萧马禄": [AXES[i] + AXES[j] + horses[i] for i, j in pairs],
                      "萧申位马禄合": ["".join(AXES[i] for i in t) for t in triples],
                      "乙未朔逐日条件": tests, "两种月长均合": possible}, ensure_ascii=False))


if __name__ == "__main__":
    main()
