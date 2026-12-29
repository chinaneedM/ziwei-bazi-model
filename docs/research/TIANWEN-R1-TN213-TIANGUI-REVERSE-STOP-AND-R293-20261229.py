"""TN213 Chinese paper grid. No personal records. Python 3, no network."""
from itertools import product
from pathlib import Path
import hashlib
import json
import sys

Z = "子丑寅卯辰巳午未申酉戌亥"
DAYS = range(1, 31)
FRAMES = tuple(product((1, -1), range(12)))
RULES = "ABCD"


def check(condition, tag):
    if not condition:
        raise ValueError(tag)


def tg(q, d):
    return dict(zip(RULES, ((q + a) % 12 for a in (-d, 2-d, d-2, 1-d))))


def read(wqet):
    return [Z.index(a) if a != "?" else None for a in wqet]


def witnesses(wqet, rule):
    w, q, e, t = read(wqet)
    for sign, turn in FRAMES:
        wc, qc, ec, tc = [(sign * p + turn) % 12 for p in (w, q, e, t)]
        for day in DAYS:
            if (wc + day - 2) % 12 == ec and tg(qc, day)[rule] == tc:
                yield sign, turn, day


def main():
    # Composite spreads treated once. Exclude 38, 39 and 61 here.
    rows = [
        ("10+11", 28, "寅子辰戌", "B"),
        ("16+17", 10, "?卯未未", "B"),
        ("26+27", 6, "丑丑巳酉", "B"),
        ("35/36", 23, "丑丑戌辰", "B"),
        ("42", 15, "午申未未", "B"),
        ("59", 28, "亥卯丑子", "D"),
        ("60", 10, "丑丑酉辰", "D"),
    ]
    offsets = []
    for tag, d, obs, expect in rows:
        w, q, e, t = read(obs)
        check(w is None or (w + d - 2) % 12 == e, tag)
        result = tg(q, d)
        hits = "".join(k for k in result if t == result[k])
        check(hits == expect, tag)
        offsets.append((t-q) % 12)
        print(tag, obs, "".join(Z[x] for x in result.values()), hits, (t-q) % 12)
        if hits != "D":
            continue
        check(((e-w) - (t-q)) % 2 == 1 and (e+t-w-q) % 12 == 11, tag)
        solutions = {r: list(witnesses(obs, r)) for r in RULES}
        check(not any(solutions[r] for r in "ABC"), tag)
        days = sorted({a[2] for a in solutions["D"]})
        check(days == list(range((d-1) % 12+1, 31, 12)), tag)
        check(all(s == 1 for s, k, day in solutions["D"]), tag)
        print("24 frames x 30 days", [len(solutions[r]) for r in RULES], days)
    check(offsets == [10, 4, 8, 3, 11, 9, 3], "same-day control")
    for i in (0, 1):
        check((offsets[i+5] - offsets[i]) % 12 == 11, i)
    # Day residues from San Tai and Ba Zuo on the paper, not from month formula.
    for tag, obs, d in [("59", "酉巳子寅", 28), ("60", "丑丑戌辰", 10)]:
        l, r, tai, zuo = read(obs)
        left = {n for n in DAYS if (l + n - 1) % 12 == tai}
        right = {n for n in DAYS if (r - n + 1) % 12 == zuo}
        check(left == right and d in left and len(left) == (3 if d == 28 else 2), tag)
        print(tag, "day alternatives", sorted(left))
    # Additional controls, including the disputed reading of Qu (38).
    for tag, q, d, t, expected in [
            ("38?", "寅", 17, "亥", "B"), ("38 inferred", "午", 17, "亥", ""),
            ("39", "申", 11, "亥", "B"), ("39?", "申", 11, "戌", "D"),
            ("61?", "寅", 8, "午", "A"), ("61 inferred", "卯", 8, "午", "")]:
        tab = tg(Z.index(q), d)
        check("".join(r for r in tab if Z[tab[r]] == t) == expected, tag)
        print(tag, "ABCD", "".join(Z[v] for v in tab.values()), expected or "none")
    # Reflected pairs for shared Chang/Qu at Ox or Goat. Either may be flanked.
    for q in (1, 7):
        for day in (1, 3, 7, 9, 13, 15, 19, 21, 25, 27):
            e = (q + day - 2) % 12
            allowed = [{(v-1) % 12, (v+1) % 12} for v in (1, 7)]
            check([r for r, t in tg(q, day).items() if {e, t} in allowed] == ["B"], day)
    check([r for r, t in tg(7, 8).items() if t == 1] == ["B", "C"], "example")
    # Across all 360 inputs, D cannot coincide with A, B or C.
    for q, d in product(range(12), DAYS):
        positions = tg(q, d)
        check(all(positions[r] != positions["D"] for r in "ABC"), (q, d))
    if len(sys.argv) == 2:
        info = json.loads(Path(__file__).with_name(Path(__file__).stem + "-evidence.json").read_text(encoding="utf-8"))
        for item in info["files"]:
            data = (Path(sys.argv[1]) / item["cache"]).read_bytes()
            check(hashlib.sha256(data).hexdigest() == item["sha256"], item["witness"])
        print("verified", len(info["files"]))
    print("PASS")


if __name__ == "__main__":
    main()
