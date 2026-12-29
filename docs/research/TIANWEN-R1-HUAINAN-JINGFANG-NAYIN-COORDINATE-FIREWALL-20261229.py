# -*- coding: utf-8 -*-
"""Bounded historical comparison; not a reconstruction of physical ancient pitch."""
from fractions import Fraction as F
from math import log2
from itertools import permutations

STEMS='甲乙丙丁戊己庚辛壬癸'
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
PILLARS=[STEMS[i%10]+BRANCHES[i%12] for i in range(60)]
ELEMENTS='金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水'
STANDARD=dict(zip(PILLARS,[e for e in ELEMENTS for _ in range(2)]))
TONE={'宮':'土','商':'金','角':'木','徵':'火','羽':'水'}
# Huainanzi, Tianwen xun, five explicitly stated day labels; no extrapolation.
HUAINAN=[('甲子','仲呂','徵'),('丙子','夾鐘','羽'),('戊子','黃鐘','宮'),('庚子','無射','商'),('壬子','夷則','角')]
# Later Hou Han shu, juan 91, first twelve rows in descending length order.
HIST=[('黃鐘',177147),('色育',176776),('執始',174762),('丙盛',172410),('分動',170089),('質末',167800),('大呂',165888),('分否',163654),('凌陰',161452),('少出',159280),('太蔟',157464),('未知',157134)]
N=3**11

def need(condition, message):
    if not condition:
        raise ValueError(message)

def main():
    need(len(PILLARS)==len(STANDARD)==60 and len(ELEMENTS)==30,'cycle')
    # Reuse established Shen Kuo model from repository 2026-12-14 report.
    sk={}
    for start in (0,30):
        for k in range(15):
            i=(start+8*k)%60
            for j in (i,i+1):
                need(PILLARS[j] not in sk,'duplicate')
                sk[PILLARS[j]]='金火木水土'[k//3]
    need(sk==STANDARD,'existing regression')
    observed={p:TONE[t] for p,l,t in HUAINAN}
    print('Huainanzi explicit rows: pillar, pitch-label, tone-label, tone-element, standard-nayin')
    for p,l,t in HUAINAN:
        print(p,l,t,TONE[t],sk[p])
    need(sum(observed[p]==sk[p] for p in observed)==2,'fixed-label comparison')
    # A one-to-one relabeling always can match these two bijective five-row sets;
    # this is not evidence of historical identity. For the pitch labels it cannot:
    # same Zi branch in Shen Kuo's branch-indexed pitch model gives one label.
    keys=list(TONE.values())
    perms=[dict(zip(keys,p)) for p in permutations(keys)]
    fits=[p for p in perms if all(p[sk[k]]==v for k,v in observed.items())]
    need(len(fits)==1 and len({l for p,l,t in HUAINAN})==5,'label control')
    print('fixed named-element matches: 2/5; posthoc bijections:',len(fits),'/120;',fits[0])
    # Modern rational model: keep each length in (N/2,N]; no claim of exact
    # historical rounding or tuning implementation. Up/down rules 4/3, 2/3.
    x=F(N); y=N; seq=[]
    for k in range(60):
        seq.append((k,x,y))
        d=2 if x*F(2,3)>F(N,2) else 4
        x*=F(d,3); y=y*d//3
    need(len({a for _,a,_ in seq})==60,'all 60 distinct')
    need(seq[0][1]==177147 and seq[1][1]==118098 and seq[2][1]==157464,'text anchors')
    need(seq[11][1]==131072 and seq[12][1]==F(524288,3),'twelfth-step')
    need(seq[12][1]/N==F(2**19,3**12),'comma')
    need(x/N==F(2**95,3**60),'sixty-step')
    need(x!=N,'not a closed length cycle')
    print('12-step length ratio',seq[12][1]/N,'pitch cents',1200*log2(float(N/seq[12][1])))
    print('60-step length ratio',x/N,'pitch cents',1200*log2(float(N/x)))
    sorted_rows=sorted(seq,key=lambda row:-row[1])[:12]
    d1=[]; d2=[]
    for (name,v),(k,a,b) in zip(HIST,sorted_rows):
        d1.append(v-int(a)); d2.append(v-b)
        print(name,'step',k,'text',v,'exact-floor',int(a),'sequential-floor',b,'residual',v-int(a))
    need(sum(v==0 for v in d1)==8 and max(map(abs,d1))==1,'historical sample residual')
    need(max(map(abs,d2))==22,'sequential rounding countermodel')
    print('PASS: old map regression, fixed-label disagreement, exact-ratio and bounded historical numeric comparisons.')

if __name__=='__main__':
    main()
