"""Book-specific readings and falsifiable position tests, not an interpretation engine."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import json
import runpy

STEMS, ZHI = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
PILLARS = [STEMS[i % 10] + ZHI[i % 12] for i in range(60)]
# NLC416-06jh007404-1972, PDF 32, print 28. Read in column order without notes.
NLC = """
甲子己丑 甲寅己亥 甲辰己酉 甲午己未 甲申己巳 甲戌己卯
丙子辛丑 丙寅辛亥 丙辰辛酉 丙午辛未 丙申辛巳 丙戌辛卯
戊子癸丑 戊寅癸亥 戊辰癸酉 戊午癸未 戊申癸巳 戊戌癸卯
庚子乙丑 庚寅乙亥 庚辰乙酉 庚午乙未 庚申乙巳 庚戌乙卯
壬子丁丑 壬寅丁亥 壬辰丁酉 壬午丁未 壬申丁巳 壬戌丁卯
""".split()
PHRASES = {'WYG 28': ('子巳卯申', '之合', '六馬', '即為不貴'),
           'NLC 29': ('子丑卯戌', '之合', '祿馬', '即爲不貴'),
           'Jingji 18 W': ('子巳卯申', '干合', '祿馬', '即不為貴')}


def require(test, key):
    if not test:
        raise ValueError(key)


def matches(a, b):
    return (STEMS.index(a) - STEMS.index(b)) % 10 == 5


def combine(pair):
    return sum(map(ZHI.index, pair)) % 12 == 1


def types(token):
    return ''.join('干' if c in STEMS else '支' if c in ZHI else '?' for c in token)


def collation():
    old = runpy.run_path(str(Path(__file__).with_name('TIANWEN-R1-HE-TABLES-20261227.py')))
    require(NLC == old['LI'] and len(set(NLC)) == 30, 'headwords')
    # Manually placed excerpts, not OCR. Check anchors, neighbours and polarity.
    notes = {19: ('庚子乙丑', ('支干合換貴',)),  # right column only
             28: ('壬午丁未', ('支干不合·陽', '祿·陰符德·'))}
    require(all(NLC[n-1] == key and ('不合' in note[0]) == (n == 28)
                for n, (key, note) in notes.items()), 'note anchors')
    require(NLC[26:29] == ['壬辰丁酉', '壬午丁未', '壬申丁巳'], 'neighbours')
    require(all(matches(a, b) and combine(i+j) for a, i, b, j in NLC), 'pair structure')
    pairs = {k: [combine(p[:2]), combine(p[2:])] for k, (p, *_) in PHRASES.items()}
    require(pairs == {'WYG 28': [False]*2, 'NLC 29': [True]*2, 'Jingji 18 W': [False]*2},
            'current six pairs')
    require(all(matches(*p) for p in ['壬丁', '乙庚']), 'middle scroll examples')
    require(types('申乙') == '支干' and types('甲亥') == '干支' and types('申亥') == '支支',
            'test only the literal surface')
    return pairs


def by_hour(chart):
    pillars = chart.split()
    require(len(pillars) == 4 and all(p in PILLARS for p in pillars), chart)
    return ''.join(role for role, p in zip('年月日', pillars)
                   if matches(p[0], pillars[-1][0]))


def alternatives():
    cases = {'庚寅 丁亥 庚辰 乙酉': '年日', '癸亥 癸亥 戊辰 戊午': '年月',
             '己未 乙亥 丙寅 辛卯': '日', '癸未 癸亥 丙辰 戊子': '年月'}
    require(all(by_hour(s) == k for s, k in cases.items()), 'documented cases')
    return cases


def generated(remaining):
    # One 寅 and one 辰. Exclude 卯. The month cycle starts at 寅, so 子 and
    # 丑 have offsets 10 and 11, not -2 and -1. No solar-date realizability test.
    for r in remaining:
        for z in permutations((2, 4, r)):
            for y in range(z[0] % 2, 10, 2):
                m = (2*y + 2 + (z[1]-2) % 12) % 10
                for d in range(z[2] % 2, 10, 2):
                    h = (2*d+9) % 10
                    stems = (y, m, d, h)
                    chart = ' '.join(STEMS[a]+ZHI[b] for a, b in zip(stems, z+(9,)))
                    same = stems[z.index(2)] == stems[z.index(4)]
                    endpoints = ''.join(p for p, b in zip('年月日', z) if b in (2, 4))
                    # Independent tabular month/hour checks by walking the 60-cycle.
                    require(chart.split()[1] == PILLARS[(PILLARS.index(
                        ('丙戊庚壬甲'[y % 5] + '寅')) + (z[1]-2) % 12) % 60], 'month')
                    require(chart.split()[3] == PILLARS[(PILLARS.index(
                        ('甲丙戊庚壬'[d % 5] + '子')) + 9) % 60], 'hour')
                    yield chart, h == 1, same, endpoints, by_hour(chart)


def arch():
    narrow = list(generated([11]))
    require(len(set(narrow)) == 150, 'narrow size')
    require(sum(h for _, h, *_ in narrow) == 30, '乙酉')
    require(sum(h and bool(g) for _, h, _, _, g in narrow) == 23, '乙酉 + 庚')
    rows = [(s, e, h) for s, h, same, e, _ in narrow if same and '庚' in s]
    require(Counter((e, h) for _, e, h in rows) ==
            {('年日', True): 2, ('年月', True): 1, ('月日', True): 2, ('年月', False): 4},
            'roles')
    require(all(s.count('庚') == 2 and ('乙' in s) == h for s, _, h in rows), 'repetition')
    wide = list(generated([j for j in range(12) if j not in (2, 3, 4)]))
    require(len(wide) == len(set(wide)) == 1350, 'wide size')
    candidates = [(s, e, g) for s, h, same, e, g in wide if h and same and g]
    counts = Counter(g for _, _, g in candidates)
    require(counts == {'年月日': 8, '年日': 18, '月日': 14, '年月': 5, '日': 4}, 'wide roles')
    singles = [s for s, _, g in candidates if len(g) == 1]
    require(set(singles) == {'壬辰 壬寅 庚'+z+' 乙酉' for z in '子午申戌'}, 'only one 庚')
    return dict(original_branches=rows, extended_role_counts=dict(counts),
                extended_singletons=singles)


if __name__ == '__main__':
    print(json.dumps(dict(six_pairs=collation(), hour_roles=alternatives(), **arch()),
                     ensure_ascii=False, indent=2))
