"""TN213 匿名纸格复算。Python 3 标准库。图面原读是输入，不从预测补字。"""
import json
from itertools import product

B = "子丑寅卯辰巳午未申酉戌亥"
G = "甲乙丙丁戊己庚辛壬癸"
I = B.index
STARS = "紫微 太阳 武曲 天同 廉贞 天府 太阴 贪狼 巨门 天梁 七杀 破军".split()
# 盘号用右半幅代表拼盘。日、局、查表格、依上列顺序的实读 P。? 是未读。
PLATES = {
    38: (17, 4, "卯", "卯子亥戌未丑寅卯辰午未亥"),
    45: (17, 4, "卯", "卯子亥戌未丑寅卯辰午未亥"),
    55: (14, 5, "卯", "卯子亥戌未丑寅卯辰午未亥"),
    59: (28, 6, "申", "申巳辰卯子申?酉戌子丑巳"),
    60: (10, 3, "未", "未辰卯寅亥酉戌亥子寅卯未"),
    61: (8, 4, "卯", "卯子亥戌未丑卯辰巳未申子"),
}
# 盘号、年支、男女、连续两纸格起点及各自内缘原读。先列纸格，再比较安小限起点。
INNER = {
    35: ("戌男", "辰", "戌亥"), 37: ("午女", "辰", "午巳"),
    38: ("巳男", "未", "巳午"), 39: ("卯男", "丑", "卯辰"),
    40: ("午男", "辰", "午未"), 41: ("丑男", "未", "丑寅"),
    42: ("丑女", "未", "丑子"), 43: ("亥男", "丑", "亥子"),
    44: ("申女", "戌", "申未"), 45: ("卯男", "丑", "卯辰"),
    51: ("午男", "辰", "午未"), 55: ("辰女", "戌", "辰卯"),
    59: ("丑女", "未", "丑寅"), 60: ("未女", "丑", "未申"),
    61: ("戌男", "辰", "戌亥"),
}
# 盘心时字候读、命身纸格、昌曲纸格。不列月，不用时字预测来补身宫。
HOURS = {59: ("亥", "申?", "亥卯"), 60: ("酉", "寅申", "丑丑"), 61: ("亥", "丑亥", "子寅")}


def check(value, where):
    if not value:
        raise ValueError(where)


def label(i):
    return B[i % 12]


def ziwei(day, n):
    q = (day + n - 1) // n
    r = q * n - day
    return (1 + q + (-1) ** r * r) % 12


def positions(z):
    return "".join(label(z + k) for k in (0, -3, -4, -5, -8)) + "".join(
        label(4 - z + k) for k in (0, 1, 2, 3, 5, 6, 10))


def plates():
    table = [positions(ziwei(d, n)) for d, n in product(range(1, 31), range(2, 7))]
    check(len(table) == 150 and len(set(table)) == 12, "局日")
    out = {}
    for p, (d, n, start, obs) in PLATES.items():
        ref = positions(ziwei(d, n))
        check(len(obs) == len(ref) == len(STARS) and ref[0] == start, (p, "查表"))
        delta = [None if a == "?" else (I(a) - I(b) + 6) % 12 - 6 for a, b in zip(obs, ref)]
        bad = []
        for i, j in product(range(5), range(5, 12)):
            if obs[i] == obs[j] != "?" and not any(t[i] == t[j] for t in table):
                bad.append(STARS[i] + STARS[j])
        step = {59: -1, 61: 1}.get(p, 0)
        check(delta[:6] == [0] * 6 and set(delta[6:]) == ({None, -1} if p == 59 else {step}), p)
        check(delta[6] is None if p == 59 else None not in delta, p)
        expected = (["紫微太阴"] if p == 61 else []) + (["太阳破军", "廉贞天梁"] if step else [])
        check(bad == expected, (p, bad))
        if bad:
            # Both equalities have the same residue. Test other stars separately.
            residue = (2*I(start)-5) % 12
            check(residue == step % 12 and
                  all(delta[j] % 12 == residue for j in [7, 8, 10]), (p, "同宫约束"))
        out[p] = dict(read=obs, expected=ref, hits=delta.count(0),
                      scored=12 - delta.count(None), after_fu=step, impossible_pairs=bad)
    return out


