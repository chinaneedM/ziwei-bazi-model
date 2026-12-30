"""南阳堂庚年图，摹录与几何对照。无参只需标准库。"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path

P=Path(__file__)
D=json.loads(P.with_name(P.stem+'-evidence.json').read_text(encoding='utf-8'))
S='甲乙丙丁戊己庚辛壬癸'
B='子丑寅卯辰巳午未申酉戌亥'
H='紫机日武同廉府阴贪巨相梁杀破'
G=[S[i%10]+B[i%12] for i in range(60)]
X='禄权科忌'


def ck(ok,where):
    if not ok:
        raise ValueError(where)


def headings():
    years=D['years']
    expected=[f'{193+(i+1)//2}'+('R' if i%2 else 'L') for i in range(114)]
    ck(list(years)==expected and all(v in G for v in years.values()),'题年与图号')
    hist=Counter(v[0] for v in years.values())
    ck([hist[k] for k in S]==[17,9,13,10,8,12,15,9,11,10],hist)
    ck([k for k,v in years.items() if v[0]=='庚']==list(D['geng']),'selection')
    for k,to,a in [('215L','壬子',52),('216L','壬戌',51),('228R','己卯',45),
                   ('200L','乙丑',76),('224L','辛巳',52),('224R','壬子',53)]:
        ck(G[(G.index(years[k])+a-1)%60]==to,k)
    ck(G[(G.index(years['200L'])+73-1)%60]=='壬戌','X206R')
    ck(D['X']['206R'][1:3]==['乙丑','七十三'],'X')
    print('114图  庚年',hist['庚'],dict(sorted(Counter(v for v in years.values() if v[0]=='庚').items())))


def circle(z):
    return dict(zip(H,[B[(z+a)%12] for a in (0,-1,-3,-4,-5,-8)]+
                      [B[(4-z+b)%12] for b in (0,1,2,3,4,5,6,10)],strict=True))


ALL=[circle(i) for i in range(12)]


def predict(hyp,row):
    return ''.join(row[c] for c in hyp)


def inverse(words,n):
    # Unknown anchor may vary by diagram. The star names and order are shared.
    return [''.join(t) for t in permutations(H,n)
            if words <= {predict(t,row) for row in ALL}]


def audit():
    rows=D['geng']
    ck(len(rows)==15,'records')
    plain={k:''.join(d[x] for x in X) for k,d in rows.items() if all(len(d[x])==1 for x in X)}
    ck(set(rows)-set(plain)=={'200L','224L'},'exceptions')
    ck(len(set(plain.values()))==8,'patterns')
    ck([sum(len(d[x]) for d in rows.values()) for x in X]==[14,15,16,14],'marks')
    fixed={k:ALL[B.index(d['紫微'])] for k,d in rows.items()}
    for name,expect in [('日武同相',[14,15,14,14]),('日武阴同',[14,15,3,0]),
                        ('日武府同',[14,15,0,0]),('日武同阴',[14,15,14,0])]:
        cnt=[sum(fixed[k][s]==d[x] for k,d in rows.items() if len(d[x])==1) for s,x in zip(name,X)]
        ck(cnt==expect,(name,cnt))
        print(name,'单标宫相符',cnt,'/ [14,15,14,14]')
    ck({k for k,v in fixed.items() if v['阴']==v['同']}=={'195R','206R','224R'},'同阴同宫')
    ck({k for k,d in rows.items() if fixed[k]['同'] in d['科']}==set(rows),'包含')
    ck({k for k,d in rows.items() if fixed[k]['相'] in d['忌']}==set(rows)-{'200L'},'忌')
    ck(fixed['224L']['阴']=='辰' and fixed['224L']['日']=='戌','几何而非释字')
    unique={v[-2:] for v in plain.values()}
    ck({(B.index(k)+B.index(j))%12 for k,j in unique}=={3},'科忌')
    ck([(B.index(k)+B.index(rows['224L']['忌']))%12 for k in rows['224L']['科']]==[3,5],'双科')
    for pair,s in [('同相',3),('阴同',0),('府同',11),('同阴',0)]:
        ck({sum(B.index(x) for x in predict(pair,r))%12 for r in ALL}=={s},pair)
    pairs=inverse(unique,2)
    full=inverse(set(plain.values()),4)
    ck(set(pairs)==set('机府 日贪 武巨 同相 府机 贪日 巨武 相同'.split()),pairs)
    ck(set(full)==set('日武同相 贪阴府机 相巨贪日 梁相巨武 杀梁相同'.split()),full)
    survivors={k:[t for t in full if predict(t,fixed[k])==p] for k,p in plain.items()}
    ck({k for k,l in survivors.items() if len(l)>1}=={'210L','245L'},survivors)
    ck([t for t in full if all(t in l for l in survivors.values())]==['日武同相'],'restore')
    ck({t:''.join(B[i] for i,r in enumerate(ALL) if predict(t,r)==predict('日武同相',r))
        for t in full if t!='日武同相'}=={'贪阴府机':'','相巨贪日':'','梁相巨武':'子午','杀梁相同':''},'anchor ambiguity')
    # Sensitivity to repeated evidence, deletion and disallowing a single-valued mark.
    ck([t for t in full if t[:2]=='日武']==['日武同相'],'fixed first two')
    # Re-check all 14P4 assignments with fixed anchors, without the five-tuple prefilter.
    # A tuple fitting 12 of 13 could survive deleting the mismatched diagram.
    almost=[]
    for trial in permutations(H,4):
        misses=0
        for k,p in plain.items():
            if predict(trial,fixed[k])!=p:
                misses+=1
                if misses>1:
                    break
        if misses<2:
            almost.append((''.join(trial),misses))
    ck(almost==[('日武同相',0)],almost)
    ck({k for k in plain if len(survivors[k])>1}=={k for k in plain if rows[k]['紫微']=='午'},'tie')
    print('不知紫微时',pairs,full,'恢复各图紫微后 日武同相')
    print('224L',rows['224L'],'200L',rows['200L'])


def files(root):
    for k,o in D['pages'].items():
        f=root/k
        ck(f.stat().st_size==o['size'] and sha256(f.read_bytes()).hexdigest()==o['sha256'],k)
    ck(len(D['pages'])==62,'files')
    print('61 JPEG + 1 PDF verified')


if __name__=='__main__':
    cli=ArgumentParser()
    cli.add_argument('--dir',type=Path)
    args=cli.parse_args()
    headings()
    audit()
    if args.dir:
        files(args.dir)
