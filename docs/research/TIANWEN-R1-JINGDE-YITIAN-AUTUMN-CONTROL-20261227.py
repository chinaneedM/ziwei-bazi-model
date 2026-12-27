"""景德四年立秋的条件复算。原文、历日锚和模型边界见同名说明，仅用标准库。"""
import json
from datetime import date
from math import floor, radians, sin

G, Z = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
CYCLE = tuple(G[i % 10] + Z[i % 12] for i in range(60))
TERMS = "冬至 小寒 大寒 立春 雨水 惊蛰 春分 清明 谷雨 立夏 小满 芒种 夏至 小暑 大暑 立秋 处暑 白露 秋分 寒露 霜降 立冬 小雪 大雪".split()
BASE, SEC = 10100, 36  # 宗法、秒母。本文“秒”是小余的三十六分之一。
DAY = BASE * SEC
YEAR = 368897 * 10
LUNATION = 298259
J2000 = 2451545


def check(got, want):
    if got != want:
        raise ValueError(f"复算不合，实得 {got!r}，预期 {want!r}")


def stamp(ticks):
    day, residue = divmod(ticks, DAY)
    return (CYCLE[day % 60], *divmod(residue, SEC))


def winter(year):
    return (716497 + year - 1001) * YEAR


def terms(w, q):
    # 两种余数仅在气策处互换，不用气策倒改岁周。
    step = 15 * DAY + q * SEC + 3
    return {name: w * SEC + i * step for i, name in enumerate(TERMS)}


def moon_anchor(w):
    # 闰五月使天正十一月至六月相距八个朔距。这里只定位六十日周期。
    check(4 * (7 * DAY + 3864 * SEC + 27), LUNATION * SEC)
    check(30 * BASE - 4741, LUNATION)
    check(w % LUNATION, 235565)
    first = w - w % LUNATION
    check(stamp(first * SEC), ("己亥", 6845, 0))
    mean = (first + 8 * LUNATION) * SEC
    check(stamp(mean), ("乙未", 9317, 0))
    start = mean // DAY * DAY  # 乙未朔另由史料给定，非从经朔判定
    check(stamp(start + 30 * DAY), ("乙丑", 0, 0))
    return start


def flight(start, size):
    candidates = {}
    for n in range(1, size + 1):
        day = stamp(start + (n - 1) * DAY)[0]
        hour0 = 2 * G.index(day[0])
        yin = G[(hour0 + Z.index("寅")) % 10] + "寅"
        lu = "寅卯巳午巳午申酉亥子"[(hour0 + Z.index("午")) % 10]
        if day[1] in "辰戌丑未" and yin == "庚寅" and lu == "寅":
            candidates[n] = day
    check(candidates, {7: "辛丑", 22: "丙辰"})
    return candidates


def monthly_control(start, times):
    # 按丁年寅起壬，按节和按民用月序分开。闰五月不另占一支。
    stems = "丙戊庚壬甲"
    base = G.index(stems[G.index("丁") % 5])
    labels = [G[(base + i) % 10] + Z[(i + 2) % 12] for i in (5, 6)]
    check(labels, ["丁未", "戊申"])
    check(times["小暑"] < start < times["立秋"] < start + 20 * DAY, True)
    check(start + 30 * DAY < times["白露"], True)
    for size in (29, 30):
        pool = flight(start, size)
        pre, post = [], []
        for n in pool:
            lo = start + (n - 1) * DAY
            if lo + DAY <= times["立秋"]:
                pre.append(n)
            elif lo >= times["立秋"]:
                post.append(n)
            else:
                raise ValueError("候选恰在交节日内，需另判时刻")
        check((pre, post), ([7], [22]))
        check([n for n in pre if pool[n][1] == "辰"], [])
        check([n for n in pool if pool[n][1] == "辰"], [22])
    return {"按节且丁未": pre, "再限辰日": [], "民用六月套丁未且限辰日": [22]}


def ancient():
    check(YEAR, 365 * BASE + 2470)
    check(YEAR % (60 * BASE), 52970)
    w = winter(1007)
    check(w, 2643158071910)
    check(stamp(w * SEC), ("癸亥", 10, 0))
    check(stamp(winter(1008) * SEC), ("戊辰", 2480, 0))
    check(stamp(terms(winter(1008), 2207)["立秋"])[0], "丙辰")
    start = moon_anchor(w)
    check([stamp(start + i * DAY)[0] for i in (20, 21, 25)], ["乙卯", "丙辰", "庚申"])
    result = {}
    for q in (2207, 3207):
        t = terms(w, q)
        step = t["小寒"] - t["冬至"]
        residuals = (24 * step - YEAR * SEC,
                     2 * (step - 15 * DAY) - (4414 * SEC + 6),
                     step - 3 * (5 * DAY + 735 * SEC + 25))
        check(residuals, (0, 0, 0) if q == 2207 else (24000 * SEC, 2000 * SEC, 1000 * SEC))
        seq = [(t[k] - start) // DAY for k in ("小暑", "大暑", "立秋", "处暑", "白露")]
        check(seq, [-15, 1, 16, 31, 46] if q == 2207 else [-13, 2, 17, 33, 48])
        check(stamp(t["立秋"]), ("辛亥", 2816, 9) if q == 2207 else ("壬子", 7716, 9))
        result[q] = {"立秋六月日序": seq[2] + 1, "干支小余秒": stamp(t["立秋"]),
                     "按月再筛": monthly_control(start, t)}
    return result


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
    check(120 < longitude(lo) < target < longitude(hi) < 150, True)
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


def modern():
    check(gz(jdn(date(1949, 10, 1))), "甲子")
    aug = jdn(date(1007, 8, 1))
    # 逐列核表中 05-19、闰 06-18、07-17、08-16 的历制。
    for m, d, expected in ((5, 19, "丙申"), (6, 18, "丙寅"), (7, 17, "乙未"), (8, 16, "乙丑")):
        check(gz(julian_jdn(1007, m, d)), expected)
        check(gz(jdn(date(1007, m, d))) == expected, False)
    june = julian_jdn(1007, 7, 17)
    check((june, gz(jdn(date(1007, 7, 17)))), (2089062, "己丑"))
    check(june, jdn(date(1007, 7, 23)))
    check([gz(june + n) for n in (16, 17, 20, 21)], ["辛亥", "壬子", "乙卯", "丙辰"])
    u = (1007 + (8 - 0.5) / 12 - 1000) / 100
    delta = (1574.2 - 556.01 * u + 71.23472 * u**2 + 0.319781 * u**3
             - 0.8503463 * u**4 - 0.005050998 * u**5 + 0.0083572073 * u**6)

    def relative_day(angle, seconds, offset):
        local = crossing(angle, aug) - seconds / 86400 + offset / 24
        return local + 0.5 - june  # 日数从当地日首算，JDN 在正午取整数

    nominal = relative_day(135, delta, 8)
    # 两端有意放宽，测试条件的极值，非历表精度声明。
    early = relative_day(134.5, delta + 1800, 6)
    late = relative_day(135.5, delta - 1800, 9)
    check([floor(v) + 1 for v in (early, nominal, late)], [17, 18, 19])
    check(early < nominal < late < 20, True)
    return {"JD_TT": round(crossing(135, aug), 4), "ΔT秒": round(delta, 1),
            "距乙未日首_日": [round(x, 4) for x in (early, nominal, late)],
            "示例东八时日干支": gz(june + floor(nominal))}


if __name__ == "__main__":
    print(json.dumps({"仪天常气": ancient(), "现代近似对照": modern()}, ensure_ascii=False))
