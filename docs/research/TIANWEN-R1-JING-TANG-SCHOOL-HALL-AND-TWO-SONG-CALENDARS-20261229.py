"""绍兴八年立秋及六月、七月朔。python3 FILE [书影目录]
仅复核立秋附近常气及两个月首。见同名报告及附录。
"""
from fractions import Fraction as Q
from itertools import product
from typing import NamedTuple


class Law(NamedTuple):
    name: str
    years: int
    F: int
    Y: int
    P: int
    R: Q
    node: Q
    epoch: int
    rate: Q
    gas: tuple       # 小暑、立秋的朏积、益、后气益
    motion: tuple    # 六月、七月按转表算外查取。朏负、朒正
    printed: Q       # 立秋中积在表内所印的余分
    @property
    def W(self):
        return self.years * self.Y

    @property
    def q(self):
        return Q(self.Y, 24)

    def mean(self, j):
        return self.W - self.W % self.P + j * self.P

    def date(self, t):
        return jdn(1137, 12, 15) + t // self.F - self.W // self.F


TY = Law("统元", 94251591 + 3, 6930, 2531138, 204647, Q("190953.2563"),
         Q("188580.6457"), 0, Q(55, 837), ((371, 310, 247), (928, 181, 112)),
         ((-1164, 636), (-151, -669)), Q("1911.25"))
JY = Law("纪元", 28613460 + 38, 7290, 2662626, 215278, Q("200873.0990"),
         Q("198377.0880"), 15, Q(119, 1811), ((385, 323, 257), (965, 188, 116)),
         ((-1232, 670), (164, 703)), Q("2020.25"))


def jdn(y, m, d):
    a = (14 - m) // 12
    y += 4800 - a
    return d + (153 * (m + 12 * a - 3) + 2) // 5 + 365 * y + y // 4 - 32083


def gz(i):
    return "甲乙丙丁戊己庚辛壬癸"[i % 10] + "子丑寅卯辰巳午未申酉戌亥"[i % 12]


def check(test):
    if not test:
        raise ArithmeticError("校验失败")


def quantize(v, how):
    if how == "原": return v
    if how == "截": return v // 1
    if how == "近": return (v + Q(1, 2)) // 1
    raise ValueError(how)


def trial(law, j, row, modes="原原原原原原", printed=False):
    f, t = law.F, law.mean(j)
    term, elapsed = divmod(t - law.W, law.q)
    if printed and term == 15:
        elapsed = t - law.W - 228 * f - law.printed
    days, part = divmod(elapsed, f)
    turns, rest = divmod(t % law.R, f)
    check((j, term, days, turns + 1) in ((7, 13, 8, 13), (8, 15, 7, 15)))
    # 夏至后朏积增加，至后日率递减。以入气全日加余分求朏。
    acc, gain, following = law.gas[j - 7]
    a, b = [quantize(v * law.rate, modes[0]) for v in (gain, following)]
    diff = a - b
    step = quantize(diff * law.rate, modes[2])
    first = a + quantize(Q(diff, 2), modes[1]) - quantize(Q(step, 2), modes[3])
    solar = acc + sum(first - i * step for i in range(days))
    solar += quantize((first - days * step) * part / f, modes[4])
    base, signed = row
    moon = base + (1 if signed > 0 else -1) * quantize(abs(signed) * rest / f, modes[5])
    fixed = t - solar + moon
    # 春分后任取日出与二分日出的差在零至半日，门限至少 7/12 日、至多 3/4 日。
    r = fixed % f
    if r < Q(7, 12) * f: advance = 0
    elif r >= Q(3, 4) * f: advance = 1
    else: raise ArithmeticError("须进一步求出日分")
    phase = (t % law.node - solar) / f
    return law.date(fixed) + advance, r, solar, moon, advance, phase


