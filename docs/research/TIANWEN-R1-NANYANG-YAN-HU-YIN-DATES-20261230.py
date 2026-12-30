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


def test(ok, msg):
    if not ok:
        raise ValueError(msg)


def cycle(year):
    return GZ[(year-4) % 60]


def pos(*v):
    return "".join(B[i % 12] for i in v)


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


def positions(m, h):
    return pos(m+1-h, m+1+h, m+3, 11-m, 10-h, 4+h, 11+h, 11-h)


def limits(c, age):
    a = B.index(c["fields"][0])
    y = B.index(c["birth"][0][1])
    # One conditional model: yang males, adjacent palace, start at bureau number.
    return pos(a+1+(age-c["n"])//10, 10-3*y+age-1, y+age-1)


def verify(obj):
    tree = ast.parse((P.parents[2]/"src/fortune_training/ziwei_chart/registries.py").read_text())
    elems = next(ast.literal_eval(a.value) for a in tree.body if isinstance(a, ast.Assign)
                 and getattr(a.targets[0], "id", None) == "NAYIN_PAIRS")
    test(len(elems) == 30, "pair count")
    for page, data in obj["selected_cells"].items():
        n = {"A084L": 4, "A086L": 5, "A086R": 6}[page]
        for place, days in data.items():
            test([d for d in range(1, 31) if purple(n, d) == place] == days, (page, place))
    gap_sets = []
    for key, c in obj["charts"].items():
        year, m, d, h = c["birth"]
        n, z = c["n"], c["major"][0]
        pairs = [(i, B[j]) for i, j in product(range(1, 13), range(12)) if positions(i, j) == c["fields"]]
        test(pairs == [(m, h)], pairs)
        palace, calculated = bureau(year, c["fields"][0], elems)
        test(n == calculated and ring(z) == c["major"], key)
        possible = [k for k in range(1, 31) if purple(n, k) == z]
        test(possible == {"A236L":[22], "A242R":[3,15,19,27], "A229L":[12,17,27]}[key], possible)
        codes = [b for b in range(2, 7) if purple(b, d) == z]
        test(codes == ([4] if key == "A236L" else []), (key, codes))
        if key == "A236L":
            test(purple(n, c["other_day"]) == "午", "alternate label")
        else:
            gap_sets.append({p-d for p in possible})
            test(purple(n, d) == "亥", (key, d))
        if "side" in c:
            end, age, _, _ = c["side"]
            test(GZ[(GZ.index(year)+age-1) % 60] == end, end)
            test(limits(c, age) == c["limits"], (key, limits(c, age)))
        print(key, year, pairs, palace, n, d, purple(n, d), z, possible, codes)
    test(not set.intersection(*gap_sets), gap_sets)
    # The two different printed positions cannot follow a common transformation of 亥 alone.
    test(len({obj["charts"][k]["major"][0] for k in ["A229L","A242R"]}) == 2, "one mapping")
    y = obj["charts"]["A236L"]
    test([limits(y, a) for a in (84, 86, 88)] == ["寅酉亥","寅亥丑","寅丑卯"], "age contrast")
    print("unwrapped shifts", gap_sets, "limits", [limits(y, a) for a in (84, 86, 88)])


def calendar(f, obj):
    raw = f.read_bytes()
    test(sha256(raw).hexdigest() == "e8ca2676bc3ade543d8ba6f9f4de255b6a54c55134bbe172e474e60e34f67ee1", "table")
    s = raw.decode()

    def get(name):
        start = s.index("[", s.index("function "+name+"()"))
        return json.loads(s[start:s.index("];}", start)+1])

    months = get("ChineseToGregorian")
    for rec, key, expected in [("T,K", "A236L", 1480), ("H", "A242R", 1512)]:
        exam, age, m, d = obj["records"][rec]
        birth = exam+1-age
        test(birth == expected and [cycle(birth), m, d] == obj["charts"][key]["birth"][:3], key)
        test(months[birth+105][0] == birth, birth)
    test(months[1512+105][14] == 5 and months[1512+105][10]-months[1512+105][9] == 29, "Hu")
    test(positions(10, 2)[:4] == "酉丑丑丑", "increment m")
    test(months[1480+105][14] == 0, "Yan")
    s = obj["records"]["S"]
    q = months[s["year"]+105]
    last, age, m, d = obj["charts"]["A236L"]["side"]
    test(q[0] == 1480+age-1 == 1563 and cycle(q[0]) == last and not q[14], "year")
    ref = q[m]+d-1
    result = []
    for month, start, event in s["events"]:
        delta = (GZ.index(event)-GZ.index(start)) % 60
        test(0 <= delta < q[month+1]-q[month], "lunar day")
        result.append([month, delta+1, q[month]+delta-ref])
    test(result == [[8, 10, 90], [9, 13, 122]], result)
    test(q[9]-q[8] == (GZ.index("丙子")-GZ.index("丁未")) % 60, "consecutive months")
    print("month, day, days after chart date", result)


def main():
    p = ArgumentParser()
    p.add_argument("table", type=Path)
    p.add_argument("--dir", type=Path, help="optional directory containing A236.jpg, S.pdf etc.")
    args = p.parse_args()
    obj = json.loads(P.with_name(P.stem+"-evidence.json").read_bytes())
    verify(obj)
    calendar(args.table, obj)
    if args.dir:
        for k, r in obj["sources"].items():
            raw = (args.dir / k).read_bytes()
            test(len(raw) == r["bytes"] and sha256(raw).hexdigest() == r["sha256"], k)
        print("source digests", len(obj["sources"]))


if __name__ == "__main__":
    main()
