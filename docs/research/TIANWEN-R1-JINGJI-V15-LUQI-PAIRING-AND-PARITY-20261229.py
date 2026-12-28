#!/usr/bin/env python3
"""Text-variant control only; no chart or prediction changes."""
from collections import Counter
from itertools import product

STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
LU = '寅卯巳午巳午申酉亥子'
CYCLE = tuple(STEMS[i % 10] + BRANCHES[i % 12] for i in range(60))
NQ_LU = '己亥 庚戌 辛巳 壬午 癸巳 甲午 乙巳 丙辰 丁亥 戊子'.split()
W_LU = '己亥 庚戌 辛巳 壬午 癸巳 甲午 己巳 丙辰 丁亥 戊子'.split()
PAIRS = '甲寅:己亥 乙卯:庚戌 戊辰:癸酉 丁巳:壬申 丙午:辛未 己未:甲午 庚申:乙巳 辛酉:丙辰 戊戌:癸卯 癸亥:戊寅 壬子:丁丑 己丑:甲子'.split()
W_SPECIAL = '甲寅 乙卯 丙辰 丁巳 丙午 己未 庚申 辛酉 戊戌 癸亥 壬子 癸丑'.split()
NQ_SPECIAL = '甲寅 乙卯 丙辰 丁巳 丙午 乙未 庚申 辛酉 戊戌 癸亥 壬子 癸丑'.split()

def require(condition, description):
    if not condition:
        raise ValueError(description)

def stem_pair(g):
    return STEMS[(STEMS.index(g) + 5) % 10]

def branch_pair(b):
    return BRANCHES[(1 - BRANCHES.index(b)) % 12]

def double(p):
    return stem_pair(p[0]) + branch_pair(p[1])

def hypothesis(g, b):
    p = g + b
    return double(p) if p in CYCLE else stem_pair(g) + b

def score(a, b):
    require(len(a) == len(b), 'comparison length')
    return sum(x == y for x, y in zip(a, b))

def check():
    require(len(set(CYCLE)) == 60, 'cycle uniqueness')
    require(all(double(p) in CYCLE and double(double(p)) == p and double(p) != p for p in CYCLE), 'double involution')
    require(len({frozenset((p, double(p))) for p in CYCLE}) == 30, 'undirected pair count')
    same = [stem_pair(g) + b for g, b in zip(STEMS, LU)]
    both = [double(g+b) for g, b in zip(STEMS, LU)]
    conditional = [hypothesis(g, b) for g, b in zip(STEMS, LU)]
    require(sum(p in CYCLE for p in same) == 6, 'fixed branch valid count')
    require(sum(p in CYCLE for p in both) == 4, 'double valid count')
    require(all(p in CYCLE for p in conditional), 'conditional legal count')
    require(score(same, NQ_LU) == 6 and score(both, NQ_LU) == 4, 'rivals')
    require(score(conditional, NQ_LU) == 10 and score(conditional, W_LU) == 9, 'transcription comparison')
    pairs = [p.split(':') for p in PAIRS]
    require(len(pairs) == 12 and all(p in CYCLE and q in CYCLE and double(p) == q for p, q in pairs), 'twelve explicit pairs')
    bases = [p for p, q in pairs]
    targets = [q for p, q in pairs]
    require(not set(bases) & set(targets), 'no reversed pairs in listed subset')
    for row, expected in ((bases, (10, 12)), (W_SPECIAL, (10, 12)), (NQ_SPECIAL, (9, 12))):
        require(all(p in CYCLE for p in row), 'special list legality')
        require((len(set(p[0] for p in row)), len(set(p[1] for p in row))) == expected, 'special list coverage')
    require(score(bases, W_SPECIAL) == 10 and score(bases, NQ_SPECIAL) == 9, 'do not conflate lists')
    forward = [('甲寅','乙卯'), ('庚申','辛酉')]
    require(all((CYCLE.index(q)-CYCLE.index(p))%60 == 1 and double(p) != q for p,q in forward), 'forward is adjacent, not double')
    require(all((CYCLE.index(p)-CYCLE.index(q))%60 == 59 for p,q in forward), 'reverse adjacency')
    # Counterexamples to silently choosing one textual variant from legality alone.
    require(all(p in CYCLE for p in ('丙辰','戊辰','乙未','己未','癸丑','己丑','己巳','乙巳')), 'variant legality')
    require(double('丙辰') == '辛酉' and double('戊辰') == '癸酉', 'different legal inputs give different results')
    print('PASS | full double 60 directed / 30 undirected; NQ fixed=6, double=4, conditional=10; W conditional=9')
    print('PASS | explicit pairs=12/12; distinct stems base/W/NQ=10/10/9; aligned inputs W/NQ=10/9')
    print('PASS | adjacent forward/reverse and competing legal variants preserved')

if __name__ == '__main__':
    check()
