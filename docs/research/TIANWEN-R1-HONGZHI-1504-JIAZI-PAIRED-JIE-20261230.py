"""Research only. Python 3.12, pyswisseph 2.10.3.2, fixed calendarData.js.
Read the pinned data as text. Never import or execute code from that file.
"""
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import sys

import swisseph as swe

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import research_ming_datong_multi_year_leap_validation_r1 as ming

DATA = "e8ca2676bc3ade543d8ba6f9f4de255b6a54c55134bbe172e474e60e34f67ee1"
NAMES = ["甲乙丙丁戊己庚辛壬癸"[i % 10] + "子丑寅卯辰巳午未申酉戌亥"[i % 12]
         for i in range(60)]


def check(value, label):
    if not value:
        raise ValueError(label)


def read_rows(path):
    raw = Path(path).read_bytes()
    check(hashlib.sha256(raw).hexdigest() == DATA, "wrong calendarData.js")
    src = raw.decode("utf-8")

    def table(name):
        i = src.index("[", src.index("function " + name + "()"))
        return json.loads(src[i:src.index("];}", i) + 1])

    moon, qi = table("ChineseToGregorian"), table("calendricalSolarTerms")
    check("function calendricalSolarTerms_ystart() {return -105;}" in src, "start")
    rows = {}
    for year in range(960, 1612):
        l, q = moon[year+105], qi[year+105]
        check(l[0] == year and len(l) == 16 and len(q) == 24, year)
        terms = [q[0]]
        for step in q[1:]:
            terms.append(terms[-1] + 14 + step)
        # Both dates refer to ordinary months. A leap first month interrupts them.
        if l[14] == 1:
            continue
        check(l[2] - l[1] in (29, 30), year)
        rows[year] = (l[1], l[2], terms[2], terms[4], l[14])
    return rows


def datong(year):
    # Unwrap cycles before subtracting days. One day = 10,000 fen.
    winter = ((year-1384)*3652425 + 550375) % 600000
    step = Fraction(3652425, 24)
    return winter, (winter+3*step)//10000, (winter+5*step)//10000


def verify_ming(rows):
    ctx = ming.d1._load(ming.ROOT)
    for year in (1384, 1444, 1485, 1504, 1523, 1564):
        p, b, l, j, leap = rows[year]
        w, spring, insects = datong(year)
        check(ming._source_context(ctx, year)["winter"] == w, "epoch")
        for profile in ming.d1.PROFILES:
            result = ming._month_sequence(ctx, year, profile)
            k = result["civil_year_start_k"]
            a, z = [ming._new_moon(ctx, year, i, profile)["day"] for i in (k, k+1)]
            check(result["leap_months"] == ([leap] if leap else []), "leap")
            check((z-a, (spring-a)%60, (insects-z)%60) == (b-p, l-p, j-b),
                  (year, profile))
            if year == 1504:
                check([NAMES[x%60] for x in (a, spring, z, z+4, insects)] ==
                      ["癸亥", "癸酉", "癸巳", "丁酉", "甲辰"], profile)
    check(datong(1504) == (241375, 69, 100), "unwrapped day indices")
    check(len(ming.d1.PROFILES) == 4, "profile count")


def modern_days():
    # Keep the two historical month starts fixed. Uniform UT + 8h test only.
    start = swe.julday(1504, 1, 1, 0, swe.JUL_CAL)
    terms = []
    for lon in (315, 345):
        t = swe.solcross_ut(lon, start, swe.FLG_MOSEPH)
        p, flags = swe.calc_ut(t, swe.SUN, swe.FLG_MOSEPH)
        check(flags & swe.FLG_MOSEPH and abs(p[0]-lon) < 1e-6, "solar longitude")
        terms.append(int(t + 8/24 - start) + 1)
    return terms


def ages(p, b, l, j):
    birth = b + 4
    check(p <= l < birth < j, "birth outside interval")
    days = (j-birth+1, birth-l+1)
    return days, tuple((n+1)//3 for n in days)


def main(path):
    rows = read_rows(path)
    jiazi = [y for y in rows if (y-4)%60 == 0]
    check(jiazi == list(range(964, 1612, 60)), "11 eligible years")
    matched = [y for y, (p,b,l,j,_) in rows.items() if (l-p, j-b) == (10,11)]
    big = [y for y in matched if rows[y][1]-rows[y][0] == 30]
    check(len(rows) == 638 and len(matched) == 14, "relaxed")
    check(big == [1064, 1132, 1170, 1227, 1322, 1504], "large months")
    for i, delta in ((0, 10), (1, 11)):
        check([y for y in jiazi if rows[y][i+2]-rows[y][i] == delta] == [1504],
              "each alone already singles out 1504")
    check([y for y in matched if y >= 1368] == [1485, 1504, 1523], "Ming controls")
    check(rows[1504] == (17,47,27,58,4), "1504")
    verify_ming(rows)
    check(ages(*rows[1504][:4]) == ((8,25),(3,8)), "historical")
    for y in (1485, 1523):
        check(ages(*rows[y][:4]) == ((8,24),(3,8)), "same ages")
    modern = modern_days()
    check(modern == [26,56] and ages(17,47,*modern) == ((6,26),(2,9)), "mixed")
    print("PASS", {"eligible":len(rows), "jiazi":jiazi, "pair":matched,
                   "big":big, "joint":sorted(set(jiazi)&set(matched)),
                   "datong_checks":6*len(ming.d1.PROFILES), "modern":modern})


if __name__ == "__main__":
    main(sys.argv[1])
