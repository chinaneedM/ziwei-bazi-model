"""Directed pairs and calendar controls for Jingji 18. Not a chart rule."""
from datetime import date, datetime
from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
HE = runpy.run_path(str(HERE / 'TIANWEN-R1-HE-TABLES-20261227.py'))
G, B, C, LI = (HE[k] for k in ('STEMS', 'ZHI', 'DAYS', 'LI'))
GOLD = set('甲子 乙丑 壬申 癸酉 庚辰 辛巳 甲午 乙未 壬寅 癸卯 庚戌 辛亥'.split())


def require(test, label):
    if not test:
        raise ValueError(label)


def derived(x, branch, month):
    j = B.index(branch)
    shift = 2 + (j - 2) % 12 if month else j
    return G[(2 * G.index(x[0]) + shift) % 10] + branch


def legal(p, month):
    return derived(p[:2], p[3], month) == p[2:]


def relation(a, b):
    i, j = B.index(a[1]), B.index(b[1])
    if HE['double_pair'](a + b):
        return '双合'
    if (i - j) % 12 == 6:
        return '冲'
    if (i + j) % 12 == 7:
        return '害'
    return ''


def directed():
    all_pairs = LI + [HE['reverse'](p) for p in LI]
    require(len(set(all_pairs)) == 60 and set(all_pairs) == {
        a+b for a, b in product(C, repeat=2) if HE['double_pair'](a+b)}, 'table completeness')
    for a in C:
        for b in B:
            require(derived(a, b, True) == HE['month_for_branch'](a[0], b), 'month check')
    one = [p for p in all_pairs if sum(a != b for a, b in zip(p, '乙酉甲辰')) == 1]
    require(set(one) == {'己酉甲辰', '乙酉庚辰'}, 'emendation options')
    require(all(not {'甲', '乙'} <= set(p) for p in one), 'adjacent gloss')
    require([p for p in one if legal(p, True)] == [p for p in one if legal(p, False)]
            == ['乙酉庚辰'], 'hypothetical roles')
    counts = []
    for pairs in (LI, all_pairs):
        ym = [p for p in pairs if legal(p, True)]
        dh = [p for p in pairs if legal(p, False)]
        doubles = [(a[:2], a[2:], b[:2], b[2:]) for a, b in product(ym, dh)]
        opposed = [v for v in doubles if relation(v[0], v[2]) == '冲']
        for y, m, d, h in opposed:
            require([relation(y, m), relation(d, h), relation(m, h), relation(y, h), relation(m, d)]
                    == ['双合', '双合', '冲', '害', '害'], 'dependent edges')
        require([p for p in ym if p[:2] in GOLD and set(p[::2]) == set('乙庚')] == ['庚辰乙酉'],
                'gold + Yi/Geng')
        require([v for v in opposed if v[0] == '庚辰'] == [('庚辰', '乙酉', '丙戌', '辛卯')],
                'reconstruction')
        counts.append([len(ym), len(dh), len(doubles), len(opposed)])
    require(counts == [[6, 6, 36, 6], [12, 12, 144, 12]], 'role counts')
    comparisons = {}
    for p in ['庚辰乙酉', '庚辰己酉', '丙戌辛卯', '甲子己丑', '乙酉甲辰'] + sorted(one):
        comparisons[p] = [derived(p[:2], p[3], mode) for mode in (True, False)] + [
            HE['double_pair'](p)]
    return {'ym_dh_cross_opposed': counts, 'derived_month_hour_and_double': comparisons}


