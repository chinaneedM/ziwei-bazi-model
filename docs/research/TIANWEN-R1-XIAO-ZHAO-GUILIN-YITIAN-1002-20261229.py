"""A test of a historical attribution and the calendrical assumptions it needs.
No chart engine, network or external modules. Optional pinned table is read only.
"""
import hashlib
import json
import sys
from itertools import accumulate, product
from pathlib import Path

G, Z = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
CYCLE = tuple(G[i % 10] + Z[i % 12] for i in range(60))
DAY = 10100 * 36
YEAR = 368897 * 10 * 36
# Month 5, 6, 7 starts and two terms. Day 1 = Julian Jan 1.
ROWS = {1002: (165, 194, 223, 183, 214),
        1062: (161, 190, 220, 183, 213),
        1122: (157, 187, 216, 182, 212)}
REF = [0, 16, 31, 46, 61, 77, 92, 107, 122, 137, 153, 168,
       183, 198, 214, 229, 244, 259, 274, 290, 305, 320, 335, 351]


def check(x, expected):
    if x != expected:
        raise ValueError((x, expected))
    return x


def cyc(a, b):
    return (CYCLE.index(b) - CYCLE.index(a)) % 60


def jd(y, d):
    return 1721423 + (y-1)*365 + (y-1)//4 + d


def name(y, d):
    return CYCLE[(jd(y, d) + 49) % 60]


def relative_dates():
    # Do not assume a modern first day of month six. Allow one intervening leap.
    length = check(cyc("丙申", "甲午"), 58)
    possible = [t for n in (2, 3) for t in product((29, 30), repeat=n)
                if sum(t) % 60 == length]
    check(possible, [(29, 29)])
    first = check(CYCLE[(CYCLE.index("丙申") + possible[0][0]) % 60], "乙丑")
    nums = {a: 1 + cyc(first, a) for a in "丁卯 甲申 乙酉 丙戌 己酉".split()}
    check(list(nums.values()), [3, 20, 21, 22, 45])
    check(cyc("己酉", "甲午"), 45)
    check(cyc("乙酉", "甲午"), 9)
    check(1 + cyc("壬辰", "壬寅"), 11)
    check(name(1002, 194), first)
    return nums


def seasons(rem):
    # All arithmetic in 1/(10100*36) day. Winter solstice preceding year 1002.
    base = (716497 + 1) * YEAR % (60 * DAY)
    check(divmod(base, DAY), (32, 7860*36))
    check(name(1002, -15), CYCLE[32])
    step = 15*DAY + rem*36 + 3
    instants = [base + i*step for i in range(1, 25)]
    days = [-15 + v//DAY - base//DAY for v in instants]
    def unpack(t):
        index, r = divmod(t, DAY)
        return (CYCLE[index % 60], r//36, r % 36)

    autumn = unpack(instants[14])
    winter = unpack(instants[-1])
    check(unpack(base+YEAR), ("壬寅", 230, 0))
    check([name(1002, d) for d in days], [unpack(t)[0] for t in instants])
    matches = sum(a == b for a, b in zip(days, REF))
    if rem == 2207:
        check(step*24, YEAR)
        check(2*(step-15*DAY), 4414*36+6)
        check(3*(5*DAY+735*36+25), step)
        half = (88+93)*DAY + (2*8899+1 + 2*7485+1)*18
        check(half, 1844485*36)
        check(12*step, half)
        check(autumn, ("乙酉", 566, 9))
        check(winter, ("壬寅", 230, 0))
        check((days[14], days[-1], matches), (214, 351, 24))
        # Even the lower edge of the fourth branch after zi is 3.5 periods away.
        # This tests only the order. It does not license modern clock precision.
        r = instants[14] % DAY
        check(24*r < 7*DAY, True)
        check([3*r // (n*36) for n in (2525, 1520)], [0, 1])
        # Yuan shi 52, year 1000, Xin Mao at 53 ke. A +/- one-ke stress test.
        alt = [divmod((CYCLE.index("辛卯") * DAY + k * 101 * 36
                       + 39 * step) % (60 * DAY), DAY) for k in (52, 54)]
        check(alt, [(21, 428*36 + 9), (21, 630*36 + 9)])
        check(alt[-1][1] * 12 < DAY, True)
    else:
        check(step*24 - YEAR, 24000*36)
        check(autumn, ("丙戌", 5466, 9))
        check((days[14], days[-1], matches), (215, 353, 3))
        check(winter[0], "甲辰")
    return dict(autumn=autumn, winter=winter, matches=matches,
                days=[days[14], days[-1]], drift_fen=(step*24-YEAR)//36)


def candidates():
    check(1066-65+1, 1002)
    check([y for y in range(960, 1127) if (y-4) % 60 == CYCLE.index("壬寅")], list(ROWS))
    # Ren year starts in Ren Yin, Yi day in Bing Zi.
    check([CYCLE[(CYCLE.index("壬寅")+m-1) % 60] for m in (5, 6, 7)],
          ["丙午", "丁未", "戊申"])
    check(CYCLE[(CYCLE.index("丙子")+4) % 60], "庚辰")
    result = {}
    for y, (m5, m6, m7, start, end) in ROWS.items():
        possible = [d for d in range(1, 366 + (y % 4 == 0))
                    if name(y, d) == "乙酉" and (m6 <= d < m7 or start <= d <= end)]
        check(len(possible), 1)
        d = possible[0]
        result[y] = (d, 6 if d >= m6 else 5, d - (m6 if d >= m6 else m5) + 1,
                     "boundary" if d in (start, end) else "inside" if start < d < end else "outside")
    check(result, {1002: (214, 6, 21, "boundary"), 1062: (199, 6, 10, "inside"),
                   1122: (184, 5, 28, "inside")})
    check(jd(1002, 214), 2087252)
    return result


def pinned(path):
    raw = Path(path).read_bytes()
    check(hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest(),
          "71d363e732fed0fff2d018b30cf8a4dcaf6b8536")
    text = raw.decode("utf-8")
    def read(label):
        start = text.index("[", text.index(f"function {label}()"))
        return json.JSONDecoder().raw_decode(text[start:])[0]

    lunar, solar = read("ChineseToGregorian"), read("calendricalSolarTerms")
    for y, row in ROWS.items():
        m, b = lunar[y+105], solar[y+105]
        check((m[0], m[14]), (y, 0))
        terms = list(accumulate([b[0]] + [x+14 for x in b[1:]]))
        check(tuple(m[5:8] + [terms[12], terms[14]]), row)
        if y == 1002:
            check(terms, REF)
            check(m[11], 341)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        pinned(sys.argv[1])
    print(json.dumps({"relative": relative_dates(), "cases": candidates(),
                      "2207": seasons(2207), "3207": seasons(3207)}, ensure_ascii=False))
