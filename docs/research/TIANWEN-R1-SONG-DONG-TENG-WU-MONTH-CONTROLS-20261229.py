"""Three Song cases. Python 3, no network, engines or third-party packages.
Optional argument: the pinned calendarData.js, read as data only. No assertions
are disabled by python -O. All dates in the examples are Julian, before 1582.
"""
import hashlib
import json
import sys
from fractions import Fraction
from itertools import accumulate, product
from pathlib import Path

G, B = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
C = [G[i % 10] + B[i % 12] for i in range(60)]
# year, target month, moons of m, m+1, m+2, jie of m and m+1 (Jan 1 = 1).
# No intervening leap month. 1099 has leap 9 later.
ROWS = {
    "董德元": (1096, 9, (263, 293, 323), (274, 304), "丙子 戊戌 辛酉 丙申", 297),
    "滕康": (1085, 5, (146, 176, 206), (151, 182), "乙丑 壬午 乙丑 壬午", 178),
    "巫伋": (1099, 7, (202, 231, 260), (213, 243), "己卯 壬申 己巳 甲戌", 229),
}
TENTH = {1094: 315, 1095: 304, 1096: 293, 1097: 311}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def jd(y, d):
    return 1721423 + 365 * (y - 1) + (y - 1) // 4 + d


def day(y, d):
    return C[(jd(y, d) + 49) % 60]


def date(y, d):
    for m, length in enumerate([31, 28 + (y % 4 == 0), 31, 30, 31, 30,
                                31, 31, 30, 31, 30, 31], 1):
        if 0 < d <= length:
            return f"{y}-{m:02}-{d:02}"
        d -= length
    raise ValueError("outside Julian year")


def pillar(source, branch_number, is_hour=False):
    # Table 4 starts in 寅 (month 1), table 5 in 子 (hour 0).
    start = G.index(source[0]) % 5
    if is_hour:
        return C[(C.index("甲丙戊庚壬"[start] + "子") + branch_number) % 60]
    return C[(C.index("丙戊庚壬甲"[start] + "寅") + branch_number - 1) % 60]


def compare_table(path):
    raw = Path(path).read_bytes()
    blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    require(blob == "71d363e732fed0fff2d018b30cf8a4dcaf6b8536", "wrong external file")
    s = raw.decode("utf-8")

    def read(name):
        i = s.index("[", s.index(f"function {name}()"))
        return json.JSONDecoder().raw_decode(s[i:])[0]

    lunar, comp = read("ChineseToGregorian"), read("calendricalSolarTerms")
    for y, m, moons, jie, _, _ in ROWS.values():
        a, b = lunar[y + 105], comp[y + 105]
        terms = list(accumulate([b[0]] + [14 + x for x in b[1:]]))
        require(a[0] == y and a[14] not in (m, m + 1), "month labels")
        require(tuple(a[m:m + 3]) == moons and tuple(terms[2*m:2*m+3:2]) == jie, y)
    for y, d in TENTH.items():
        require(lunar[y + 105][10] == d, "tenth month")


def guantian(y, k, step=1):
    # Winter solstice of the preceding civil year is term 0.
    years = 5944808 + (y - 1092) * step
    units = ((years * 4393880) % 721800) * 36 + k * (15 * 12030 * 36 + 2628 * 36 + 12)
    whole, frac = divmod(units, 12030 * 36)
    return [C[whole % 60], *divmod(frac, 36)]


