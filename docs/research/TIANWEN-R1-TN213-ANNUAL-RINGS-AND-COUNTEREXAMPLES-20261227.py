"""TN213, conditional readings of manuscript labels. No image processing or chart generation."""
import json

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
PAPER = "巳午未申酉戌亥子丑寅卯辰"  # TN208 12, upper left clockwise
# TN208 23. Each column of the row below corresponds to one of BRANCHES.
START = "戌未辰丑戌未辰丑戌未辰丑"
# Working transcriptions. The three final leaves have the same order.
RINGS = {
    "39": ("卯", 1, "未申酉戌亥子丑寅卯辰巳午"),
    "51+52": ("午", 1, "未申酉戌亥子丑寅卯辰巳午"),
    "55+56": ("辰", -1, "酉申未午巳辰卯寅丑子亥戌"),
    "59": ("丑", -1, "亥子丑寅卯辰巳午未申酉戌"),
    "60": ("未", -1, "亥子丑寅卯辰巳午未申酉戌"),
    "61": ("戌", 1, "亥子丑寅卯辰巳午未申酉戌"),
}
# 53-54: initial age after each heading, then two further ages under 寅.
SINGLE = (("子", 19), ("丑", 20), ("寅", 21), ("卯", 22), ("辰", 23),
          ("巳", 24), ("午", 25), ("未", 26), ("申", 27), ("酉", 28),
          ("戌", 29), ("亥", 30))
TIGER = (21, 33, 45)
# 57. Keep both the order of the heading and the order of the ages as written.
PAIRS = (("子午", (21, 27)), ("丑未", (28, 34)), ("寅申", (35, 41)),
         ("卯酉", (42, 48)), ("辰戌", (49, 55)), ("巳亥", (56, 62)))


def check(test, detail):
    if not test:
        raise ValueError(detail)


def shift(branch, steps):
    return BRANCHES[(BRANCHES.index(branch) + steps) % 12]


def start(year):
    return START[BRANCHES.index(year)]


def year_columns():
    # Fixed annual progression with age one at birth. No chart directions here.
    def origins(rows):
        return [y for y in BRANCHES if all(shift(y, a - 1) == b for b, a in rows)]

    singles = origins(SINGLE)
    without_first = origins(SINGLE[1:])
    ordered, unordered = {}, []
    for y in BRANCHES:
        readings = ["".join(shift(y, a - 1) for a in ages) for _, ages in PAIRS]
        ordered[y] = sum(a == b for (a, _), b in zip(PAIRS, readings))
        if all(sorted(a) == sorted(b) for (a, _), b in zip(PAIRS, readings)):
            unordered.append(y)
    check(singles == without_first == ["午"], "53-54 origin")
    check(unordered == ["辰", "戌"] and all(ordered[y] == 3 for y in unordered)
          and max(ordered.values()) == 3,
          "57 paired origins or ordered columns")
    result = []
    year, _, inner = RINGS["51+52"]
    for a in TIGER:
        t = shift(year, a - 1)
        d = shift("子", (a - 6) // 10)
        s = shift(start(year), a - 1)
        backward = shift(start(year), 1 - a)
        check(t == "寅" and s == "子" and backward == "申"
              and inner[PAPER.index(s)] == t, "53 comparison")
        result.append(dict(age=a, T=t, D=d, S=s, reversed_S=backward))
    check([r["D"] for r in result] == ["丑", "寅", "卯"], "decade sequence")
    return {"53_54_birth": singles, "53_54_drop_first": without_first,
            "53_tiger": result, "57_unordered_birth": unordered,
            "57_matching_ordered_columns_of_6": ordered}


def month_turn():
    # 39. Two position readings, no independently observed target year or endpoint.
    first, pivot = "亥", "未"
    month_steps, hour_steps = 5 - 1, BRANCHES.index("辰")
    year, direction, inner = RINGS["39"]
    inferred = inner[PAPER.index(first)]
    check(inferred == "丑" and inner[PAPER.index(pivot)] == "酉", "39 two labels")
    check(shift(start(year), direction * (BRANCHES.index(inferred) - BRANCHES.index(year)))
          == first, "39 lookup")
    alternatives = {a: a + shift(a, -month_steps) + shift(a, -month_steps + hour_steps)
                    for a in (first, inferred, "寅")}
    fits = [(a, sign) for a in BRANCHES for sign in (-1, 1)
            if a == first and shift(a, sign * month_steps) == pivot]
    returning = [(m, h) for m in (-1, 1) for h in (-1, 1)
                 if shift(first, m * month_steps + h * hour_steps) == first]
    check(fits == [("亥", -1)] and returning == [(-1, 1), (1, -1)], "39 signs")
    check(list(alternatives.values()) == ["亥未亥", "丑酉丑", "寅戌寅"], "39 alternatives")
    return dict(routes=alternatives, month_fits=fits, return_only=returning)


def count_ring_matches():
    check(len(BRANCHES) == len(set(BRANCHES)) == len(START) == 12
          and sorted(PAPER) == sorted(BRANCHES), "branch domain")
    check(all(start(y) == BRANCHES[(10 - 3 * i) % 12] for i, y in enumerate(BRANCHES)),
          "start table formula")
    same = [y for y in BRANCHES if shift(start(y), 6) == y]
    check(same == list("丑辰未戌"), "opposite and forward coincidences")
    counts = {}
    for page, (year, sign, ring) in RINGS.items():
        check(sorted(ring) == sorted(PAPER), "incomplete ring " + page)
        delta = [BRANCHES.index(p) - BRANCHES.index(start(year)) for p in PAPER]
        models = {
            "forward": [shift(year, i) for i in delta],
            "by_sex": [shift(year, sign * i) for i in delta],
            "opposite": [shift(p, 6) for p in PAPER],
        }
        matches = {k: "".join(p for p, obs, exp in zip(PAPER, ring, seq) if obs == exp)
                   for k, seq in models.items()}
        counts[page] = {k: len(v) for k, v in matches.items()}
        if page in ("59", "60"):
            check(set(matches["by_sex"]) == {start(year), shift(start(year), 6)},
                  "reverse intersections " + page)
            keep = "午未酉戌子丑卯辰"  # omit the four corners 巳申亥寅
            counts[page]["by_sex_noncorner"] = len(set(matches["by_sex"]) & set(keep))
            check(counts[page]["by_sex_noncorner"] == 2, "noncorner comparison")
    expected = ((12, 12, 0), (12, 12, 0), (2, 12, 2), (12, 2, 12),
                (12, 2, 12), (12, 12, 12))
    check(len(RINGS) == len(expected), "ring count")
    for page, row in zip(RINGS, expected):
        check(tuple(counts[page][k] for k in ("forward", "by_sex", "opposite")) == row,
              "ring comparison " + page)
    return dict(equivalent_births=same, matches=counts)


if __name__ == "__main__":
    print(json.dumps({"years": year_columns(), "month": month_turn(),
                      "rings": count_ring_matches()},
                     ensure_ascii=False, sort_keys=True, indent=2))
