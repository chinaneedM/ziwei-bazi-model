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
LU = "寅卯巳午巳午申酉亥子"
CLOCKS = list(product(range(2), range(1, 11)))


def test(ok, msg):
    if not ok:
        raise ValueError(msg)


def cycle(year):
    return GZ[(year-4) % 60]


def fields(m, h):
    return "".join(B[x % 12] for x in (m+1-h, m+1+h, m+3, 11-m, 10-h, 4+h))


def natal(y, m, h, d, elements):
    places = fields(m, h)
    j = (B.index(places[0])-2) % 12
    stem = (2*T.index(y[0])+2+j) % 10
    pair = T[stem]+places[0]
    n = 2 + "水木金土火".index(elements[GZ.index(pair)//2][1])
    q = (d+n-1)//n
    pad = q*n-d
    ziwei = B[(q+1+(-1)**pad*pad) % 12]
    return places, pair, n, ziwei, LU[T.index(y[0])]


def small(year_branch, age):
    # Only the male, one-based rule on A080 is used here.
    return B[(10-3*B.index(year_branch)+age-1) % 12]


def large(ming, age, k, s, direction=1):
    if age < s:
        return None
    return B[(B.index(ming) + direction*(k+(age-s)//10)) % 12]


def solutions(ming, ages, target):
    return {(k, s) for k, s in CLOCKS if all(large(ming, a, k, s) == target for a in ages)}


def flow(stem):
    # CNTS-00047996572, image 11; a conditional cross-check, not attributed to A.
    i = B.index(LU[T.index(stem)])
    return B[(i+3) % 12] + B[(11-i) % 12]


def calendar(f):
    raw = f.read_bytes()
    test(sha256(raw).hexdigest() == "e8ca2676bc3ade543d8ba6f9f4de255b6a54c55134bbe172e474e60e34f67ee1", "table")
    s = raw.decode()

    def get(name):
        start = s.index("[", s.index("function "+name+"()"))
        return json.loads(s[start:s.index("];}", start)+1])

    months = get("ChineseToGregorian")
    years = {y: months[y+105][14] for y in range(960, 1645) if cycle(y) == "丙申"}
    test(all(months[y+105][0] == y for y in years), "year shift")
    test([y for y in years if years[y] == 12] == [1536], years)
    a = months[1536+105]
    q = get("calendricalSolarTerms")[1537+105]
    term = q[0]+28+sum(q[1:3])
    test([a[13]-366, a[13]+9-366, term, months[1537+105][1]] == [12, 21, 26, 41], "Julian dates")
    day = lambda d: GZ[(GZ.index("壬子")+d-1) % 60]
    test([day(i) for i in (7, 10, 15)] == ["戊午", "辛酉", "丙寅"], "M")
    print("bing-shen / leap month", years, "Julian Jan 1537", [12, 21, 26])


def verify(obj):
    tree = ast.parse((P.parents[2]/"src/fortune_training/ziwei_chart/registries.py").read_text())
    elems = next(ast.literal_eval(a.value) for a in tree.body if isinstance(a, ast.Assign)
                 and getattr(a.targets[0], "id", None) == "NAYIN_PAIRS")
    test(len(elems) == 30, "pair count")
    obs = obj["A243_L_literal"]
    fixed = "".join(obs[k] for k in ("ming", "body_candidate", "zuo", "you", "chang", "qu"))
    cases = [natal(y, m, 11, 10, elems) for y, m in [("丙申", 12), ("丙申", 1), ("丁酉", 1)]]
    test(cases == [(fixed, "庚寅", 3, "未", "巳"), ("卯丑辰戌亥卯", "辛卯", 3, "未", "巳"),
                   ("卯丑辰戌亥卯", "癸卯", 4, "午", "午")], cases)
    test(cases[0][2:] == (obs["bureau"], obs["ziwei"], obs["lu"]), "anchoring")
    test(fields(1, 3) == "亥巳辰戌未未", "A242L")
    inv = [(m, B[h]) for m, h in product(range(1, 13), range(12)) if fields(m,h)[:2] == fixed[:2]]
    test(inv == [(6, "巳"), (12, "亥")], inv)
    test([(m, h) for m, h in inv if fields(m, B.index(h))[2] == fixed[2]] == [(12, "亥")], "auxiliary")
    print("month, year controls", cases, "M/S inverse", inv)
    test([(cycle(y), y-1536+1, small("申", y-1536+1)) for y in (1558, 1564, 1565)] ==
         [("戊午", 23, "申"), ("甲子", 29, "寅"), ("乙丑", 30, "卯")], "X, D")
    test({str(a):small("申",a) for a in (29,30)} == obs["small_by_age"], "small")
    test(all(large("寅", a, 0, 3) == "辰" for a in (23, 29, 30)), "same decade")
    target = solutions(obs["ming"], [29,30], obs["large"])
    test(target == {(0,s) for s in range(1,10)}, target)
    test(not solutions("卯", [29,30], "辰"), "next month, same year")
    test([s for s in range(1,31) if all(large("寅",a,1,s) == "辰" for a in (29,30))]
         == list(range(11,20)), "neighbor ages")
    # Interpret the three indirect names only as stated in the report.
    targets = {"A196R":"申", "A198L":"辰", "A232R":"酉", "A232L":"申"}
    other = {}
    for c in obj["controls"]:
        other[c["key"]] = solutions(c["ming"], [c["age"]], targets[c["key"]])
    test([len(x) for x in other.values()] == [4,5,3,5], other)
    test(not other["A232R"] & target, "wood controls disagree")
    test([small(b,a) for b,a in [("子",45),("辰",75),("午",44),("午",77)]] ==
         list("午子亥申"), "other small limits")
    print("243L", sorted(target), "other k,s", {k:sorted(v) for k,v in other.items()})
    test([flow(x) for x in "甲乙丙庚癸"] == ["巳酉", "午申", "申午", "亥卯", "卯亥"], "flow")
    test(fields(10,10)[:2] == "丑酉", "243R")
    ages = [a for a in range(1,121) if GZ[(GZ.index("庚寅")+a-1) % 60] == "癸未"]
    test(ages == [54,114] and all(small("寅",a)=="酉" for a in ages), "243R ages")
    print("1558/1564/1565", "23申 29寅 30卯", "243R", ages, flow("癸"))


def main():
    p = ArgumentParser()
    p.add_argument("table", type=Path)
    p.add_argument("--dir", type=Path, help="optional directory containing A243.jpg, M.pdf etc.")
    args = p.parse_args()
    obj = json.loads(P.with_name(P.stem+"-evidence.json").read_bytes())
    verify(obj)
    calendar(args.table)
    if args.dir:
        for k, r in obj["sources"].items():
            raw = (args.dir / (k+(".jpg" if k.startswith("A") else ".pdf"))).read_bytes()
            test(len(raw) == r["bytes"] and sha256(raw).hexdigest() == r["sha256"], k)
        print("source digests", len(obj["sources"]))


if __name__ == "__main__":
    main()
