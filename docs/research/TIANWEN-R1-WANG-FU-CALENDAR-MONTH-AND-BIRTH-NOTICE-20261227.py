"""王相公例的两个历月。文献输入和适用范围见同名文章。只用标准库。"""
from datetime import date
import json
from math import radians, sin

G, Z = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
CYCLE = tuple(G[i % 10] + Z[i % 12] for i in range(60))
J2000 = 2451545


def check(actual, expected):
    if actual != expected:
        raise ValueError((actual, expected))


def month_of(year, m):
    start = 2 * (G.index(year[0]) + 1)
    return G[(start + m - 1) % 10] + Z[(m + 1) % 12]


def hour_of(day, branch):
    return G[(G.index(day[0]) * 2 + Z.index(branch)) % 10] + branch


def step(day, n):
    return CYCLE[(CYCLE.index(day) + n) % 60]


def chronicle():
    # 两个相邻朔之间只能是二十九日或三十日。此步不用西历、节气或人物名字。
    first = ["丙寅", "丙申", "乙丑"]
    spans = [[n for n in (29, 30) if step(a, n) == b]
             for a, b in zip(first, first[1:])]
    check(spans, [[30], [29]])
    active = []
    for m, n in ((9, 30), (10, 29), (11, 29)):
        for d in range(n):
            if step(first[m - 9], d) == "丙寅":
                active.append((m, d + 1))
    check(active, [(9, 1), (11, 2)])
    check(step(first[2], 29), "甲午")
    check(step(first[1], 29), "乙丑")
    check(step(first[1], 30), "丙寅")
    check([step(first[2], k) for k in (0, 1, 2)], ["乙丑", "丙寅", "丁卯"])
    year = 1126 - 48 + 1
    check((year, CYCLE[(year - 4) % 60]), (1079, "己未"))
    check([month_of("己未", m) for m in (1, 9, 10, 11)], ["丙寅", "甲戌", "乙亥", "丙子"])
    check([hour_of("丙寅", b) for b in "子寅卯辰"], ["戊子", "庚寅", "辛卯", "壬辰"])
    # 不把时干当独立的第二条证据。辛卯也可由辛日得到。
    check([g for g in G if hour_of(g, "卯") == "辛卯"], ["丙", "辛"])
    return {"九十月长": [s[0] for s in spans], "丙寅所在": active,
            "十月要到第几日才逢丙寅": 31, "丙寅日卯时": hour_of("丙寅", "卯")}


def longitude(jd_tt):
    # 现代低精度视黄经，只作邻日差异试验。
    t = (jd_tt - J2000) / 36525
    mean = 280.46646 + t * (36000.76983 + 0.0003032 * t)
    m = radians(357.52911 + t * (35999.05029 - 0.0001537 * t))
    center = ((1.914602 - t * (0.004817 + 0.000014 * t)) * sin(m)
              + (0.019993 - 0.000101 * t) * sin(2 * m) + 0.000289 * sin(3 * m))
    return (mean + center - 0.00569 - 0.00478 * sin(radians(125.04 - 1934.136 * t))) % 360


def crossing(target, anchor):
    lo, hi = anchor, anchor + 14
    check(140 < longitude(lo) < target < longitude(hi) < 310, True)
    for _ in range(34):
        mid = (lo + hi) / 2
        if longitude(mid) < target:
            lo = mid
        else:
            hi = mid
    check(abs(longitude(hi) - target) < 1e-7, True)
    return hi


def jdn(day):
    return J2000 + (day - date(2000, 1, 1)).days


def julian_jdn(year, month, day):
    shift = (14 - month) // 12
    y = year + 4800 - shift
    m = month + 12 * shift - 3
    return day + (153 * m + 2) // 5 + 365 * y + y // 4 - 32083


def gz(number):
    return CYCLE[(number + 49) % 60]


