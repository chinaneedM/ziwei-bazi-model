"""Distinguish representatives, order and column count. All inputs are formal."""
from collections import Counter
from itertools import permutations, product
import json

G, B = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
C = [G[i % 10] + B[i % 12] for i in range(60)]
PAIRS = ['子丑', '寅亥', '卯戌', '辰酉', '巳申', '午未']
CL = {c: p for p in PAIRS for c in p}


def require(test, label):
    if not test:
        raise ValueError(label)


def month(y, b):
    return G[(G.index(y[0]) * 2 + 2 + (B.index(b) - 2) % 12) % 10] + b


def hour(d, b):
    return G[(G.index(d[0]) * 2 + B.index(b)) % 10] + b


def fetus(m):
    return G[(G.index(m[0]) + 1) % 10] + B[(B.index(m[1]) + 3) % 12]


def permute():
    steps, matches = [0] * 5, set()
    for g, b in product(permutations(G[:5]), permutations(B[2:7])):
        steps[0] += 1
        row = tuple(i + j for i, j in zip(g, b))
        y, m, d, h, f = row
        if not all(p in C for p in row):
            continue
        steps[1] += 1
        if fetus(m) != f:
            continue
        steps[2] += 1
        if month(y, m[1]) != m:
            continue
        steps[3] += 1
        if hour(d, h[1]) == h:
            steps[4] += 1
            matches.add(' '.join(row))
    require(steps == [14400, 1440, 48, 16, 4], steps)
    return steps, matches


def compare():
    require(month('庚子', '戌') == '丙戌' and fetus('丙戌') == '丁丑'
            and hour('庚辰', '未') == '癸未', 'Li example')
    ordered = ''.join(B[(1 - i) % 12] for i in range(2, 7))
    for s in ('未申酉戌亥', '未申酉亥戌'):
        require(set(ordered) == set(s) and sum(a == b for a, b in zip(ordered, s)) == 1, s)
    # Position: year, month, day, hour, optional fetal pillar. Count Wei only, never add Chou.
    totals, missing, wang = Counter(), Counter(), set()
    hidden = {n: {k: Counter() for k in ('甲年未', '亥年甲', '有甲未', '有亥甲')} for n in (4, 5)}
    vectors = [(d, hour(d, b)) for d, b in product(C, B)]
    ref1, ref2 = set('甲乙丙丁戊'), set('寅卯辰巳午')
    jing = set('甲戊庚辛壬')
    require(len({CL[i] for i in '丑卯巳未酉亥'}) == 6, 'six branch classes')
    for y, b in product(C, B):
        m = month(y, b)
        f = fetus(m)
        for d, h in vectors:
            totals['all'] += 1
            columns = y + m + d + h + f
            gs, bs = columns[::2], columns[1::2]
            for n, table in hidden.items():
                g, z = gs[:n], bs[:n]
                if '甲' in g:
                    q = z.count('未')
                    table['有甲未'][q] += 1
                    if g[0] == '甲':
                        table['甲年未'][q] += 1
                if '亥' in z:
                    q = g.count('甲')
                    table['有亥甲'][q] += 1
                    if z[0] == '亥':
                        table['亥年甲'][q] += 1
            cg, cb = {G.index(a) % 5 for a in gs}, {CL[a] for a in bs}
            if len(cg) == 5:
                totals['five_stem_classes'] += 1
            if len(cb) == 5:
                totals['five_branch_classes'] += 1
                if len(cg) == 5:
                    rest, = set(PAIRS) - cb
                    missing[rest] += 1
            if set(bs) == ref2:
                totals['wang_z'] += 1
            if set(gs) == ref1:
                totals['wang_g'] += 1
                sequence = gs[0] + gs[4] + gs[1:4]
                totals['forward'] += sequence == '甲乙丙丁戊'
                totals['reverse'] += sequence == '戊丁丙乙甲'
                if set(bs) == ref2:
                    wang.add(' '.join([y, m, d, h, f]))
            if set(gs) == jing:
                totals['jing_g'] += 1
                totals['jing_five_z'] += len(cb) == 5
    require(totals == dict(all=518400, five_stem_classes=24768, five_branch_classes=48000,
                           wang_g=1332, wang_z=300, forward=0, reverse=36, jing_g=468,
                           jing_five_z=60), totals)
    require([missing[p] for p in PAIRS] == [384, 528, 368, 320, 528, 368], missing)
    steps, matches = permute()
    require(wang == matches, 'explicit permutations')
    summary = {n: {k: [sum(c.values()), c[3], c[4]] for k, c in table.items()}
               for n, table in hidden.items()}
    require(list(summary[4].values()) == [[51840, 30, 0], [43200, 72, 0],
                                         [176184, 120, 0], [152375, 216, 0]], summary)
    require([row[2] for row in summary[5].values()] == [0, 0, 10, 0], summary)
    return dict(counts=totals, missing=missing, both=sum(missing.values()),
                permutations=steps, examples=sorted(wang), hidden_total_three_four=summary)


if __name__ == '__main__':
    print(json.dumps(compare(), ensure_ascii=False))
