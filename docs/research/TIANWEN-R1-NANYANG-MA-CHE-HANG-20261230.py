"""Offline tests of specified readings. No personal data or chart service."""
from argparse import ArgumentParser
import ast
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

P = Path(__file__).resolve()
B = "子丑寅卯辰巳午未申酉戌亥"
T = "甲乙丙丁戊己庚辛壬癸"
GZ = tuple(T[i % 10]+B[i % 12] for i in range(60))
CLOCKS = list(product(range(2), range(1, 11)))


def test(ok, msg):
    if not ok:
        raise ValueError(msg)


def cycle(year):
    return GZ[(year-4) % 60]


def pos(*v):
    return "".join(B[i % 12] for i in v)


def composite(m, h, d, swap):
    mm, ss = m+1-h, m+1+h
    left, right = m+3, 11-m
    return (pos(ss, mm) if swap else pos(mm, ss)) + pos(
        left, right, 10-h, 4+h, 11+h, 11-h, 8+m, m, left+d-1, right-d+1)


def bureau(y, ming, elems):
    j = (B.index(ming)-2) % 12
    stem = (2*T.index(y[0])+2+j) % 10
    pair = T[stem]+ming
    return pair, 2 + "水木金土火".index(elems[GZ.index(pair)//2][1])


def purple(n, d):
    q = (d+n-1)//n
    pad = q*n-d
    return pos(q+1+(-1)**pad*pad)


def ring(z):
    a = B.index(z)
    f = 4-a
    return pos(a, a-1, a-3, a-4, a-5, a-8, f, f+1, f+2, f+3, f+4, f+5, f+6, f+10)


def matches(s, r):
    return len(s) == len(r) and all(a == b or b == "?" for a, b in zip(s, r))


def solve(c, marks):
    return [(m, B[h], int(f)) for m, h, f in product(range(1, 13), range(12), (False, True))
            if matches(composite(m, h, c["day"], f), marks)]


def verify(obj):
    tree = ast.parse((P.parents[2]/"src/fortune_training/ziwei_chart/registries.py").read_text())
    elems = next(ast.literal_eval(a.value) for a in tree.body if isinstance(a, ast.Assign)
                 and getattr(a.targets[0], "id", None) == "NAYIN_PAIRS")
    test(len(elems) == 30, "pair count")
    rows = obj["charts"]
    for key, c in rows.items():
        y, m, h, d = (c[k] for k in ("year", "month", "hour", "day"))
        s = c["marks"]
        pair, n = bureau(y, s[0], elems)
        sol = solve(c, s)
        test(sol == [(m, h, int(key == "233R"))], sol)
        test(n == c["bureau"], pair)
        z = c["major"][0]
        test(ring(z) == c["major"], ("pattern", key))
        predicted = purple(n, d)
        test((predicted == z) == (key != "231L"), predicted)
        print(key, sol, pair, n, "expected / print", predicted, z)
        ages = [a for a in range(1, 121) if GZ[(GZ.index(y)+a-1) % 60] == c["last"]]
        age = c.get("prose", c["side"])
        test(len(ages) == 2 and age in ages, ages)
        test(c["limit"][2] == c["last"][1], age)
        direction = -1 if y == "乙酉" else 1
        start = 10-3*B.index(y[1])
        small = pos(start+age-1)
        test(small == c["limit"][1], small)
        big = c["limit"][0]

        def large(a, k, b):
            return pos(B.index(s[0])+direction*(k+(a-b)//10))

        fits = [(k, b) for k, b in CLOCKS if large(age, k, b) == big]
        test(len(fits) == {"225L": 7, "231L": 10, "233R": 10}[key], fits)
        if key == "231L":
            test(pos(start+c["side"]-1) == "申", "50")
            test(solve(c, s[0]+"?"+s[2:]) == sol, "tentative body")
        if key == "233R":
            test(pos(start+c["entry"]-1) == "酉", "54")
            entry = c["entry"]
            reduced = [(k, b) for k, b in fits if large(entry, k, b) == big
                       and large(entry-1, k, b) != big]
            test(reduced == [(1, 4)], reduced)
            test(solve(c, s[:2]+"?"*10) == [(2, "卯", 0), (2, "酉", 1),
                                            (8, "卯", 1), (8, "酉", 0)], "che")
        print("ages", ages, age, small, big, fits)
    for m, h, y, d in ((2, 8, "庚午", 28), (2, 9, "戊午", 24)):
        raw = composite(m, h, d, False)
        pair, n = bureau(y, raw[0], elems)
        print("counterfactual", y, raw, pair, n, purple(n, d))
    c = rows["231L"]
    ds = [d for d in range(1, 31) if composite(6, 10, d, False)[-2:] == c["marks"][-2:]]
    water = [d for d in range(1, 31) if purple(2, d) == "寅"]
    test(ds == [6, 18, 30] and water == [2, 3, 26, 27] and not set(ds)&set(water), (ds, water))
    test([(n, d) for n in range(2, 7) for d in ds if purple(n, d) == "寅"] == [(6, 6)], "hang")
    test(sum(a == b for a, b in zip(ring("辰"), c["major"])) == 0, "hang offsets")


def slopes(obj):
    groups = {"寅午戌": "丑卯", "申子辰": "寅戌", "巳酉丑": "卯戌", "亥卯未": "酉戌"}
    rows = {k: (v["year"], v["hour"], v["fire_bell"]) for k, v in obj["charts"].items()}
    rows.update(obj["controls"])
    for g, base in groups.items():
        sample = [(k, B.index(h), fb) for k, (y, h, fb) in rows.items() if y[1] in g]
        for j in range(2):
            r = [v for v in range(12) if all(pos(B.index(base[j])+h*v) == fb[j] for _, h, fb in sample)]
            test(r == [0], (sample, j, r))
        print(g, sample, "k=0 for each")
    test([v for v in range(12) if v*8 % 12 == 0] == [0, 3, 6, 9], "remove che")
    test([v for v in range(12) if v*9 % 12 == 0] == [0, 4, 8], "remove ma")


def calendar(f):
    raw = f.read_bytes()
    test(sha256(raw).hexdigest() == "e8ca2676bc3ade543d8ba6f9f4de255b6a54c55134bbe172e474e60e34f67ee1", "table")
    s = raw.decode()

    def get(name):
        start = s.index("[", s.index("function "+name+"()"))
        return json.loads(s[start:s.index("];}", start)+1])

    months = get("ChineseToGregorian")
    years = {y: months[y+105][14] for y in range(960, 1645) if cycle(y) == "庚午"}
    test(all(months[y+105][0] == y for y in years), "year shift")
    test(len(years) == 12 and 2 not in years.values(), years)
    test([v for y, v in years.items() if y >= 1368] == [4, 1, 0, 0, 0], years)
    test(months[1450+105][2]-months[1450+105][13] == (GZ.index("丙子")-GZ.index("丙午")) % 60 == 30, "1450")
    test(months[1570+105][3]-months[1570+105][2] == (GZ.index("戊辰")-GZ.index("己亥")) % 60 == 29, "1570")
    for y, d1, d2, gap in [(1510, "丁亥", "丙辰", 29), (1630, "辛亥", "辛巳", 30)]:
        test(months[y+105][3]-months[y+105][2] == (GZ.index(d2)-GZ.index(d1)) % 60 == gap, y)
    print("geng-wu leap months", years)


def main():
    p = ArgumentParser()
    p.add_argument("table", type=Path)
    p.add_argument("--dir", type=Path, help="optional directory containing A243.jpg, M.pdf etc.")
    args = p.parse_args()
    obj = json.loads(P.with_name(P.stem+"-evidence.json").read_bytes())
    verify(obj)
    slopes(obj)
    calendar(args.table)
    if args.dir:
        for k, r in obj["sources"].items():
            raw = (args.dir / k).read_bytes()
            test(len(raw) == r["bytes"] and sha256(raw).hexdigest() == r["sha256"], k)
        print("source digests", len(obj["sources"]))


if __name__ == "__main__":
    main()
