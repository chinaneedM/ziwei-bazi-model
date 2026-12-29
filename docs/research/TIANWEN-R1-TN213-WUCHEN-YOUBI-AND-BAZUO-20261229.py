"""TN213 20/21, 55/56 and auxiliary-star controls. Isolated positional checks, no chart runtime."""
from itertools import product
import json

STEM, BRANCH = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
CYCLE = tuple(STEM[i % 10] + BRANCH[i % 12] for i in range(60))
ELEMENT = "金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"
BUREAU = {"水": 2, "木": 3, "金": 4, "土": 5, "火": 6}
LOCS = (2, 3, 5, 6, 5, 6, 8, 9, 11, 0)


def check(value, expect):
    if value != expect:
        raise ValueError((value, expect))
    return value


def nayin(name):
    return ELEMENT[CYCLE.index(name) // 2]


def palace(stem, ming):
    start = (2 * (stem % 5) + 2) % 10
    gz = STEM[(start + (ming - 2) % 12) % 10] + BRANCH[ming]
    return gz, BUREAU[nayin(gz)]


def zpos(n, d):
    q = (d + n - 1) // n
    r = n * q - d
    return (q + 1 + (-r if r % 2 else r)) % 12



OFFICIAL = "未辰巳寅卯酉亥酉戌午"
BLESSING = "酉申子亥卯寅午巳午巳"


def years():
    # (paper slot, predicted branch), no input from the caption
    tests = [(5, lambda i: LOCS[i % 10]), (4, lambda i: i),
             (8, lambda i: 4+i), (11, lambda i: 3-i),
             (3, lambda i: BRANCH.index(OFFICIAL[i % 10]))]
    pool = list(product(range(60), (-1, 1), range(12)))
    counts = [len(pool)]
    for p, rule in tests:
        pool = [(i, s, k) for i, s, k in pool if (s*p+k-rule(i)) % 12 == 0]
        counts.append(len(pool))
        if len(pool) <= 3:
            print([(CYCLE[i], s, k) for i, s, k in pool])
    check(counts, [1440, 120, 12, 6, 3, 1])
    check(pool, [(4, 1, 0)])
    # Separate fixed-frame check, not a second observation of the year.
    check([name for i, name in enumerate(CYCLE)
           if LOCS[i % 10] == 5 and i % 12 == 4 and BLESSING[i % 10] == '卯'], ['戊辰'])
    check(nayin('戊辰'), '木')
    check([palace(i, 5) for i in (2, 4, 6)], [('癸巳', 2), ('丁巳', 5), ('辛巳', 4)])
    return counts


def stars(m, d, month=-1, day=-1):
    left, right = (4+m-1) % 12, (10+month*(m-1)) % 12
    return left, right, (left+d-1) % 12, (right+day*(d-1)) % 12


def inputs():
    rows = list(product(range(1, 13), range(1, 31), range(12)))
    pool = [(m, d, h) for m, d, h in rows if (m+1-h) % 12 == 5 and zpos(5, d) == 3]
    check(sorted({d for m, d, h in pool}), [10, 14, 22])
    body = [(m, d, h) for m, d, h in pool if (m+1+h) % 12 == 11]
    check((len(rows), len(pool), len(body)), (4320, 36, 6))
    for j, wanted in ((2, 11), (3, 3)):
        check([r for r in body if stars(*r[:2])[j] == wanted], [(7, 14, 3)])
    rest = [r for r in pool if stars(*r[:2])[2:] == (11, 3)]
    check(len(rest), 3)
    return rest


# One entry per set of input fields. No claim that all are independent samples.
CHARTS = [('20+21/55+56', 7, 14, '戌辰亥卯'), ('22+23/43', 11, 17, '寅子午申'),
          ('38', 4, 17, '未未亥卯'), ('40', 12, 3, '卯亥巳酉'),
          ('41', 9, 20, '子寅未未'), ('42', 8, 15, '亥卯丑丑'),
          ('44', 11, 26, '寅申卯未'), ('60', 10, 10, '丑丑戌辰'),
          ('61', 11, 8, '寅申酉丑')]


def contrasts():
    modes = tuple(product((-1, 1), repeat=2))
    results = {k: [] for k in modes}
    for plate, m, d, observed in CHARTS:
        ll, rr, tt, bb = map(BRANCH.index, observed)
        left, right, tri, seat = stars(m, d)
        check((ll, tt), (left, tri))
        check((tt-ll, (bb-rr) % 12), (tri-left, (1-d) % 12))
        check((rr-right) % 12, (bb-seat) % 12)
        check((tt + bb) % 12, (ll + rr) % 12)
        check((bb-rr-d+1) % 12 == 0, (d-1) % 6 == 0)
        for key in modes:
            test = ''.join(BRANCH[p] for p in stars(m, d, *key))
            if test == observed:
                results[key].append(plate)
    check([p for p, *_ in CHARTS if p not in results[-1, -1]], ['44', '61'])
    check(results[1, -1], ['20+21/55+56', '44', '61'])
    check([len(v) for v in results.values()], [7, 0, 3, 0])
    return {str(k): v for k, v in results.items()}



def vietnamese_examples():
    # PDF pages 68 and 74-81. No recovery of an omitted label in example 23.
    cases = [(16, 5, '申午'), (21, 8, '亥卯'), (22, 1, '辰戌'), (23, 10, None),
             (24, 12, '卯亥'), (25, 8, '亥卯'), (26, 1, '辰戌'), (27, 11, '寅子')]
    matches = {-1: [], 1: []}
    for n, m, pair in cases:
        if pair is None:
            continue
        for sign in matches:
            if ''.join(BRANCH[p] for p in stars(m, 1, sign)[:2]) == pair:
                matches[sign].append(n)
    check(matches, {-1: [16, 21, 22, 24, 25, 26, 27], 1: [22, 26]})
    for sign, expected in [(-1, [(4, '未'), (10, '丑')]), (1, [])]:
        check([(m, BRANCH[l]) for m in range(1, 13)
               for l, r, *_ in [stars(m, 1, sign)] if l == r], expected)
    # Frame test without using the target pair: locun, chang, qu on paper.
    for stem, hour, observed in [(6, 4, (8, 6, 8)), (2, 3, (5, 7, 7)), (2, 2, (5, 8, 6))]:
        predicted = (LOCS[stem], 10-hour, 4+hour)
        check([(s, k) for s, k in product((-1, 1), range(12))
               if all((s*p+k-v) % 12 == 0 for p, v in zip(observed, predicted))], [(1, 0)])
    return matches

if __name__ == '__main__':
    print(json.dumps(dict(years=years(), without_body=inputs(), models=contrasts(),
                          examples=vietnamese_examples()),
                     ensure_ascii=False))
