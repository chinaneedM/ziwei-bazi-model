"""限、岁同宫与流曜坐标的有界反查。输入全列在此，不导入运行时。"""

from itertools import product

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
B = BRANCHES.index
# 《方書》8、10、11幅。己／巳等按干支栏位作条件归一。
START = {b: B(p) for group, p in (("申子辰", "戌"), ("巳酉丑", "未"),
                                ("寅午戌", "辰"), ("亥卯未", "丑")) for b in group}
LU = "寅卯巳午巳午申酉亥子"
CHANG = "巳午申酉申酉亥子寅卯"
QU = "酉申午巳午巳卯寅子亥"
# 独立抄列 temporal_auxiliary.py 中 FLOW_CHANG_QU_BY_STEM 的两列合项。
PAIR_CONTROL = "巳酉 午申 申午 酉巳 申午 酉巳 亥卯 子寅 寅子 卯亥".split()
# 南阳堂第85幅右，15AM 第十三节。保留十二在辰巳两见、十一缺。
WOOD = ((25,), (2, 28), (3, 5), (6, 8), (1, 9, 12), (4, 12, 14),
        (7, 15, 17), (10, 18, 20), (13, 21, 23), (16, 24, 26),
        (19, 27, 29), (22, 30))


def check(label, actual, expected):
    if actual != expected:
        raise ValueError(f"{label}: {actual!r} != {expected!r}")


def zodiac(index):
    return BRANCHES[index % 12]


def year(index):
    return STEMS[index % 10] + zodiac(index)


def minor(birth, direction, elapsed):
    return (START[zodiac(birth)] + direction * elapsed) % 12


def annual_stars(index):
    lu = B(LU[index % 10])
    return "".join(zodiac(lu + i) for i in (0, 1, -1))


def four(focus):
    return {zodiac(B(focus) + d) for d in (0, 4, 8, 6)}


def observers(targets):
    return "".join(p for p in BRANCHES if set(targets) <= four(p))


def test_example():
    check("起支", "".join(zodiac(START[p]) for p in BRANCHES), "戌未辰丑" * 3)
    gap, = [n for n in range(60) if year(n) == "己丑"]
    check("甲子到己丑", gap, 25)
    check("本命禄羊陀", annual_stars(0), "寅卯丑")
    check("流禄羊陀", annual_stars(gap), "午未巳")
    check("顺逆与错一步", [zodiac(minor(0, d, n)) for n in (gap, gap - 1)
                           for d in (1, -1)], list("亥酉戌戌"))
    # 候选年不预填己丑。年干、年支必须来自同一甲子循环。
    candidates = {}
    for direction in (1, -1):
        candidates[direction] = {year(n) for n in range(60)
                                 if annual_stars(n) == "午未巳"
                                 and minor(0, direction, n) == B("亥")}
    check("有星位而失年题", candidates, {1: {"丁丑", "己丑"}, -1: {"丁亥", "己亥"}})
    check("三项具见", observers("卯未巳"), "亥")
    check("强加本陀", observers("卯未巳丑"), "")
    check("强加流禄", observers("卯未巳午"), "")
    # 同一命宫下的斗君。月从正月起，时从子时起。
    pairs = [(m, h) for m, h in product(range(1, 13), range(12))
             if zodiac(1 + m - h) == "巳"]
    doujun = [zodiac(gap - (m - 1) + h) for m, h in pairs]
    check("丑年斗君", doujun, ["戌"] * 12)
    print("甲子至己丑", gap, "步，顺亥逆酉，三项观察宫", observers("卯未巳"),
          "，斗君", doujun[0], len(doujun), "组")


def test_days():
    # 先按日聚合所有原格，再分坐、会、缺、重。不得用后一个十二覆盖前一个。
    positions = {d: set() for d in range(1, 31)}
    for zi, dates in enumerate(WOOD):
        for d in dates:
            positions[d].add(zodiac(4 - zi + 6))  # 七杀＝天府顺六
    check("缺重宫", {d: p for d, p in positions.items() if len(p) != 1},
          {11: set(), 12: set("午巳")})
    seat = [d for d, p in positions.items() if p == {"亥"}]
    seen = [d for d, p in positions.items() if len(p) == 1 and p <= four("亥")]
    check("坐亥", seat, [22, 30])
    check("单值落在亥之三方四正", seen, [4, 6, 8, 10, 14, 18, 20, 22, 30])
    # 对照通行补数模型，不回填原格。
    model = {}
    for d in range(1, 31):
        q = (d + 2) // 3
        r = q * 3 - d
        zi = q + 1 + (-r if r % 2 else r)
        model[d] = zodiac(10 - zi)
    check("模型坐亥", [d for d, p in model.items() if p == "亥"], seat)
    check("模型坐照", [d for d, p in model.items() if p in four("亥")],
          sorted(seen + [12]))
    print("木三原表，坐亥", seat, "，含坐在内单值入四宫", seen)