def calendar():
    # Work in exact fractions of a day. Absolute cycle indices, not wall time.
    checks = {}
    for y in range(1400, 1641, 60):
        require(C[(y - 4) % 60] == '庚辰', 'year')
        t = (550375 + (y - 1384) * 3652425) % 600000
        require(t == (550600 + (y - 1281) * 3652425) % 600000, 'epoch')
        a, mid, b = [(t + n * Fraction(3652425, 24)) / 10000 for n in (17, 18, 19)]
        require(0 < b - a < 59, 'one possible day at most')
        candidates = [i for i in range(int(a), int(b) + 1) if C[i % 60] == '丙戌']
        status = '无'
        if candidates:
            day, = candidates
            if a <= day and day + 1 <= b:
                status = '整日'
            elif a <= day + Fraction(5, 24) and day + Fraction(7, 24) <= b:
                status = '部分含卯'
            else:
                status = '卯未全入'
        checks[y] = dict(winter=t, terms=[[C[int(r) % 60], f'{float(r % 60):.7f}']
                                          for r in (a, mid, b)], status=status)
    require([r['status'] for r in checks.values()] == ['无', '部分含卯', '整日', '整日', '无'],
            'Datong term intervals')
    require(C[(C.index('丙辰') + 30) % 60] == '丙戌', '1520 regular vs intercalary')
    require(C[(C.index('戊辰') + 18) % 60] == '丙戌', '1580 month 7 or 9')
    require(C.index('壬子') == checks[1520]['winter'] // 10000, 'winter day')
    # Previous month 11 (Xin Mao) to intercalary month 8: ten lunations.
    require([n for n in range(290, 301) if C[(C.index('辛卯')+n) % 60] == '丙戌'] == [295],
            'month anchor')
    firsts = "辛卯 辛酉 庚寅 庚申 己丑 戊午 戊子 丁巳 丁亥 丙辰 丙戌".split()
    spans = [(C.index(v)-C.index(u)) % 60 for u, v in zip(firsts, firsts[1:])]
    require(set(spans) == {29, 30} and sum(spans) == 295, '11 new moons')
    require(295 - (48 - C.index(firsts[0])) == 274, 'actual winter offset')
    for first, d in [('甲戌', 13), ('戊辰', 19), ('壬申', 15)]:
        require(C[(C.index(first) + d - 1) % 60] == '丙戌', 'dated controls')
    # Month 11 contains winter. Allow one extra month and unknown day of winter.
    # The two records for 1580 are 60 days apart, even the month-first labels repeat.
    for yr, months, d, expected in [(1460, 10, 13, 289), (1520, 10, 1, 274),
                                    (1580, 8, 19, 260), (1580, 10, 19, 320),
                                    (1640, 8, 7, 245), (1640, 10, 8, 305)]:
        t = checks[yr]['winter'] // 10000
        lower, upper = 29 * months - 29 + d - 1, 30 * (months + 1) + d - 1
        delta = [v for v in range(lower, upper+1) if C[(t+v) % 60] == '丙戌']
        require(delta == [expected], (yr, months, delta))
        checks[yr].setdefault('days_after_winter_date', []).append(expected)
        start = Fraction(checks[yr]['winter'] % 10000, 10000)
        left, right = [start + k * Fraction(3652425, 240000) for k in (17, 19)]
        inside = left <= expected + Fraction(5, 24) and expected + Fraction(7, 24) <= right
        require(inside == (expected in (289, 274, 260)), 'seasonal interval')
    cal = runpy.run_path(str(ROOT / 'src/fortune_training/calendar_foundation/sexagenary.py'))
    sample = date(2000, 9, 25)
    require(date(2000, 9, 7) < sample < date(2000, 10, 8), 'HKO seasonal interval')
    require((date(2026, 9, 9) - sample).days == 158 * 60, 'HKO independent cycle')
    require(cal['sexagenary_day_pillar'](sample) == '丙戌' and
            cal['five_rats_hour_pillar'](datetime(2000, 9, 25, 6), sample) == '辛卯', 'modern')
    require(derived('庚辰', '酉', True) == '乙酉' and derived('丙戌', '卯', False) == '辛卯',
            'assigned hour')
    return checks


if __name__ == '__main__':
    print(json.dumps(dict(pairs=directed(), datong=calendar()), ensure_ascii=False))
