# -*- coding: utf-8 -*-
"""Candidate comparison of transmitted nine-palace labels, age anchors and directions.
No inference of efficacy, clinical use, lineage or production rules.
"""
from collections import Counter

PALACE = {1:'坎', 2:'坤', 3:'震', 4:'巽', 5:'中', 6:'乾', 7:'兌', 8:'艮', 9:'離'}
NAMES = ('一吉','二宜','三生','四殺','五鬼','六害','七傷','八難','九厄')
# The received 選擇要略/中 age lists, not a facsimile transcription.
# None marks an unreadable numeral; do not repair or add absent entries.
ROWS = {
 1: ([3,12,20,30,39,48,57,66,75,84,93], [2,11,20,29,38,47,56,65,74,83,92]),
 2: ([4,13,20,31,40,49,58,67,76,85,94], [1,10,19,28,37,46,55,64,75,82,91]),
 3: ([5,14,23,None,41,50,59,None,77,86,95], [9,18,27,36,45,54,63,72,81,90]),
 4: ([6,15,24,33,42,51,60,69,78,87,96], [8,17,26,35,44,53,62,71,80,89,98]),
 5: ([7,16,25,34,42,52,61,70,79,88,97], [7,16,25,34,43,52,None,70,79,88,97]),
 6: ([8,17,26,35,44,53,62,71,80,89,98], [6,15,24,33,42,51,60,69,78,87,96]),
 7: ([9,18,27,36,45,54,63,72,81,90,99], [5,14,23,32,41,50,59,68,77,86,95]),
 8: ([1,10,19,28,37,46,55,64,73,82,91], [4,13,22,31,40,49,58,67,76,85,94]),
 9: ([2,11,20,29,38,47,56,65,74,83,92], [3,12,20,30,39,48,57,66,75,84,93]),
}
# 選擇要略 explicit prose: male Kun (2), reverse; female Gen (8), forward.
SELECT_PROSE = ((2,-1),(8,1))
# As labelled in its tabular lists, the opposite assignment is a candidate.
SELECT_TABLE = ((8,1),(2,-1))
# 中天太極紫微數秘訣: male Zhen (3), explicit male progression forward;
# female Kun (2) forward is a conditional punctuation/reading of the received text.
ZHONGTIAN = ((3,1),(2,1))
# Explicit sequence age 1..10; five says 無 (no palace specified in the sequence).
ZHONGTIAN_MALE = [3,4,5,6,None,8,9,1,2,3]


def need(condition, message):
    if not condition:
        raise ValueError(message)


def walk(age, start, direction):
    need(age >= 1 and start in PALACE and direction in (-1, 1), 'domain')
    return (start - 1 + direction*(age-1)) % 9 + 1


def score(model, sex=None):
    result = Counter()
    failures=[]
    for palace, rows in ROWS.items():
        for k, ages in enumerate(rows):
            if sex is not None and k != sex:
                continue
            for age in ages:
                if age is None:
                    result['unread']+=1
                    continue
                result['n']+=1
                target=walk(age,*model[k])
                result['match']+=int(target==palace)
                if target!=palace:
                    failures.append((k,palace,age,target))
    return dict(result), failures


def main():
    need(len(NAMES)==9 and len(PALACE)==9, 'nine labels')
    for label, model in [('選擇要略正文',SELECT_PROSE),('互換性別的正文模型',SELECT_TABLE),('中天受讀條件模型',ZHONGTIAN)]:
        s,f=score(model)
        print(label, s, 'male',score(model,0)[0], 'female',score(model,1)[0])
        if model==SELECT_TABLE:
            print('unmatched entries (sex 0/1, stated palace, age, calculated palace):',f)
    print('unknown slots:',sum(age is None for rows in ROWS.values() for r in rows for age in r),'; absent F row 3 age 99 not supplied')
    need(score(SELECT_TABLE)[0]['n']==194, 'literal numeric rows')
    need(score(SELECT_TABLE)[0]['match']==189, 'swap model fit')
    # Exactly enumerate all 18 one-step cyclic models per sex; rank by observed records.
    for sex in (0,1):
        ranked=[]
        for start in PALACE:
            for d in (-1,1):
                model=((start,d),(start,d))
                s,_=score(model,sex)
                ranked.append((s.get('match',0),start,d))
        ranked.sort(reverse=True)
        print('best cyclic models',sex, ranked[:3])
        need(ranked[0][1:]==SELECT_TABLE[sex] and ranked[0][0]>ranked[1][0], 'unique best within 18 models')
    # Prose age examples explicitly print M23 in Dui7 and F23 in Zhen3.
    need(walk(23,*SELECT_PROSE[0])==7 and walk(23,*SELECT_PROSE[1])==3,'prose 23-year examples')
    need(walk(23,*SELECT_TABLE[0])==3 and walk(23,*SELECT_TABLE[1])==7,'table 23-year examples')
    # Flying the stated age god to palace 5, then advancing physical and label indices.
    # The physical palace of the label five is the ordinary opposition 10-n for outer palaces.
    for n in PALACE:
        target=walk(1+(5-n)%9,5,1)
        need(target==10-n,'opposition under this label-flight model')
    print('prose age23 palace/target male',7,10-7,'female',3,10-3)
    # This is a text model, not a health recommendation.
    n=sum(x is not None for x in ZHONGTIAN_MALE)
    m=sum(x is not None and walk(i,*ZHONGTIAN[0])==x for i,x in enumerate(ZHONGTIAN_MALE,1))
    need(m==n==9,'Zhongtian male sequence')
    print('中天明列男歲9/9; 5歲無 not replaced; hypothetical cyclic value',walk(5,*ZHONGTIAN[0]))
    for sex in (0,1):
        print('age 1..9',sex, '中天',[walk(i,*ZHONGTIAN[sex]) for i in range(1,10)],'選正文',[walk(i,*SELECT_PROSE[sex]) for i in range(1,10)],'選表模型',[walk(i,*SELECT_TABLE[sex]) for i in range(1,10)])
    # Day-reference unrelated: Luoluozifu Li commentary gives a different natal/Yuan anchor.
    # If one assumes age 1 in palace 1, neither plain yearly +/-1 yields 5 at age 34.
    a,b=(walk(34,1,d) for d in (-1,1))
    need((a,b)==(4,7),'conditional 34-year countermodel')
    print('珞琭子 age34, assumed age1 palace1: reverse',a,'forward',b,'; neither 5')
    print('PASS: bounded received-text comparison, not a historical identity claim.')

if __name__=='__main__':
    main()
