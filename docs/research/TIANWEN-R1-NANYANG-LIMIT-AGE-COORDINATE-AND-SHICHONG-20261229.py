# -*- coding: utf-8 -*-
"""Candidate controls: distinct ages, decade boundaries and history. No prediction."""
from itertools import product

BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
STEMS = '甲乙丙丁戊己庚辛壬癸'
PARAMS = list(product(range(2), range(1, 11)))  # k, s

def need(condition, message):
    if not condition:
        raise ValueError(message)

def step(age, k, s):
    if age < s:
        return None
    return (k + (age-s)//10) % 12

def interval(q, k, s):
    # All observed directed displacements are on the first circuit in this test.
    a = s+10*(q-k)
    return a, a+9

def offset_interval(age, q, k, s):
    lo, hi = interval(q,k,s)
    return lo-age, hi-age

def solutions(age, q, semantics='occupancy'):
    return [(k,s) for k,s in PARAMS if step(age,k,s)==q and
            (semantics=='occupancy' or (age-s)%10==0)]

def min_abs(lo, hi):
    return max(lo, -hi, 0)

def common_offset(rows,k,s):
    a=[offset_interval(age,q,k,s) for _,age,q in rows]
    lo,hi=max(x[0] for x in a),min(x[1] for x in a)
    return (lo,hi) if lo<=hi else None

def min_individual(rows):
    vals=[(max(min_abs(*offset_interval(age,q,k,s)) for _,age,q in rows),k,s) for k,s in PARAMS]
    best=min(x[0] for x in vals)
    return best,[(k,s) for d,k,s in vals if d==best]

def year_pillar(y):
    n=(y-1984)%60
    return STEMS[n%10]+BRANCHES[n%12]

def main():
    # Reuse the prior reading: tianwen-printed-ages-and-transit-lu, no new image readings.
    water=[('202R',32,4),('199R',37,4),('200R',60,5)]
    water33=[('202R',33,4),*water[1:]]
    gold=[('197R',64,6),('201R',66,7)]
    need(solutions(43,5)==[(1,1),(1,2),(1,3)],'Shi occupancy')
    need(solutions(43,5,'entry')==[(1,3)],'Shi exact boundary')
    need(solutions(44,5)==[(1,1),(1,2),(1,3),(1,4)],'Shi collapse to 44')
    need(all(step(44,k,s)==5 for k,s in solutions(43,5)),'Shi age overlap')
    print('Shi 43 occupancy / entry:',solutions(43,5),solutions(43,5,'entry'))
    print('Shi incorrectly substitute 44:',solutions(44,5))
    for name,rows,expected in [('water32',water,5),('water33',water33,4)]:
        need(not any(common_offset(rows,k,s) for k,s in PARAMS),'constant age offset')
        best,params=min_individual(rows)
        need(best==expected,name)
        print(name,'no common shift; minimum maximum individual shift:',best,params)
        print('  k=1,s=2:',[(n,interval(q,1,2),offset_interval(a,q,1,2)) for n,a,q in rows])
    need([(k,s) for k,s in PARAMS if all(step(a,k,s)==q for _,a,q in gold)]==[(1,5),(1,6)],'gold existing control')
    # Existing 196R month 12, Xu hour -> Mao life palace; Ciallo text Zige D=Shen.
    m=(1+12-BRANCHES.index('戌'))%12
    q=(BRANCHES.index('申')-m)%12
    need(BRANCHES[m]=='卯' and q==5,'Zige input-to-palace candidate')
    need(solutions(44,q)==[(1,1),(1,2),(1,3),(1,4)],'Zige occupancy')
    need(solutions(44,q,'entry')==[(1,4)],'Zige boundary')
    correct=[(k,s) for k,s in PARAMS if all(step(a,k,s)==n for _,a,n in [*gold,('196R',44,q)])]
    collapsed=[(k,s) for k,s in PARAMS if all(step(a,k,s)==n for _,a,n in [*gold,('196R',45,q)])]
    need(correct==[] and collapsed==[(1,5)],'false pooled gold consensus')
    print('gold Zige 44 vs 45; pooled candidates:',correct,collapsed)
    # Under male forward xiaoxian: Zi birth starts Xu; age 45 -> Wu.
    need(BRANCHES[(BRANCHES.index('戌')+45-1)%12]=='午','Zige small limit predicted position only')
    need(min_abs(*offset_interval(64,6,1,4))==1,'gold local offset')
    print('gold k=1,s=4:',[(n,interval(q,1,4),offset_interval(a,q,1,4)) for n,a,q in gold])
    # Under a 300 CE event-year assumption, conventional nominal age only.
    need(52-44==8 and year_pillar(300)=='庚申' and year_pillar(249)=='己巳' and year_pillar(257)=='丁丑','age chronology')
    for a in (52,44):
        birth=300-a+1
        print('nominal age',a,'birth year candidate',birth,year_pillar(birth))
    print('PASS: age semantics, common offset contradiction, bounded individual-offset test and historical age arithmetic.')

if __name__=='__main__':
    main()
