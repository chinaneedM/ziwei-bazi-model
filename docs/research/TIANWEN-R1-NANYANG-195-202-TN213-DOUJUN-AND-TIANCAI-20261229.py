"""Two possible year anchors. Only read positions count. Python 3, no external modules."""
from pathlib import Path
from itertools import product
import hashlib
import json
import sys

Z = "子丑寅卯辰巳午未申酉戌亥"
I = Z.index
N = range(12)
GZ = ["甲乙丙丁戊己庚辛壬癸"[k % 10]+Z[k % 12] for k in range(60)]


def check(value, tag):
    if not value:
        raise ValueError(tag)


def peg(y, m, h):
    return (y - (m - 1) + h) % 12


def printed():
    # Ages transcribed separately. 198R uses the paragraph. 202R gives 32 twice.
    rows = [
        ("195R", "庚申", "甲寅", 55, 3, "子", "子", "午午子子"),
        ("195L", "乙卯", "乙未", 41, 3, "丑", "午", "丑寅巳午"),
        ("196R", "壬子", "丙申", 45, 12, "戌", "未", "丑亥酉未"),
        ("196L", "乙卯", "己未", 65, 2, "子", None, "寅寅午午"),
        ("197R", "癸丑", "丙辰", 64, 9, "戌", None, "巳卯申午"),
        ("197L", "辛未", "甲辰", 34, 2, "寅", "巳", "午申卯巳"),
        ("198R", "庚申", "?寅", 43, 9, "午", "子", "子午午子"),
        ("198L", "甲辰", "戊午", 75, 9, "寅", "子", "申戌戌子"),
        ("199R", "甲辰", "庚辰", 37, 9, "酉", "巳", "申巳申巳"),
        ("199L", "己酉", "己未", 71, 3, "辰", "酉", "未亥巳酉"),
        ("200R", "己酉", "戊申", 60, 3, "辰", "戌", "未亥午戌"),
        ("200L", "庚戌", "乙丑", 76, 3, "辰", "卯", "申子亥卯"),
        ("201R", "癸丑", "戊午", 66, 3, "辰", "申", "亥卯辰申"),
        ("201L", "辛巳", "乙巳", 25, 4, "寅", None, "寅辰寅辰"),
        ("202R", "丁卯", "己亥", 32, 8, "卯", "未", "申亥辰未"),
        ("202L", "甲午", "己酉", 76, 5, "辰", None, "寅午巳酉"),
    ]
    hits = [0]*4
    conflicts = []
    for tag, b, y, age, m, hour, obs, ref in rows:
        # Keep the printed date even when age-derived year disagrees.
        implied = GZ[(GZ.index(b)+age-1) % 60]
        if not implied.endswith(y.lstrip("?")):
            conflicts.append((tag, age, y, implied))
        h = I(hour)
        result = "".join(Z[peg(I(s[-1]), m, step)] for s in (b, y) for step in (0, h))
        check(result == ref, (tag, result))
        if obs:
            for j, trial in enumerate(result):
                hits[j] += trial == obs
            check((I(obs)+m-1-h) % 12 == I(y[-1]), tag)
        print(tag, obs or "?", result)
    check(conflicts == [("202R", 32, "己亥", "戊戌")], conflicts)
    print("age conflicts", conflicts)
    check(hits == [1, 1, 1, 12], hits)
    print("four methods", hits)
    # Test all affine rules, even those adding a term for the birth-year branch.
    points = [(I(b[-1]), I(y[-1]), m-1, I(h), I(d)) for _, b, y, _, m, h, d, _ in rows if d]
    def fit(records):
        b0, y0, m0, h0, d0 = records[0]
        for a, b, c, e in product(N, repeat=4):
            k = (d0-a*b0-b*y0-c*m0-e*h0) % 12
            if all((a*v+b*w+c*q+e*r+k-d) % 12 == 0 for v, w, q, r, d in records):
                yield a, b, c, e, k
    check(list(fit(points)) == [(0, 1, 11, 1, 0)], "affine")
    for i in range(len(points)):
        check(list(fit(points[:i]+points[i+1:])) == [(0, 1, 11, 1, 0)], i)
    print("affine fits", list(fit(points)))
    print("leave one out", [len(list(fit(points[:i]+points[i+1:]))) for i in range(len(points))])
    # Month coefficient -1 and start fixed.
    check([k for k in N if all(Z[peg(I(y[-1]), m, k*I(h))] == d
                               for _, _, y, _, m, h, d, _ in rows if d)] == [1], "step")


