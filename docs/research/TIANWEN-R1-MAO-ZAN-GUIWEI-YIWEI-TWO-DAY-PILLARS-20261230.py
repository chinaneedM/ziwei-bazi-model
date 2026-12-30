"""茅状元两日四读。只测书影摘字的相容性，不作人物或盘法裁定。"""
from argparse import ArgumentParser
from datetime import date
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

P = Path(__file__)
D = json.loads(P.with_name(P.stem+'-evidence.json').read_bytes())
B = '子丑寅卯辰巳午未申酉戌亥'
T = '甲乙丙丁戊己庚辛壬癸'
G = [T[i%10]+B[i%12] for i in range(60)]
C = D['calendar']


def check(x, why):
    if not x:
        raise ValueError(why)


def verify(args):
    if args.dir:
        for k,v in D['sources'].items():
            check(sha256((args.dir/k).read_bytes()).hexdigest()==v['sha256'],k)
        print(len(D['sources']),'source files OK')
    if args.table:
        table=args.table.read_bytes()
        check(sha256(table).hexdigest()==C['sha256'],'table')
        s=table.decode()
        for key in ('ChineseToGregorian','calendricalSolarTerms'):
            i=s.index('[',s.index('function '+key+'()'))
            v=json.loads(s[i:s.index('];}',i)+1])
            if key=='ChineseToGregorian':
                check(v[1509+105]==C[key],key)
            else:
                check({y:v[int(y)+105] for y in C[key]}==C[key],key)
        print('calendar OK')
    e=D['previous']
    raw=P.with_name(e['file']).read_bytes()
    check(sha256(raw).hexdigest()==e['sha256'],'previous')
    return json.loads(raw)


def month(y,b):
    k=(B.index(b)-2)%12
    return T[(2*T.index(y[0])+2+k)%10]+b


def hour(d,b):
    return T[(2*T.index(d[0])+B.index(b))%10]+b


def ok(x):
    return x[:2] in G and month(x,x[3])==x[2:4]


def legal(x):
    return ok(x) and x[4:6] in G and hour(x[4:],x[7])==x[6:]


def inspect():
    for i,t in enumerate(T):
        for k in range(12):
            check(month(t,B[(k+2)%12])==G[(G.index('丙戊庚壬甲'[i%5]+'寅')+k)%60],t)
            check(hour(t,B[k])==G[(G.index('甲丙戊庚壬'[i%5]+'子')+k)%60],t)
    check((hour('乙未','申'),hour('癸未','申'))==('甲申','庚申'),'申')
    seen=set()
    for k,v in D['group']['rows'].items():
        pairs=v.split()
        check(all(len(a)==4 for a in pairs) and len(set(pairs))==len(pairs),k)
        if k in D['full']:
            check(pairs[0]+D['group']['dayHour']==D['full'][k],k)
        seen.add(pairs[0])
        unclear=[x for x in pairs if '？' in x]
        bad=[x for x in pairs if x not in unclear and not ok(x)]
        target=[x for x in ('己巳癸未','乙巳癸酉','甲午癸未') if x in pairs]
        check(bad==target and len(unclear)==int(k=='hq45.jpg'),k)
        check(len(pairs)==(6 if k.startswith(('mh','nh')) else 7 if k=='gj94.jpg' else 9),k)
        print(k,len(pairs)-len(bad)-len(unclear),'/',len(pairs)-len(unclear),bad,unclear)
    check(seen=={t+'巳癸'+z for t in '乙己' for z in '未酉'},seen)
    check({s for s in seen if ok(s)}=={'乙巳癸未','己巳癸酉'},seen)
    for word,target in [('己巳癸未',{'乙巳癸未','己巳辛未','己巳癸酉'}),
                        ('甲午癸未',{'庚午癸未','甲午辛未','甲午癸酉'})]:
        near={a+b for a,b in product(G,repeat=2) if ok(a+b)
              and sum(x!=y for x,y in zip(a+b,word))==1}
        check(near==target,near)
        print(word,sorted(near))
    for k,v in D['controls'].items():
        if k=='order':
            continue
        valid=[legal(x) for x in v]
        want={'06599.pdf 65':[False,False,True],'35296.pdf 73–74':[False,True,True],
              '35296.pdf 103–104':[True,True,False]}.get(k,[True]*3)
        check(valid==want,(k,valid))
        print(k,valid)
    check([legal(D['print'][k]) for k in ('ncl-65.jpg','46443.pdf 54','35296.pdf 73')]
          ==[True,True,False],'印')


