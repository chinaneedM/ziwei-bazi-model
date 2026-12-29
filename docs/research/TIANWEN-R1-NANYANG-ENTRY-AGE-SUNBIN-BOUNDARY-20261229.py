# -*- coding: utf-8 -*-
"""Candidate-only comparison of entry-age wording and ten-year limits."""
from itertools import product

STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
NAYIN = '金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水'
PILLARS = [STEMS[i%10]+BRANCHES[i%12] for i in range(60)]
PARAMS = list(product(range(2), range(1,11)))
# Selected readable clauses explicitly pairing a large-limit entry verb and an age.
# This is NOT an exhaustive census of the volume or independent manuscripts.
EXPLICIT = [
    ('端木赐',5,35,51), ('子羔',4,44,59), ('孙膑',4,75,98),
    ('陈平',3,73,129), ('汉光武',4,54,394), ('王莽',3,53,402),
    ('石崇',3,43,621), ('范丹',5,75,629),
]
IMPLICIT = [('车明',4,54,636)]
# OCR-uncertain readings excluded from primary tally.
UNCERTAIN = [('伍明辅',2,62,114),('赵奢',4,34,324)]

def need(x, why):
    if not x:
        raise ValueError(why)

def q(age,k,s):
    return (k+(age-s)//10)%12 if age>=s else None

def solutions(age,step,entry=False):
    return [(k,s) for k,s in PARAMS if q(age,k,s)==step and
            (not entry or (age-s)%10==0)]

def ming(month,hour):
    return (1+month-hour)%12

def palace_pillar(year_stem,p):
    first=(2*(year_stem%5)+2)%10  # five-tiger starting stem at Yin
    return STEMS[(first+(p-2)%12)%10]+BRANCHES[p]

def main():
    need(len(NAYIN)==30 and len(set(PILLARS))==60,'sexagenary table')
    matches=[name for name,j,a,_ in EXPLICIT if (a-j)%10==0]
    mismatches=[name for name,j,a,_ in EXPLICIT if (a-j)%10!=0]
    need(len(matches)==7 and mismatches==['孙膑'],'bounded sample')
    print('Explicit selected age/entry clauses:',len(matches),'/',len(EXPLICIT),'mismatch:',mismatches)
    print('Implicit only:',IMPLICIT,'OCR-uncertain only:',UNCERTAIN)
    # 198L: earlier image record, not a fresh image reading in this work.
    by,ey,age,month,hour='甲辰','戊午',75,9,BRANCHES.index('寅')
    need((PILLARS.index(ey)-PILLARS.index(by))%60==(age-1)%60,'inclusive year count')
    m=ming(month,hour)
    pp=palace_pillar(STEMS.index(by[0]),m)
    need(BRANCHES[m]=='申' and pp=='壬申' and NAYIN[PILLARS.index(pp)//2]=='金','gold bureau / palace')
    # Tianluo=Chen, from same edition v5 L100/L106. Small limit for birth-Chen starts Xu.
    d=BRANCHES.index('辰'); small=(BRANCHES.index('戌')+age-1)%12
    need(BRANCHES[small]=='子','small-limit branch')
    step=(d-m)%12
    allowed=solutions(age,step); exact=solutions(age,step,True)
    need(step==8 and allowed==[(1,s) for s in range(1,6)] and exact==[(1,5)],'Sun Bin conditions')
    need(q(age,1,4)==8 and q(74,1,4)==8 and q(75,1,5)==8,'two candidate readings')
    print('198L conditional:',by,ey,age,'M',BRANCHES[m],pp,'D',BRANCHES[d],'S',BRANCHES[small])
    print('Sun Bin occupancy:',allowed,'strict entry:',exact,'s4 interval:74..83','s5 interval:75..84')
    # 196R identity/large limit remains conditional, as previous report.
    z_m=ming(12,BRANCHES.index('戌'))
    z_step=(BRANCHES.index('申')-z_m)%12
    z_occ=solutions(44,z_step); z_entry=solutions(44,z_step,True)
    need(z_m==BRANCHES.index('卯') and z_step==5,'196R conditional input')
    need(z_entry==[(1,4)],'Zigao exact')
    common=sorted(set(z_occ)&set(allowed)); common_strict=sorted(set(z_entry)&set(exact))
    need(common==[(1,s) for s in range(1,5)] and not common_strict,'pooled conditional test')
    print('196R + 198L occupancy:',common,'strict entry:',common_strict)
    # A separate Jinshi example v6 L798-800: 29/30 share D=Chen, S=Yin/Mao.
    a,b=29,30; S1,S2=BRANCHES.index('寅'),BRANCHES.index('卯')
    inferred_start=(S1-(a-1))%12
    need(inferred_start==BRANCHES.index('戌') and (inferred_start+b-1)%12==S2,'two-year small limit')
    need(q(a,1,3)==q(b,1,3)==3,'same decade conditional')
    print('Jinshi text-only: forward start Xu, group Shen/Zi/Chen; 29/30 share decade for s3.')
    print('PASS: phase congruence and conditional same-bureau model controls; no physical folio adjudication.')

if __name__=='__main__':
    main()