def positions_at(birth, life, bureau, sex, age, *, direction=None, natal=False):
    """按大限、小限、太岁的顺序返回三支。sex +1男、-1女。"""
    if age < bureau:
        raise ValueError("未入第一大限")
    elapsed = age - 1
    major_direction = sex if birth % 2 == 0 else -sex
    major = (B(life) + major_direction * ((age - bureau) // 10)) % 12
    small = minor(birth, sex if direction is None else direction, elapsed)
    tai = (birth + (0 if natal else elapsed)) % 12
    return "".join(zodiac(place) for place in (major, small, tai))


def mask(life, positions):
    """只记录与命宫同支的项目。"""
    return "".join(key for key, place in zip("DST", positions) if place == life)


def test_meetings():
    # 年支×一轮太岁，另用闭式复核逐年步进。
    for sex in (1, -1):
        hits = [(y, n) for y, n in product(range(12), repeat=2)
                if minor(y, sex, n) == (y + n) % 12]
        expected = [] if sex == 1 else [(y, n) for y, n in product(range(12), repeat=2)
                                        if n % 6 == (5 - 2 * y) % 6]
        check("小限太岁同宫", hits, expected)
        print("男" if sex == 1 else "女", "同宫", len(hits), "/ 144")
    # 同为甲子命巳，木三，首两限。每类只列第一次，不补造抄本案例。
    first = {}
    by_sex = {1: set(), -1: set()}
    for age in range(3, 23):
        for sex, label in ((1, "男"), (-1, "女")):
            positions = positions_at(0, "巳", 3, sex, age)
            key = mask("巳", positions)
            if key:
                first.setdefault(key, (label, age, positions))
                by_sex[sex].add(key)
    check("命宫七类", first, {
        "D": ("男", 3, "巳子寅"), "S": ("男", 20, "午巳未"), "T": ("男", 18, "午卯巳"),
        "DS": ("男", 8, "巳巳未"), "ST": ("女", 18, "辰巳巳"), "DT": ("男", 6, "巳卯巳"),
        "DST": ("女", 6, "巳巳巳"),
    })
    check("男女各达到上界", by_sex,
          {1: {"D", "S", "T", "DS", "DT"}, -1: {"D", "ST", "DST"}})
    # 阴年女例将大限方向挪给小限，与男女全顺给出同一个反事实。
    control = (1, "辰", 4, -1, 4)
    variants = [positions_at(*control), positions_at(*control, direction=1),
                positions_at(*control, natal=True)]
    check("乙丑女三读", variants, ["辰辰辰", "辰戌辰", "辰辰丑"])
    check("乙丑女命宫", [mask("辰", pos) for pos in variants], ["DST", "DT", "DS"])
    # 固定观察宫时，太岁与小限各十二步恰到一次。两者要么总同到，要么总错开。
    bounds = set()
    for y, sex, m in product(range(12), (1, -1), range(12)):
        flags = {(minor(y, sex, n) == m, (y + n) % 12 == m) for n in range(12)}
        bounds.add(2 * len(flags) - 1)  # 大限可在或不在，剔除三者全不在
    check("同时或错开的组数上界", bounds, {3, 5})
    print("甲子命巳首例", first, "，乙丑女四岁三读 DST / DT / DS")


def test_flow_pairs():
    pairs = [c + q for c, q in zip(CHANG, QU)]
    check("归一十干表", pairs, PAIR_CONTROL)
    check("禄位编码", [zodiac(B(l) + 3) + zodiac(11 - B(l)) for l in LU], pairs)
    check("同码干", [STEMS[i] + STEMS[j] for i in range(10) for j in range(i + 1, 10)
                     if pairs[i] == pairs[j]], ["丙戊", "丁己"])
    equal = sum(a == b for a, b in product(pairs, repeat=2))
    swapped = sum(a != b and a == b[::-1] for a, b in product(pairs, repeat=2))
    check("同名同支、换名同支", (equal, swapped), (14, 12))
    check("甲己对调", (pairs[0], pairs[5]), ("巳酉", "酉巳"))
    same = [(m, zodiac(h)) for m, h in product(range(1, 13), range(12))
            if zodiac(1 + m - h) == "巳" and zodiac(10 - h) + zodiac(4 + h) == pairs[5]]
    check("本命昌曲恰与己年相同", same, [(5, "丑")])
    print("流昌曲", len(pairs), "干", len(set(pairs)), "组，十干交叉同名", equal,
          "，对调", swapped, "，巳命同己年", same)


if __name__ == "__main__":
    test_example()
    test_days()
    test_meetings()
    test_flow_pairs()
