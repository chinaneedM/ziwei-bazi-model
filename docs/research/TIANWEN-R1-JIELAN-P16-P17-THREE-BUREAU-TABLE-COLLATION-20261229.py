# -*- coding: utf-8 -*-
"""Finite comparison of selected legible day labels in the archived Jielan previews.
Not an OCR routine, a full edition reconstruction, or a production rule change.
"""
from itertools import combinations

BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
# Diplomatic working reading, normalized only from Chinese numerals to integers.
# Excluded cells are not filled from any formula. See the companion report.
OBSERVED = {
    4: {'午': (10, 20, 23, 29), '未': (14, 24, 27), '申': (18, 28),
        '酉': (22,), '戌': (26,), '亥': (1, 30), '子': (5,),
        '丑': (3, 9), '寅': (4, 7, 13), '卯': (8, 11, 17),
        '辰': (2, 12, 15, 21)},
    3: {'巳': (4, 12, 14), '午': (7, 15, 17), '未': (10, 18, 20),
        '辰': (1, 9, 11), '卯': (6, 8), '寅': (3, 5), '丑': (2, 28),
        '子': (25,)},
    2: {'午': (10, 11), '未': (12, 13), '申': (14, 15),
        '酉': (16, 17), '戌': (18, 19), '亥': (20, 21), '子': (22, 23),
        '丑': (1, 24, 25), '寅': (2, 3, 26, 27), '卯': (4, 5, 28, 29),
        '辰': (6, 7, 30)},
}

MODELS = ('odd_back_even_forward', 'odd_forward_even_back', 'always_forward',
          'always_back', 'no_remainder', 'shifted_origin')


def need(ok, message):
    if not ok:
        raise ValueError(message)


def predict(bureau, day, model):
    k = (day + bureau - 1) // bureau
    r = k * bureau - day
    offset = (-r if r % 2 else r)
    delta = {MODELS[0]: offset, MODELS[1]: -offset, MODELS[2]: r,
             MODELS[3]: -r, MODELS[4]: 0, MODELS[5]: offset + 1}[model]
    return BRANCHES[(k + 1 + delta) % 12]


def main():
    rows = [(b, d, p) for b, cells in OBSERVED.items()
            for p, days in cells.items() for d in days]
    need(len(rows) == 73, 'bounded transcription extent')
    need(len({(b, d) for b, d, _ in rows}) == len(rows), 'duplicate observed day')
    for b, count in ((4, 26), (3, 19), (2, 28)):
        obs = [(d, p) for q, d, p in rows if q == b]
        need(len(obs) == count, 'bureau observation count')
        missing = sorted(set(range(1, 31)) - {d for d, _ in obs})
        print('bureau', b, 'observed', count, 'unread', missing)
    for model in MODELS:
        ok = sum(predict(b, d, model) == p for b, d, p in rows)
        print('model', model, ok, '/', len(rows))
        if model == MODELS[0]:
            need(ok == len(rows), 'compatibility comparison')
    # Independently record the two gold-bureau readings that discriminate the
    # two previous tables, and the wood-bureau repeated-12 / missing-11 locus.
    seen = {(b, d): p for b, d, p in rows}
    for b, d, expected in ((4, 20, '午'), (4, 30, '亥'), (3, 11, '辰'), (3, 12, '巳')):
        need(seen.get((b, d)) == expected, 'explicit discriminant reading')
        print('discriminant', b, d, expected)
    candidates = [(b, d) for b, d, _ in rows]
    pair_count = sum(len({(predict(*a, m), predict(*b, m)) for m in MODELS}) == len(MODELS)
                     for a, b in combinations(candidates, 2))
    need(len({(predict(3, 1, m), predict(3, 2, m)) for m in MODELS}) == 6,
         'old two-observation discriminant retained')
    print('pairs separating six specified models:', pair_count)
    print('wood 1/2:', [(m, predict(3, 1, m), predict(3, 2, m)) for m in MODELS])
    print('PASS; 73 selected readings, no imputation; historical identity and unread cells remain open.')


if __name__ == '__main__':
    main()
