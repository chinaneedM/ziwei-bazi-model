"""Visible, ordered pairs only. R/L are the printed page halves. Python 3."""
from pathlib import Path
from itertools import product, combinations
import hashlib
import json
import sys

Z, G = "子丑寅卯辰巳午未申酉戌亥", "甲乙丙丁戊己庚辛壬癸"
N = range(12)
I = Z.index
A = dict(zip(G, "丑未 子申 亥酉 亥酉 丑未 子申 丑未 午寅 卯巳 卯巳".split()))
C = dict(A, 庚="午寅")
modes = dict(A=A, B=dict(A, 丙="亥戌", 丁="亥戌", 辛="寅午"), C=C, D=dict(A, 辛="寅午"))
fire = ("寅戌", "卯戌", "丑卯", "酉戌")  # branch mod 4
# id, natal, side inscription, hour, fire/bell, Kui/Yue
rows = [
    ("195R","庚申","甲寅","子","寅戌","丑未"),
    ("195L","乙卯","乙未","丑","酉戌","子申"),
    ("196R","壬子","丙申","戌","寅戌","卯巳"),
    ("196L","乙卯","己未","子","酉戌","子申"),
    ("197R","癸丑","丙辰","戌","卯戌","--"),
    ("197L","辛未","甲辰","寅","酉戌","午寅"),
    ("198R","庚申","?寅","午","寅戌","丑未"),
    ("198L","甲辰","戊午","寅","寅戌","丑未"),
    ("199R","甲辰","庚辰","酉","--","丑未"),
    ("199L","己酉","己未","辰","卯戌","子-"),
    ("200R","己酉","戊申","辰","卯戌","子申"),
    ("200L","庚戌","乙丑","辰","丑卯","丑未"),
    ("201R","癸丑","戊午","辰","卯戌","卯巳"),
    ("201L","辛巳","乙巳","寅","卯戌","午寅"),
    ("202R","丁卯","己亥","卯","酉戌","亥酉"),
    ("202L","甲午","己酉","辰","丑卯","丑未"),
]


def check(result, label):
    if not result:
        raise ValueError(label)


def rank(records):
    return {m: sum(rule[g] == ky for g, ky in records) for m, rule in modes.items()}


def match(records):
    return [m for m, n in rank(records).items() if n == len(records)]


def move(pair, h, a, b):
    return "".join(Z[(I(z)+h*k) % 12] for z, k in zip(pair, (a, b)))


def entry(z):
    return fire[I(z) % 4]


def run():
    targets = [s for s in combinations(G, 3)
               if len({tuple(rule[g] for g in s) for rule in modes.values()}) == 4]
    check(targets == [tuple("丙庚辛"), tuple("丁庚辛")], targets)
    for s in combinations(G, 2):
        check(len({tuple(rule[g] for g in s) for rule in modes.values()}) < 4, s)
    ky = [r for r in rows if "-" not in r[5]]
    secure = [r for r in ky if r[0] != "198R"]
    nt = [(r[1][0], r[5]) for r in secure]
    vt = [("丙","亥酉"), ("丁","亥酉"), ("庚","午寅"), ("辛","午寅")]
    print("NY", rank(nt), "TN", rank(vt))
    check(len(ky) == 14 and all(A[r[1][0]] == r[5] for r in ky), "pairs")
    check(match(nt) == ["A"] and match(vt) == ["C"], "two selections")
    check(sum(A[r[2][0]] == r[5] for r in secure) == 5, "side stem")
    check(match([(r[1][0], r[5]) for r in rows if r[0] in ("200L","201L","202R")]) == ["A"], "3")
    check(match(vt[1:]) == match(vt[:1]+vt[2:]) == ["C"], "3 variants")

    fb = [r for r in rows if "-" not in r[4]]
    check(len(fb) == 15 and sum(r[3] != "子" for r in fb) == 13, "coverage")
    check(sum(entry(r[2][1]) == r[4] for r in fb) == 5, "side branch")

    def slopes(rs):
        return [(a, b) for a, b in product(N, repeat=2)
                if all(move(entry(x[1]), I(h), a, b) == v for _, x, _, h, v, _ in rs)]

    check(slopes(fb) == slopes([r for r in fb if r[0] != "195L"]) == [(0, 0)], "global")
    for j, avail in enumerate(((0, 6), (0, 6), (0, 3, 6, 9), (0,))):
        part = [r for r in fb if I(r[1][1]) % 4 == j]
        check(slopes(part) == list(product(avail, repeat=2)), j)
    for rs in (fb, [r for r in fb if r[3] != "子"]):
        for variant in (0, 1):
            fit = []
            for tag, x, _, h, v, _ in rs:
                s = (-1)**(G.index(x[0]) % 2)
                origin = "寅戌" if variant and I(x[1]) % 4 == 3 else entry(x[1])
                if move(origin, I(h), s, -s) == v:
                    fit.append(tag)
            print("sex + stem, variant", variant, fit)
    r = rows[13]
    check(r[0] == "201L", r)
    options = [move(entry("巳")[::d], I(r[3]), k, k) for d, k in product((1, -1), (0, 1))]
    check(options == ["卯戌","巳子","戌卯","子巳"] and r[4] == options[0], options)

    for z, v in (("丑","卯戌"), ("卯","酉戌"), ("丑","卯戌")):
        check(entry(z) == v, z)
    obs = "卯戌"
    check(entry("申") != obs, "44")
    for h, a, b, turn, sense in product(N, (-1, 1), (-1, 1), N, (-1, 1)):
        moved = move(entry("申"), h, a, b)
        reading = "".join(Z[(turn+sense*I(z)) % 12] for z in obs)
        check(moved not in (reading, reading[::-1]), "44 parity")


if __name__ == "__main__":
    run()
    if len(sys.argv) == 2:
        p = Path(__file__)
        source = json.loads(p.with_name(p.stem+"-evidence.json").read_text(encoding="utf-8"))
        for item in source["files"]:
            data = (Path(sys.argv[1])/item["cache"]).read_bytes()
            check(hashlib.sha256(data).hexdigest() == item["sha256"], item["cache"])
        print("verified", len(source["files"]))
    print("PASS")