def inner():
    anchor = {y: a for group, a in zip(("寅午戌", "申子辰", "巳酉丑", "亥卯未"), "辰戌未丑") for y in group}
    directions = {}
    for p, ((year, sex), first, pair) in INNER.items():
        check(first == anchor[year] and pair[0] == year, (p, "年支"))
        diff = (I(pair[1]) - I(pair[0])) % 12
        check(diff in (1, 11), (p, "方向"))
        forward = diff == 1
        directions[p] = (forward, forward == (sex == "男"), forward == ((I(year) % 2 == 0) == (sex == "男")))
    failures = [p for p, (_, ok, _) in directions.items() if not ok]
    totals = [sum(flags) for flags in zip(*directions.values())]
    check(len(INNER) == 15 and failures == [59, 60] and totals == [11, 13, 9], "小限")
    # 盘心细目不转录。40 与 51＋52 疑同一输入异绘，另计合并及去拼读的敏感性。
    check(INNER[40] == INNER[51], "疑同输入")
    subsets = {}
    for name, skip in (("merge_40_51", {51}), ("omit_halves", {51, 55})):
        kept = [flags for p, flags in directions.items() if p not in skip]
        counts = [sum(x) for x in zip(*kept)]
        subsets[name] = [len(kept)] + counts
    check(subsets == {"merge_40_51": [14, 10, 12, 8], "omit_halves": [13, 10, 11, 7]}, subsets)
    return dict(anchors=len(INNER), clockwise=totals[0], by_sex=totals[1],
                by_polarity_and_sex=totals[2], exceptions=failures, subsets=subsets)


def hours():
    out = {}
    for p, (trial, (life, body), changqu) in HOURS.items():
        # 穷举月时，只报告时支集合。身字不清时命字本身不能独立定时。
        possible = {h for m, h in product(range(1, 13), range(12))
                    if label(1 + m - h) == life and (body == "?" or label(1 + m + h) == body)}
        found = [h for h in range(12) if label(10 - h) + label(4 + h) == changqu]
        check(len(found) == 1 and I(trial) in possible, p)
        joint = possible.intersection(found)
        check(bool(joint) == (p != 61) and label(found[0]) == {59: "亥", 60: "酉", 61: "戌"}[p], p)
        out[p] = dict(text=trial, life_body_hours="".join(map(label, sorted(possible))),
                      changqu_hour=label(found[0]), joint="".join(map(label, sorted(joint))))
    return out


def bureau60():
    # 通行五虎遁和三十纳音对。专验年支未、年命金、命寅、盘心木局能否同时满足。
    pairs = "金火木土金火水土金木水土火木水" * 2
    nayin = {G[i % 10] + label(i): pairs[i // 2] for i in range(60)}
    stem_at_yin = dict(zip(G, "丙戊庚壬甲" * 2))
    cases = {s: (nayin[s + "未"], nayin[stem_at_yin[s] + "寅"]) for s in G if s + "未" in nayin}
    year = [s for s, (a, _) in cases.items() if a == "金"]
    bureau = [s for s, (_, b) in cases.items() if b == "木"]
    check(year == ["乙"] and bureau == ["辛"] and cases["乙"][1] == "土", cases)
    d, n, _, obs = PLATES[60]
    alt = positions(ziwei(d, 5))
    check(n == 3 and alt[0] == "卯" and all(x != y for x, y in zip(obs, alt)), alt)
    # 第21、22幅乙干一行暂读，逐格只检验同格，不把相邻字义升为唯一归属。
    z = ziwei(d, n)
    four = "".join(map(label, (z - 1, 4 - z + 5, z, 4 - z + 1)))
    check(four == "午寅未戌", four)
    return dict(year_metal=year, life_wood=bureau, common=sorted(set(year) & set(bureau)),
                yi_life=stem_at_yin["乙"] + "寅", earth_start=alt[0], earth_hits=0, yi_four=four)


if __name__ == "__main__":
    print(json.dumps(dict(plates=plates(), inner=inner(), hours=hours(), bureau60=bureau60()),
                     ensure_ascii=False, separators=(",", ":")))
