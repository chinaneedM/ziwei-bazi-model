# -*- coding: utf-8 -*-
"""Received-text checks. No claim of marriage, health, or prediction efficacy."""
from itertools import accumulate, product
from operator import xor
from collections import Counter

# Bit 0 = bottom line, bit 2 = top line; yang=1, yin=0.
GUA = {'乾':7, '兑':3, '离':5, '震':1, '巽':6, '坎':2, '艮':4, '坤':0}
LUO = {1:2,2:0,3:1,4:6,6:7,7:3,8:4,9:5}
INV = {v:k for k,v in GUA.items()}
FLIPS = [4,2,1,2,4,2,1,2]
MASKS = list(accumulate(FLIPS, xor))
LABELS = ['生氣','天醫','絶體','遊魂','五鬼','福德','絶命','歸魂']
# Received Wikisource text, not a physical-folio transcription.
ROWS = [
 [14,28,39,41,67,76,28,93],
 [18,24,36,42,63,79,81,97],
 [19,26,34,43,62,78,87,91],
 [16,29,38,47,61,74,83,97],
 [17,23,32,46,64,71,89,98],
 [13,27,31,49,68,72,86,94],
 [12,21,37,48,69,73,84,96],
 [11,22,33,44,66,77,88,99],
]
STEMS='甲乙丙丁戊己庚辛壬癸'
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
PILLARS=[STEMS[i%10]+BRANCHES[i%12] for i in range(60)]

def need(v, msg):
    if not v: raise ValueError(msg)

def wrap(n): return (n-1)%9+1

def path(g): return [INV[GUA[g]^m] for m in MASKS]

def main():
    need(MASKS == [4,6,7,5,1,3,2,0], 'flip masks')
    need(len(set(MASKS))==8, 'closed 8-state single-bit path')
    for g in GUA:
        seq=path(g)
        need(len(set(seq))==8 and seq[-1]==g, 'all eight base trigrams')
    expected=['离','乾','巽','艮','坤','坎','兑','震']
    need(path('震')==expected,'Li example')
    # Li / Tan received commentaries' 大過 and 同人 examples.
    need(path('巽')[:5]==['坎','坤','震','兑','乾'],'Daguo passage')
    need(path('乾')[:7]==['兑','震','坤','坎','巽','艮','离'],'Tongren passage')
    print('Li example: 震 ->', ' '.join(path('震')))
    print('Masks (bottom bit 0):', MASKS)
    expected_pairs={(a,b): LABELS[MASKS.index(x^y)] for a,x in LUO.items() for b,y in LUO.items()}
    need(len(expected_pairs)==64,'8x8 ordered pairs')
    observed=Counter()
    bad=[]
    for label,row in zip(LABELS,ROWS):
        for code in row:
            pair=divmod(code,10); observed[pair]+=1
            if expected_pairs[pair]!=label: bad.append((pair,label,expected_pairs[pair]))
    dup=sorted((k,n) for k,n in observed.items() if n>1)
    missing=sorted(set(expected_pairs)-set(observed))
    need(dup==[((2,8),2),((9,7),2)],'duplicate pair')
    need(missing==[(8,2),(9,2)],'missing pair')
    need(bad==[((9,7),'遊魂','天醫')],'classification mismatch')
    print('received 64 entries; distinct',len(observed),'duplicates',dup,'missing',missing,'mislabel',bad)
    # Hypothetical two substitutions, not assertions about the printed characters.
    revised=[r.copy() for r in ROWS]
    revised[0][6]=82; revised[3][7]=92
    need(all(expected_pairs[divmod(n,10)]==label for label,row in zip(LABELS,revised) for n in row),'candidate table')
    need(len({n for row in revised for n in row})==64,'candidate bijection')
    # The later Qing text explicitly describes the old male-only phase shift.
    old={'M':(7,1,4),'F':(5,2,8)}
    new={'M':(1,4,7),'F':(5,2,8)}
    def palace(table,sex,era,j):return wrap(table[sex][era]+(-1 if sex=='M' else 1)*j)
    for sex in ('M','F'):
        delta=Counter((palace(old,sex,e,j)-palace(new,sex,e,j))%9 for e,j in product(range(3),range(60)))
        need(delta==({6:180} if sex=='M' else {0:180}),'phase difference')
        print('old minus corrected',sex,dict(delta))
    examples=[('M',1,'癸亥',5),('F',2,'甲子',8),('M',1,'戊午',1),('F',1,'壬戌',6),('F',1,'癸亥',7),('M',2,'戊辰',9),('F',2,'庚午',5)]
    for sex,e,p,target in examples:
        need(palace(old,sex,e,PILLARS.index(p))==target,'Yaolue explicit natal example')
    print('Yaolue named natal examples:',len(examples),'matched')
    # Compare the two early single-flip labels with the prior Japanese wooden-slip study:
    # 乾->兑 is 生氣, 乾->离 絶命; bottom flip 乾->巽 is 五鬼 here, 禍害 there.
    need(expected_pairs[(6,7)]=='生氣' and expected_pairs[(6,9)]=='絶命' and expected_pairs[(6,4)]=='五鬼','older relation comparison')
    print('PASS; same mathematical operations do not establish a direct historical transmission.')

if __name__=='__main__': main()