def solar_bound(year, month, angle, sample):
    # 取前推格里历当月中值算 ΔT，以宽松的人为扰动检验这一天是否可能压界。
    u = (year + (month - 0.5) / 12 - 1000) / 100
    delta = (1574.2 - 556.01 * u + 71.23472 * u**2 + 0.319781 * u**3
             - 0.8503463 * u**4 - 0.005050998 * u**5 + 0.0083572073 * u**6)
    start = jdn(date(year, month, 1))

    def relative(degrees, error_s, zone):
        tt = crossing(degrees, start)
        return tt - (delta + error_s) / 86400 + zone / 24 + 0.5 - sample

    out = (relative(angle - 0.5, 1800, 6), relative(angle, 0, 8),
           relative(angle + 0.5, -1800, 9))
    check(out[0] < out[1] < out[2], True)
    return [round(x, 4) for x in out]


def season(year, jd, m):
    # m 为拟验节月序号，八月白露，十月立冬，十一月大雪。
    start = date(year, m + 1, 1)
    end = date(year + m // 11, 1 if m == 11 else m + 2, 1)
    opening = solar_bound(start.year, start.month, 30 * m - 75, jd)
    closing = solar_bound(end.year, end.month, 30 * m - 45, jd)
    check(opening[-1] < 0 and 1 < closing[0], True)
    return [opening, closing]


def wang():
    check(gz(jdn(date(1949, 10, 1))), "甲子")
    rows = [(2, 5, "辛未"), (8, 29, "丙申"), (9, 28, "丙寅"),
            (10, 28, "丙申"), (11, 26, "乙丑"), (12, 26, "乙未")]
    for m, d, stem in rows:
        check(gz(julian_jdn(1079, m, d)), stem)
        check(gz(jdn(date(1079, m, d))) == stem, False)
    first = julian_jdn(1079, 11, 26)
    sample = first + 1
    check((sample, gz(sample)), (jdn(date(1079, 12, 3)), "丙寅"))
    check(sample - julian_jdn(1079, 9, 28), 60)
    check([jd - sample for jd in range(julian_jdn(1079, 10, 28),
                                      julian_jdn(1079, 12, 26))
           if gz(jd) == "丙寅"], [0])
    check(gz(first + 20), "乙酉")
    # 许表只取冬至干支，时刻放宽到一整日。另设等间隔，非奉元历气策。
    mean = [[round(19 + extra - k * 365.2422 / 24, 4) for extra in (0, 1)]
            for k in (3, 1)]
    check(mean[0][-1] < 0 and 1 < mean[1][0], True)
    return {"丙寅日JDN": sample, "儒略": "1079-11-27", "格里": "1079-12-03",
            "乙酉距丙寅": 19, "等分的立冬与大雪": mean,
            "视黄经的立冬与大雪": season(1079, sample, 10),
            "朔月": month_of("己未", 11), "节月": month_of("己未", 10)}


def controls():
    result = {}
    for year, pair, month, first, day, offset, stem, jie, target in (
        (1032, "壬申", 8, (9, 8), "庚子", 17, "丁巳", 8, ("己酉", "己酉")),
        (1035, "乙亥", 11, (12, 3), "辛巳", 26, "丁未", 11, ("戊子", "戊子")),
        (1047, "丁亥", 12, (12, 20), "辛丑", 6, "丁未", 11, ("癸丑", "壬子")),
    ):
        check(CYCLE[(year - 4) % 60], pair)
        start = julian_jdn(year, *first)
        check(gz(start), day)
        sample = start + offset
        check((gz(sample), step(day, offset)), (stem, stem))
        check((month_of(pair, month), month_of(pair, jie)), target)
        result[year] = {"日序": offset + 1, "日": stem, "JDN": sample,
                        "朔与节": target, "视黄经两界": season(year, sample, jie)}
    return result


if __name__ == "__main__":
    print(json.dumps({"相邻朔": chronicle(), "元丰二年": wang(),
                      "卷十七条件对照": controls()}, ensure_ascii=False))