def replay(name, entry):
    y, m, moons, (j, j2), text, expected = entry
    yr, month, target, hour = text.split()
    p, p2, p3 = moons
    require(yr == C[(y-4) % 60] and month == pillar(yr, m), "year/month")
    require(hour == pillar(target, B.index(hour[1]), True), "hour")
    # Independently search the two proposed month intervals. End dates
    # (start of the next month) are excluded. Jie-day cases require a time.
    candidates = [d for d in range(p, p2) if day(y, d) == target]
    by_jie = [d for d in range(j+1, j2) if day(y, d) == target]
    require(all(day(y,d) != target for d in [j, j2]), "unresolved jie-day case")
    require(by_jie == [expected], "jie dates")
    d = by_jie[0]
    require(candidates == ([d] if name == "巫伋" else []), "moon dates")
    i = int(d >= p2)
    left, right = moons[i:i+2]
    require(left < d < right, "civil month")
    # Perturb the enclosing moons and jie independently. Count label stability,
    # not probability. Moving the moon with a fixed ordinal also moves the day.
    fixed = moving = still_target = admissible = 0
    for a,b,c,e in product(range(-1, 2), repeat=4):
        l, r, u, v = left+a, right+b, j+c, j2+e
        fixed += l < d < r and u < d < v
        if r-l in (29, 30) and v-u in (30, 31):
            admissible += 1
            moving += l < d+a < r and u < d+a < v
            still_target += day(y, d+a) == target
    require((fixed, admissible, moving, still_target) == (81,25,25,10), "perturbation")
    return dict(name=name, pillars=text, julian=date(y,d), jdn=jd(y,d),
                civil=[m+i,d-left+1,pillar(yr,m+i)], jie=[m,month],
                moons=[(date(y,t),day(y,t)) for t in moons],
                jie_bounds=[(date(y,t),day(y,t)) for t in (j,j2)],
                hits=[candidates, by_jie], sensitivity=[fixed,admissible,moving,still_target])


def main():
    if len(sys.argv) == 2:
        compare_table(sys.argv[1])
    elif len(sys.argv) != 1:
        raise SystemExit("usage: python3 <script> [calendarData.js]")
    cases = [replay(k, v) for k, v in ROWS.items()]
    years = [[y,C[(y-4)%60],1148-y+1,date(y,p+4),day(y,p+4)] for y,p in TENTH.items()]
    require([r[4] for r in years] == ["癸酉","丁卯","辛酉","乙酉"], "age rivals")
    require(1148-53+1 == 1096 and 1132-48+1 == 1085, "nominal age")
    require([(y-1096-1,y-1096,y-1096+1) for y in (1148,1155)] ==
            [(51,52,53),(58,59,60)], "events before tenth month")
    require((C.index("乙未")-C.index("辛酉")) % 60 == 34, "1096 day interval")
    require([length+9-34 for length in [29,30]] == [4,5], "day without added 朔")
    require((C.index("庚子")-C.index("壬寅")) % 60 == 58, "1099 month lengths")
    require(24*(15*12030*36+2628*36+12) == 36*4393880, "qi invariant")
    gt = [[y,k,guantian(y,k),guantian(y,k,2)] for y,k in
          [(1096,0),(1096,19),(1096,21),(1096,24),(1099,0),(1099,15),(1099,17)]]
    require([r[2][0] for r in gt] == ["己酉","戊戌","戊辰","甲寅","甲子","癸丑","癸未"], "qi")
    for i,k in [(0,1),(2,5)]:
        require([r[2][0] for r in gt[k:k+2]] == [b[1] for b in cases[i]["jie_bounds"]], "crosscheck")
    require(C[(C.index("辛亥")+194)%60] == "乙丑" and
            C[(C.index("辛亥")+365)%60] == "丙辰", "1085 solstices")
    require(Fraction(365*11,24)+2 < 194 and 195 < Fraction(365*13,24)-1,
            "1085 stress test, not a Fengyuan reconstruction")
    for a,b in [("卯","申"),("巳","戌"),("丑","午")]:
        require((B.index(b)-B.index(a))%12 == 5 and
                (B.index(a)-B.index(b))%12 == 7, "directions")
    require("申戌" not in C and "午壬" not in C, "unrepaired readings")
    print(json.dumps(dict(cases=cases, age_rivals=years, guantian=gt), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