def manuscript():
    # Paper-grid transcriptions. The hour for 59/61 is an inference.
    # Year, m, h, life, Doujun, wealth, longevity, xing/yao, shang/shi.
    rows = [
        (42, "丑", 8, "辰", "巳", "戌", None, None, "寅申", None),
        (44, "申", 11, "丑", "亥", "亥", "未", "酉", "未亥", None),
        (59, "丑", 6, "亥", "申", "申", "酉", "酉", "寅午", "丑卯"),
        (60, "未", 10, "酉", "寅", "戌", "酉", "酉", "午戌", "未酉"),
        (61, "戌", 11, "亥", "丑", "子", "亥", "酉", "未亥", "午申"),
    ]
    anchors = []
    for tag, year, m, hour, life, mark, wealth, longlife, xy, ss in rows:
        y, h, a, d = map(I, (year, hour, life, mark))
        check((1+m-h) % 12 == a, tag)
        check((peg(y, m, h) == d) == (tag in (42, 44)), tag)
        check((peg(y, m, 0) == d) == (tag >= 59), tag)
        months = [j for j in range(1, 13) if Z[(8+j) % 12]+Z[j % 12] == xy]
        check(months == ([] if tag == 42 else [m]), tag)
        if ss:
            check(Z[(a+5) % 12]+Z[(a-5) % 12] == ss, tag)
        anchor = (d+a-2) % 12
        check(peg(anchor, m, h) == d, tag)
        if tag >= 59:
            anchors.append(Z[anchor])
        print(tag, "逆止/全式/所需起支", Z[peg(y, m, 0)], Z[peg(y, m, h)], Z[anchor])
        if not wealth:
            continue
        f, t = I(wealth), I(longlife)
        check((f-y) % 12 == a, tag)
        hours = [r for r in N if (1+m-r+y) % 12 == f and (1+m+r+y) % 12 == t]
        check(hours == ([h] if tag in (44, 61) else []), tag)
        diff = (d+f-2*y) % 12
        check(diff == {44: 2, 59: 3, 60: 5, 61: 3}[tag], tag)
        if tag >= 59:
            check((f-d) % 12 in (1, 11), tag)
            for sign, turn in product((1, -1), N):
                u, v = [(sign*j+turn) % 12 for j in (d, f)]
                check(not any((u+v-2*r) % 12 == 2 for r in N), tag)
    check("".join(anchors) == "寅戌亥", anchors)
    check([Z[r] for r in N if peg(r, 11, I("戌")) == 0] == ["子"], "61 alternate")
    for y, m0, h in product(N, repeat=3):
        m = m0 + 1
        a, s = (1+m-h) % 12, (1+m+h) % 12
        d, f, t = peg(y, m, h), (a+y) % 12, (s+y) % 12
        check((d+f-2*y) % 12 == 2 and (d+a-2) % 12 == y, "shared year")
        check((f == t) == (h in (0, 6)), "coincidence")


if __name__ == "__main__":
    printed()
    manuscript()
    if len(sys.argv) == 2:
        p = Path(__file__)
        source = json.loads(p.with_name(p.stem+"-evidence.json").read_text(encoding="utf-8"))
        for item in source["files"]:
            data = (Path(sys.argv[1])/item["cache"]).read_bytes()
            check(hashlib.sha256(data).hexdigest() == item["sha256"], item["cache"])
        print("verified", len(source["files"]))
    print("PASS")