def main():
    check(TY.q == 15 * TY.F + 1514 + Q(15, 180))
    check(TY.P == 4 * (7 * TY.F + Q("2651.75")) == 30 * TY.F - 3253)
    check(TY.P - TY.R == TY.F + Q("6763.7437"))
    check(JY.q == 15 * JY.F + Q("1592.75"))
    check(JY.P == 4 * (7 * JY.F + Q("2789.5")))
    check(JY.P - JY.R == JY.F + Q("7114.9010"))
    check(jdn(1138, 7, 31) == 2136924)
    check(TY.W == 238563791133972 and JY.W == 76187043725748)
    total = 0
    for law in (TY, JY):
        f, w = law.F, law.W
        print(law.name, "W", w, "冬至", gz(w // f + law.epoch), w % f, "闰余", w % law.P)
        # 天正冬至定位，比较季节中与月内序日
        check([d for d in range(1, 32) if gz(jdn(1137, 12, d) + 49) ==
               gz(w // f + law.epoch)] == [15])
        for k, expected in [(13, "丁未"), (14, "壬戌"), (15, "丁丑"), (16, "壬辰"), (17, "戊申")]:
            x = w + k * law.q
            check(gz(law.date(x) + 49) == expected == gz(x // f + law.epoch))
        for case, pos in [("累加", 15 * law.q), ("表字", 228 * f + law.printed)]:
            z = w + pos
            seconds = (z % f) * 86400 / f
            check(16 * 3600 <= seconds < 17 * 3600 and law.date(z) == 2136924)
            check(15 * law.q - (228 * f + law.printed) == (10 if law == TY else 1))
            print("  立秋", case, law.date(z), "丁丑 余", z % f, "日内秒", round(float(seconds), 3))
        # 由明载四月朔至七月朔共 89 日。两段中气在各经朔后约七、八日。
        for j, observed in [(7, jdn(1138, 7, 9)), (8, jdn(1138, 8, 8))]:
            t = law.mean(j)
            check(law.date(t) == observed)
            check(6 <= (w + 2 * j * law.q - t) / f < 9)
            print("  经朔", j, gz(t // f + law.epoch), t % f, "入气", (t-w)//law.q,
                  divmod((t-w) % law.q, f), "入转", divmod(t % law.R, f))
            direct = law.motion[j - 7]
            variants = [direct]
            if law == TY:
                variants += [(-1167, 636), (-1164, 633)] if j == 7 else [(151, 669)]
            for row in variants:
                day, rem, s, m, step, crossing = trial(law, j, row)
                check(day == observed and step == j - 7 and 4 < crossing < 8)
                print("    表", row, "气朏", round(float(s), 5), "转修正", round(float(m), 5),
                      "定合", gz(day - step + 49), round(float(rem), 5), "进", step,
                      "注历", gz(day + 49), "入交常日", round(float(crossing), 5))
                rems = []
                for modes in product("原截近", repeat=6):
                    for printed in ([False, True] if j == 8 else [False]):
                        d, r, _, _, plus, phase = trial(law, j, row, modes, printed)
                        check(d == observed and plus == step and 4 < phase < 8)
                        rems.append(r)
                print("    样本", len(rems), "定余范围", *(round(float(x), 5)
                      for x in [min(rems), max(rems)]))
                total += len(rems)
    calendar = [(2136843, "丙辰"), (2136872, "乙酉"), (2136902, "乙卯"),
                (2136932, "乙酉"), (2136961, "甲寅")]
    for d, stem in calendar:
        check(gz(d + 49) == stem)
    check([b[0]-a[0] for a, b in zip(calendar, calendar[1:])] == [29, 30, 30, 29])
    check(jdn(1138, 7, 31) - calendar[2][0] + 1 == 23 and total == 7290)
    print("六月乙卯朔，廿三丁丑立秋，七月乙酉朔。组合", total)


def chart():
    from itertools import combinations
    g, z = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
    seq = [gz(i) for i in range(60)]
    check(1157-20+1 == 1200-63+1 == 1138)
    check([y for y in range(1135, 1141) if gz(y-4) == "戊午"] == [1138])
    new, after = jdn(1138, 7, 9), jdn(1138, 8, 8)
    check([gz(i+49) for i in (new, after)] == ["乙卯", "乙酉"])
    def days(a, b):
        return [i for i in range(a, b) if gz(i+49) == "辛巳"]
    d = jdn(1138, 8, 4)
    check(days(new, after) == [d] == [2136928] and d - new == 26)
    for law in (TY, JY):
        a, b, c = [law.date(law.W+n*law.q) for n in (13,15,17)]
        check(days(a, b) == [] and days(b, c) == [d] and d-b == 4)
        check(after - d == 4)
    def month(m):
        return g[(2*g.index("戊")+m+1) % 10]+z[(m+1) % 12]
    def hour(day):
        return g[(2*g.index(day[0])+2) % 10]+"寅"
    check(month(6) == "己未" and month(7) == "庚申" and hour(gz(d+49)) == "庚寅")
    # 60 values grouped into 30 pairs in sexagenary order.
    sound = "金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"
    element = dict(zip(seq, (e for e in sound for _ in range(2))))
    start = dict(金="巳", 木="亥", 火="寅", 水="申", 土="申")
    def pair(e):
        i = z.index(start[e])
        return start[e]+z[(i+3) % 12]
    def missing(p):
        i = seq.index(p)//10*10
        return z[(i+10) % 12]+z[(i+11) % 12]
    def oppositions(items):
        return [(i,j) for i,j in combinations(range(4),2)
                if (z.index(items[i][1])-z.index(items[j][1]))%12 == 6]
    pillars = ["戊午", "己未", "辛巳", "庚寅"]
    changed = [pillars[0], month(7), *pillars[2:]]
    check("".join(element[p] for p in pillars) == "火火金木")
    check(pair("火") == "寅巳" and pair("土") == "申亥")
    check([p for pos in pair("火") for p in seq if element[p] == "火" and
           p[1] == pos] == ["丙寅", "乙巳"])
    check(not set(pillars) & {"丙寅", "乙巳"})
    check([(i, pair(element[p]).index(p[1])) for i,p in enumerate(pillars)
           if p[1] in pair(element[p])] == [(2,0),(3,1)])
    check(missing("甲辰") == "寅卯" and missing("戊午") == "子丑")
    check(missing("辛巳") == "申酉" and missing("庚寅") == "午未")
    check(not oppositions(pillars) and oppositions(changed) == [(1,3)])
    check(element["甲辰"] == element["丙寅"] == "火")
    print("六月廿七辛巳，月柱候选", month(6), month(7), "日遁", hour("辛巳"))


if __name__ == "__main__":
    import hashlib
    import json
    import sys
    from pathlib import Path
    main()
    chart()
    if len(sys.argv) == 2:
        p = Path(__file__)
        source = json.loads(p.with_name(p.stem+"-evidence.json").read_text(encoding="utf-8"))
        for item in source["files"]:
            data = (Path(sys.argv[1])/item["cache"]).read_bytes()
            check(hashlib.sha256(data).hexdigest() == item["sha256"])
        print("verified", len(source["files"]))
    print("PASS")