def jd(y,j):
    check(y!=1582,y)
    if y>1582:
        return date(y,1,1).toordinal()+1721424+j
    # Julian, January 1 = 1
    yy=y+4799
    return j+(153*10+2)//5+365*yy+yy//4-32083


def day(y,k):
    return G[(jd(y,k)+49)%60]


def term(y,n):
    v=C['calendricalSolarTerms'][str(y)]
    j=v[0]+14*n+sum(v[1:n+1])
    w=((y-1384)*3652425+550375)%600000
    s=w+Fraction(3652425,24)*(n+1)
    check(G[(s//10000)%60]==day(y,j),(y,n,j,s))
    return j


def screen():
    years=[y for y in range(1368,1645) if G[(y-4)%60] in ('己巳','乙巳','己酉')]
    check(sorted(map(int,C['calendricalSolarTerms']))==years,'years')
    full={}
    edges=[]
    for y in years:
        a=G[(y-4)%60]
        j=12 if a=='乙巳' else 16
        lo,hi=term(y,j),term(y,j+2)
        mo=month(a,'未' if j==12 else '酉')
        for k in range(lo,hi+1):
            d=day(y,k)
            if d not in ('癸未','乙未'):
                continue
            if k in (lo,hi):
                edges.append((y,k,d))
                continue
            key=a+mo+d+hour(d,'申')
            check(legal(key),key)
            full.setdefault(key,[]).append((y,k))
    print(full,edges)
    check(full=={'己酉癸酉癸未庚申':[(1369,265),(1429,250),(1609,275)],
                 '己酉癸酉乙未甲申':[(1429,262),(1489,247)],
                 '己巳癸酉癸未庚申':[(1449,265),(1509,250)],
                 '己巳癸酉乙未甲申':[(1509,262),(1569,247)],
                 '乙巳癸未癸未庚申':[(1485,196),(1545,181)],
                 '乙巳癸未乙未甲申':[(1485,208),(1545,193)]},full)
    check(edges==[(1605,188,'乙未')],edges)


def cross(prev):
    t=C['ChineseToGregorian']
    check(t==prev['calendar']['ChineseToGregorian'] and t[14]==9,t)
    y,age,m,d=prev['Jiajing17']['read']
    check((y-age+1,m,d)==(1509,9,6),'科录')
    check(prev['A239L']['date']==['己巳',8,23,'申'],'命图')
    limits=[term(1509,i) for i in (12,14,16,18,20)]
    check(limits==[179,209,240,270,300],limits)
    check([day(1509,i) for i in [t[8],t[9],t[13],t[10]]]==
          [prev['wuzong'][str(n)] for n in range(53,57)],'朔')
    for k,want in [(t[7]+4,'己巳辛未乙未甲申'),(t[8]+22,'己巳癸酉癸未庚申'),
                   (t[9]+5,'己巳癸酉乙未甲申'),(t[13]+5,'己巳甲戌乙丑甲申')]:
        slot=next(z for z,a,b in zip('未申酉戌',limits,limits[1:]) if a<k<b)
        dd=day(1509,k)
        result='己巳'+month('己巳',slot)+dd+hour(dd,'申')
        check(result==want and legal(result),result)
        print(k,date.fromordinal(jd(1509,k)-1721425).isoformat(),result)
    check([k for k in range(limits[0]+1,limits[-1]) if day(1509,k)=='乙未']==[202,262],'60')


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--dir',type=Path)
    parser.add_argument('--table',type=Path)
    prev=verify(parser.parse_args())
    inspect()
    screen()
    cross(prev)
