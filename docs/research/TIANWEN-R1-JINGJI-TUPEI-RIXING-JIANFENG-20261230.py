"""Conditionally replay two adjacent entries. Explicit checks survive -O."""
from collections import Counter
from itertools import product

STEMS = '甲乙丙丁戊己庚辛壬癸'
Z = '子丑寅卯辰巳午未申酉戌亥'
# Reading hypothesis only. 虎 -> 寅; no extra branch assigned to 狼.
VERSE = ('未', '寅', '申戌', '酉', '午', '辰', '亥', '丑', '子', '卯')
# Order in the images, not the numerical order of the sexagenary cycle.
PAIRS = dict(zip('子午寅申辰戌', ('辰戌', '戌辰', '午申', '子寅', '申午', '寅子')))
OCR = ('辰戌', '戌辰', '申寅', '寅申', '午子', '子午')


def need(value, msg):
    if not value:
        raise ValueError(msg)


def relation(x, m):
    return {0: 'same', 4: 'trine', 8: 'trine', 6: 'opposed'}.get((m-x) % 12, 'other')


def compute(i):
    b, s = i % 12, i % 10
    sign = 1 if s % 2 == 0 else -1
    h = (i - s) % 12
    # Walk and stop on the first matching stem. Different from matching the whole day.
    walk = next((b + sign*k) % 12 for k in range(60) if k % 10 == s)
    a = (b + sign*s) % 12
    need(a == walk and h == (b-s) % 12, 'origin')
    need((a-h) % 12 == (0,0,4,0,8,0,0,0,4,0)[s], 'offset')
    return a, (b + sign*(s+1)) % 12, (b+s) % 12, h, (b+sign*i) % 12


def compare(x, y):
    same = sum(a == b for a, b in zip(x, y))
    trine = sum((a-b) % 4 == 0 for a, b in zip(x, y))
    observations = [(relation(x[i], m), relation(y[i], m))
                    for i, m in product(range(60), range(12))]
    return (same, trine, sum(a == b for a,b in observations),
            sum((a == 'other') == (b == 'other') for a,b in observations))


def main():
    a, shifted, forward, head, whole = zip(*(compute(i) for i in range(60)))
    need(Counter(a) == {b:10 for b in range(0,12,2)}, 'even')
    need(Counter(shifted) == {b:10 for b in range(1,12,2)}, 'odd')
    need(Counter(whole) == {0:40,4:10,8:10}, 'full pillar')
    need(all(len(set(a[s::10])) == 6 for s in range(10)), 'no fixed stem lookup')
    need((Z[a[0]], Z[a[10]], Z[whole[10]]) == ('子', '戌', '申'), '甲子 / 甲戌')
    scores = [compare(a, x) for x in (shifted, forward, head, whole)]
    need(scores == [(0,0,240,240),(30,30,540,600),(42,60,648,684),
                    (10,30,460,560)], scores)
    verse = [STEMS[i%10] + Z[i%12] + '→' + Z[a[i]] for i in range(60)
             if Z[a[i]] in VERSE[i%10]]
    need(len(verse) == 6, verse)
    for start, (j, f) in PAIRS.items():
        h = Z.index(start)
        need((Z.index(j),Z.index(f)) == ((h+4)%12, (10-h)%12), start)
    opposed = lambda seq: sum((Z.index(j)-Z.index(f)) % 12 == 6 for j,f in seq)
    need((opposed(PAIRS.values()),opposed(OCR)) == (2,6), 'opposition')
    need(sum(p == q for p,q in zip(PAIRS.values(),OCR)) == 2, 'OCR pairs')
    conditional = [sum(Z[x] == PAIRS[Z[h]][k] for x,h in zip(a, head)) for k in (0,1)]
    need(conditional == [12,0], 'only if same day xun')
    print('PASS', scores, verse, conditional)


if __name__ == '__main__':
    main()
