"""欧阳修的两个六月。只重放文献假设，不改排盘。运行本文件得 JSON。"""
from itertools import product
import json


CYCLE = tuple("甲乙丙丁戊己庚辛壬癸"[i % 10] + "子丑寅卯辰巳午未申酉戌亥"[i % 12]
              for i in range(60))


def check(actual, expected):
    if actual != expected:
        raise ValueError((actual, expected))


def shift(name, days):
    return CYCLE[(CYCLE.index(name) + days) % 60]


def ordinal(first, name):
    return (CYCLE.index(name) - CYCLE.index(first)) % 60 + 1


def jdn(year, month, day, gregorian=False):
    """Noon of civil date. Gregorian here is explicitly proleptic."""
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12 * a - 3
    shared = day + (153 * m + 2) // 5 + 365 * y + y // 4
    if gregorian:
        return shared - y // 100 + y // 400 - 32045
    return shared - 32083


def season_1007():
    # Do not use the burial to infer both the first and the ordinal.
    may, july = "丙申", "乙丑"
    cases = []
    for m, leap, june in product((29, 30), repeat=3):
        if shift(may, m + leap + june) != july:
            continue
        first = shift(may, m + leap)
        cases.append(dict(lengths=[m, leap, june], first=first,
                          may_edict=ordinal(may, "乙丑") <= m,
                          sixth_entry=ordinal(first, "丙申"),
                          burial=ordinal(first, "乙卯"), d21=shift(first, 20)))
    check([r["lengths"] for r in cases], [[29, 30, 30], [30, 29, 30], [30, 30, 29]])
    check([r["burial"] for r in cases], [21, 21, 20])
    check([r["sixth_entry"] for r in cases], [2, 2, 1])
    check([r["d21"] for r in cases], ["乙卯", "乙卯", "丙辰"])
    check([r["may_edict"] for r in cases], [False, True, True])
    check(ordinal(may, "乙丑"), 30)
    check(shift("乙卯", -20), "乙未")
    check([r["lengths"] for r in cases if r["may_edict"] and r["burial"] == 21],
          [[30, 29, 30]])
    check(shift(may, 30), "丙寅")
    check(ordinal("丙寅", "甲午"), 29)
    check(shift(july, 2), "丁卯")
    april = [[d, shift(may, -d), ordinal(shift(may, -d), "辛巳")] for d in (29, 30)]
    check(april, [[29, "丁卯", 15], [30, "丙寅", 16]])
    return cases, april


def diary_1036():
    may = shift("丙戌", -8)
    check(may, "戊寅")
    check(ordinal(may, "丁未"), 30)
    check(shift("丁未", 1), "戊申")
    check(shift("丁未", 2), "己酉")
    # No leap month here. Allow a missing heading before 丁未.
    cases = []
    for m, june in product((29, 30), repeat=2):
        first = shift(may, m)
        july = shift(first, june)
        if not (1 <= ordinal(first, "己酉") <= june
                and 1 <= ordinal(first, "丙子") <= june
                and 1 <= ordinal(july, "丁丑") <= 30):
            continue
        cases.append(dict(lengths=[m, june], first=first,
                          dingwei_in_may=ordinal(may, "丁未") <= m,
                          arrival=ordinal(first, "己酉"), birthday=ordinal(first, "戊辰"),
                          gaoyou=ordinal(first, "丙子"), july=july))
    check([(r["first"], r["arrival"], r["birthday"], r["gaoyou"], r["july"])
           for r in cases], [("丁未", 3, 22, 30, "丁丑"), ("戊申", 2, 21, 29, "丁丑")])
    check([r["birthday"] for r in cases if r["dingwei_in_may"]], [21])
    check(shift("癸亥", 2), "乙丑")
    check(ordinal("戊申", "戊辰"), 21)
    return cases


def compare_dates():
    # Independently convert the labelled dates before checking their difference.
    check(jdn(2000, 1, 1, True), 2451545)
    check(jdn(1582, 10, 4) + 1, jdn(1582, 10, 15, True))
    first = jdn(1007, 7, 17)
    for month, day, offset, name in [(4, 20, -88, "丁卯"), (5, 19, -59, "丙申"),
                                     (6, 18, -29, "丙寅"), (7, 17, 0, "乙未"),
                                     (8, 16, 30, "乙丑")]:
        n = jdn(1007, month, day)
        check((n - first, CYCLE[(n + 49) % 60]), (offset, name))
    rows = []
    for d in range(1, 31):
        n = first + d - 1
        day = shift("乙未", d - 1)
        check(day, CYCLE[(n + 49) % 60])
        cells = []
        for gregorian in (False, True):
            found = [f"{m:02d}-{i:02d}" for m in (7, 8) for i in range(1, 32)
                     if jdn(1007, m, i, gregorian) == n]
            check(len(found), 1)
            cells.append(found[0])
        rows.append([d, day, n, *cells])
    check(rows[20], [21, "乙卯", 2089082, "08-06", "08-12"])
    check(rows[21][1], "丙辰")
    check(rows[25][1], "庚申")
    check([[r[0], r[1]] for r in rows if "08-01" in r[3:]], [[10, "甲辰"], [16, "庚戌"]])
    return [r for r in rows if r[0] in (1, 2, 7, 10, 15, 16, 21, 22, 26, 30)]


def replay():
    cases, april = season_1007()
    return dict(months=cases, april=april, diary=diary_1036(), dates=compare_dates())


if __name__ == "__main__":
    print(json.dumps(replay(), ensure_ascii=False, separators=(",", ":")))
