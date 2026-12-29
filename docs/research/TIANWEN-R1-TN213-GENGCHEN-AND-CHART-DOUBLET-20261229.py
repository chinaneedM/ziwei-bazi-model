"""TN213 8/9 and 26/27. Isolated positional checks, no chart runtime."""
from itertools import product
import json

STEM, BRANCH = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
CYCLE = tuple(STEM[i % 10] + BRANCH[i % 12] for i in range(60))
ELEMENT = "金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"
BUREAU = {"水": 2, "木": 3, "金": 4, "土": 5, "火": 6}
LOCS = (2, 3, 5, 6, 5, 6, 8, 9, 11, 0)


def check(value, expect):
    if value != expect:
        raise ValueError((value, expect))
    return value


def nayin(name):
    return ELEMENT[CYCLE.index(name) // 2]


def palace(stem, ming):
    start = (2 * (stem % 5) + 2) % 10
    gz = STEM[(start + (ming - 2) % 12) % 10] + BRANCH[ming]
    return gz, BUREAU[nayin(gz)]


def zpos(n, d):
    q = (d + n - 1) // n
    r = n * q - d
    return (q + 1 + (-r if r % 2 else r)) % 12


def main(z):
    f = (4 - z) % 12
    return {name: (base + offset) % 12
            for base, names, offsets in (
                (z, '紫机日武同廉', (0, -1, -3, -4, -5, -8)),
                (f, '府阴贪巨相梁杀破', (0, 1, 2, 3, 4, 5, 6, 10)))
            for name, offset in zip(names, offsets)}


def gates():
    # Coordinates are observations on the paper, independent of the year caption.
    return [(8, lambda i: LOCS[i % 10]), (6, lambda i: 10-i),
            (5, lambda i: 9-i), (8, lambda i: 4+i), (6, lambda i: (2+1-9) % 12)]


def fits(point, i, s=1, k=0):
    slot, calc = point
    return (s*slot + k - calc(i)) % 12 == 0


def audit_year():
    tests = gates()
    labels = [{i for i in range(60) if fits(t, i)} for t in tests[:4]]
    check([len(a) for a in labels], [6, 5, 5, 5])
    check(labels[1] == labels[2] == labels[3], True)
    check(labels[0] & labels[1], {16})
    check({CYCLE[i] for i in labels[0] if nayin(CYCLE[i]) == "木"}, {"庚寅", "庚申"})
    check({CYCLE[i] for i in labels[1] if nayin(CYCLE[i]) == "木"}, {"戊辰"})
    rows = list(product((1, -1), range(12), range(60)))
    sizes = [len(rows)]
    for j, t in enumerate(tests):
        rows = [(s, k, i) for s, k, i in rows if fits(t, i, s, k)]
        sizes.append(len(rows))
        if j == 3:
            before = check(rows, [(1, 0, 16), (1, 6, 10)])
    check(sizes, [1440, 120, 8, 4, 2, 1])
    check(rows, [(1, 0, 16)])
    check(CYCLE[16], "庚辰")
    check(nayin("庚辰"), "金")
    check(palace(6, 6), ("壬午", 3))
    check(palace(4, 6), ("戊午", 6))
    check(zpos(6, 24), 5)
    stars = main(check(zpos(3, 24), 9))
    check([stars[a] for a in "府武日机同阴贪巨"], [7, 5, 6, 8, 4, 8, 9, 10])
    check([nayin("乙未"), palace(1, 2), nayin("戊戌"), palace(4, 1)],
          ["金", ("戊寅", 5), "木", ("乙丑", 4)])
    candidates = ("同相", "阴同", "府同", "同阴")

    def ke_ji(z):
        p = main(z)
        return {name: BRANCH[p[name[0]]] + BRANCH[p[name[1]]] for name in candidates}

    split = check(ke_ji(9), dict(同相="辰亥", 阴同="申辰", 府同="未辰", 同阴="辰申"))
    same = check(ke_ji(11), dict(同相="午酉", 阴同="午午", 府同="巳午", 同阴="午午"))
    check([n for n, p in split.items() if set(p) == {"辰", "申"}], ["阴同", "同阴"])
    check([n for n, p in same.items() if p == "午酉"], ["同相"])
    check([n for n, p in same.items() if p[1] == "申"], [])
    return {"fixed": CYCLE[rows[0][2]], "free_counts": sizes,
            "before_ming": [(s, k, CYCLE[i]) for s, k, i in before],
            "ke_ji_8_9": split, "ke_ji_40": same}


def aux(m, h):
    return dict(命=(m+1-h) % 12, 身=(m+1+h) % 12, 辅=(m+3) % 12,
                弼=(11-m) % 12, 昌=(10-h) % 12, 曲=(4+h) % 12)


def audit_doublet():
    check(palace(5, 10), ("甲戌", 6))
    check([d for d in range(1, 31) if zpos(6, d) == 2], [6, 11, 21])
    a, b = aux(6, 9), aux(7, 10)
    check(a, dict(命=10, 身=4, 辅=9, 弼=5, 昌=1, 曲=1))
    check(b, dict(命=10, 身=6, 辅=10, 弼=4, 昌=0, 曲=2))
    expect = main(2)
    check([expect[n] for n in "紫府武贪梁"], [2, 2, 10, 4, 7])
    check(len(expect), 14)
    pairs = [(m, d, h) for m, d, h in product(range(1, 13), range(1, 31), range(12))
             if aux(m, h)["命"] == 10 and main(zpos(6, d)) == expect]
    check(len(pairs), 36)
    check((6, 6, 9) in pairs and (7, 11, 10) in pairs, True)
    counts = {}
    for name in ("身", "辅", "弼", "昌", "曲"):
        subset = [p for p in pairs if aux(p[0], p[2])[name] == a[name]]
        counts[name] = len(subset)
        if name != "身":
            check(subset, [(6, d, 9) for d in (6, 11, 21)])
    check(counts["身"], 6)

    def day_marks(m, d, h):
        spots = aux(m, h)
        return ((spots["辅"] + d - 1) % 12, (spots["昌"] + d - 2) % 12)

    check([day_marks(6, d, 9) for d in (6, 11, 21)], [(2, 5), (7, 10), (5, 8)])
    check(day_marks(7, 11, 10), (8, 9))
    san = {p for p in pairs if day_marks(*p)[0] == 2}
    en = {p for p in pairs if day_marks(*p)[1] == 5}
    zuo = {p for p in pairs if aux(p[0], p[2])["辅"] == 9}
    chang = {p for p in pairs if aux(p[0], p[2])["昌"] == 1}
    check(len(san), 3)
    check(len(en), 3)
    for matches in (san & en, zuo & san, chang & en, zuo & en, chang & san):
        check(matches, {(6, 6, 9)})
    # A different reading of the retreat in En Guang must not silently pass.
    check([p for p in chang if (1 + p[1] - 1) % 12 == 5], [])
    return {"same_ming_main": len(pairs), "one_more_condition": counts,
            "san_tai": sorted(san), "en_guang": sorted(en), "intersection": sorted(san & en),
            "A": a, "B": b, "surviving_days_after_month_or_hour": [6, 11, 21]}


if __name__ == "__main__":
    check(len(ELEMENT), 30)
    check(len(set(CYCLE)), 60)
    print(json.dumps({"8+9": audit_year(), "26+27": audit_doublet()},
                     ensure_ascii=False, sort_keys=True))
