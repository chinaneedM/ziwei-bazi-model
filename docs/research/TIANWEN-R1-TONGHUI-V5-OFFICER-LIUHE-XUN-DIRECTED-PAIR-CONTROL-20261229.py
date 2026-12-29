# -*- coding: utf-8 -*-
"""Bounded comparison of received text examples; not a complete historical rule."""
from itertools import product

S = '甲乙丙丁戊己庚辛壬癸'
B = '子丑寅卯辰巳午未申酉戌亥'
P = [S[i % 10] + B[i % 12] for i in range(60)]
INDEX = {p: i for i, p in enumerate(P)}


def need(test, message):
    if not test:
        raise ValueError(message)


def rel(a, b):
    x, y = S.index(a[0]), S.index(b[0])
    d = (y // 2 - x // 2) % 5
    names = [('比肩', '劫財'), ('食神', '傷官'), ('偏財', '正財'),
             ('七殺', '正官'), ('偏印', '正印')]
    return names[d][int(x % 2 != y % 2)]


def branch_he(a, b):
    return (B.index(a[1]) + B.index(b[1])) % 12 == 1


def stem_he(a, b):
    return (S.index(a[0]) - S.index(b[0])) % 10 == 5


def xun(a, b):
    return INDEX[a] // 10 == INDEX[b] // 10


def main():
    domain = set(product(P, repeat=2))
    officer = {(a, b) for a, b in domain if rel(a, b) == '正官' and branch_he(a, b)}
    double = {(a, b) for a, b in domain if stem_he(a, b) and branch_he(a, b)}
    need(len(domain) == 3600, 'legal directed domain')
    for name, pairs, n, q in [('officer', officer, 60, 12), ('double', double, 60, 12),
                              ('both', officer & double, 30, 6),
                              ('officer-only', officer-double, 30, 6),
                              ('double-only', double-officer, 30, 6)]:
        same = sum(xun(a, b) for a, b in pairs)
        need((len(pairs), same) == (n, q), name)
        print(name, len(pairs), 'same xun', same)
    need(all(sum(a == p for a, b in officer) == 1 for p in P), 'unique partner')
    need(all(rel(b, a) == '正財' and (b, a) not in officer for a, b in officer), 'direction')
    need(all((b, a) in double for a, b in double), 'double symmetric')
    need(all(((a, b) in double) == (S.index(a[0]) % 2 == 1) for a, b in officer), 'polarity')
    for a, b, he in [('甲子', '辛丑', False), ('丁亥', '壬寅', True)]:
        need((a, b) in officer and stem_he(a, b) == he and not xun(a, b), 'text examples')
        print('text', a, b, 'officer / branch he', 'yes', 'stem he', he,
              'xun', P[INDEX[a] // 10 * 10], P[INDEX[b] // 10 * 10])
    for last in ['辛亥', '辛巳']:
        rows = ['丁亥', '壬寅', '壬辰', last]
        found = [(i+1, j+1) for i, a in enumerate(rows) for j, b in enumerate(rows) if (a, b) in officer]
        need(found == [(1, 2)], 'Cai anchor roles')
        need(rel(rows[0], rows[2]) == '正官' and xun(rows[0], rows[2]) and not branch_he(rows[0], rows[2]), 'split conditions')
        need(branch_he(rows[1], last) == (last == '辛亥'), 'variant branch')
        print('Cai', last, 'directed officer and branch-he', found, 'same-xun pair 1/3 without branch he')
    print('PASS; received textual examples and finite candidate definitions, not historical efficacy.')


if __name__ == '__main__':
    main()
