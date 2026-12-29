# -*- coding: utf-8 -*-
"""A bounded formal control on K3-437 p110's ten triples and Cai hour.
No inference of actual prediction, original author, or historical birth time.
"""
from collections import Counter
from itertools import permutations, product

STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
PILLARS = [STEMS[i % 10] + BRANCHES[i % 12] for i in range(60)]
# Transcription of the ten groups on the already archived p110, in column order.
ROWS = ['甲己辛','乙戊庚','丙辛癸','丁庚壬','戊癸乙','己壬甲','庚乙丁','辛甲丙','壬丁己','癸丙戊']

def need(test, msg):
    if not test:
        raise ValueError(msg)

def index(s):
    return STEMS.index(s)

def relation(a, b):
    """Modern reference-stem ten-god names, not a historical gloss."""
    a,b=index(a),index(b)
    d=(b//2-a//2)%5
    same=a%2==b%2
    return [('比肩','劫財'),('食神','傷官'),('偏財','正財'),('七殺','正官'),('偏印','正印')][d][0 if same else 1]

def is_he(a,b):
    return (index(a)-index(b))%10==5

def signs(row,k):
    return tuple(relation(row[k],row[j]) for j in range(3) if j!=k)

def idx(p):
    return PILLARS.index(p)

def same_xun(a,b):
    return idx(a)//10==idx(b)//10

def branch_he(a,b):
    return (BRANCHES.index(a[1])+BRANCHES.index(b[1]))%12==1

def hour(day, branch):
    return STEMS[(2*(index(day[0])%5)+BRANCHES.index(branch))%10]+branch

def month(year, branch):
    m=(BRANCHES.index(branch)-2)%12
    return STEMS[(2*(index(year[0])%5)+2+m)%10]+branch

def main():
    need(''.join(r[0] for r in ROWS)==STEMS, 'first column')
    need(len(set(ROWS))==10 and len(PILLARS)==60, 'input identity')
    need(all(len({r[0],r[1],r[2]})==3 for r in ROWS),'distinct stems')
    for r in ROWS:
        print(r, 'anchors:', *('/'.join(signs(r,k)) for k in range(3)),
              'combination:', ','.join(str(i+1)+str(j+1) for i,j in ((0,1),(0,2),(1,2)) if is_he(r[i],r[j])))
        need(signs(r,0)==('正財','正官'),'first anchor')
        need(signs(r,1)==('正官','食神'),'second anchor')
        need(signs(r,2)==('正財','偏印'),'third anchor')
        need(is_he(r[0],r[1])==(index(r[0])%2==0),'yang he')
        need(is_he(r[0],r[2])==(index(r[0])%2==1),'yin he')
        need(not is_he(r[1],r[2]),'companions same parity')
        need(index(r[1])%2==index(r[2])%2!=index(r[0])%2,'unique polarity anchor')
    # Exhaustive ordered triples, independent of the transcription.
    domain=list(product(STEMS, repeat=3))
    fc={''.join(r) for r in domain if signs(r,0)==('正財','正官')}
    oi={''.join(r) for r in domain if signs(r,0)==('正官','正印')}
    need(fc==set(ROWS),'complete modern FC output')
    need(not (set(ROWS)&oi),'no literal officer-seal first-anchor case')
    any_oi=[r for r in ROWS if any(set(signs(r,k))=={'正官','正印'} for k in range(3))]
    need(not any_oi,'no internal anchor supplies both')
    print('exact ordered wealth/officer set',len(fc),'of',len(domain),'; officer/seal overlap',len(any_oi))
    # Same order vs all permutations; identify roles from actual polarities/relations.
    for r in ROWS:
        hits=[p for p in permutations(r) if signs(p,0)==('正財','正官')]
        need(hits==[tuple(r)],'role identification')
    print('ten groups have unique FC ordered anchor among six permutations each')
    print('stem five-combination in first/second:',sum(is_he(r[0],r[1]) for r in ROWS),
          'first/third:',sum(is_he(r[0],r[2]) for r in ROWS))
    print('modern positive officer/positive seal model (not the old heading):', ' '.join(sorted(oi,key=lambda x:index(x[0]))))
    # Reuse prior 12-03 clock-time controls, not a fresh case or full rule for 六合官星格.
    for last in ('辛亥','辛巳'):
        p=['丁亥','壬寅','壬辰',last]
        need(all(x in PILLARS for x in p),'legal sexagenary labels')
        print('Cai variant', ' '.join(p),'month',month(p[0],p[1][1]),'hour',hour(p[2],last[1]),'xun start',','.join(PILLARS[10*(idx(x)//10)] for x in p))
        for i,j in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3)):
            print('  positions',i+1,j+1,'stem he',int(is_he(p[i][0],p[j][0])),'branch he',int(branch_he(p[i],p[j])),'same xun',int(same_xun(p[i],p[j])))
        need(month(p[0],p[1][1])==p[1], 'month control')
        need((hour(p[2],last[1])==last)==(last=='辛亥'), 'hour discriminator')
    print('PASS: original triplets, full 10^3 domain, role permutation and prior hour control.')

if __name__=='__main__':
    main()
