"""状元图考同幅十六格，节日与科录分验。仅用标准库。"""
from argparse import ArgumentParser
from datetime import date
from fractions import Fraction
from hashlib import sha256
from itertools import permutations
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
    # Index 0 refers to the winter solstice preceding January.
    shift,i=divmod(n,24)
    v=C['calendricalSolarTerms'][str(y+shift)]
    k=v[0]+14*i+sum(v[1:i+1])+jd(y+shift,1)-jd(y,1)
    w=(y-1384)*3652425+550375
    check(G[((w+Fraction(3652425,24)*(n+1))//10000)%60]==day(y,k),(y,n,k))
    return k


def lunar(y,k):
    t=C['ChineseToGregorian'][str(y)]
    check(t[1]<=k<t[1]+t[15],(y,k))
    start,i=max((v,i) for i,v in enumerate(t[1:14],1) if v<=k)
    return ('閏'+str(t[14]) if i==13 else str(i))+'/'+str(k-start+1)


def lunar_day(y,m,d):
    t=C['ChineseToGregorian'][str(y)]
    check(t[0]==y and (m!=13 or t[14]==12),t)
    k=t[m]+d-1
    check(lunar(y,k)==('閏12' if m==13 else str(m))+'/'+str(d),(y,m,d))
    return k


def solar_month(y,k):
    i=next(j for j in range(2,26,2) if term(y,j)<k<term(y,j+2))
    return month(G[(y-4)%60],B[(i//2+1)%12])


def hit(y,x):
    i=2+2*((B.index(x[3])-2)%12)
    a,b=term(y,i),term(y,i+2)
    check(30<=b-a<=31 and x[4:6] not in (day(y,a),day(y,b)),(a,b,x))
    return [k for k in range(a+1,b) if day(y,k)==x[4:6]]


def dist(a,b):
    check(len(a)==len(b),a)
    return sum(c!=d for c,d in zip(a,b))


def test(prev):
    rows=D['rows']
    check(len(rows)==len({r['name'] for r in rows})==16,'count')
    check(prev['Jiajing17']['read']==[1538,30,9,6],'Mao')
    form_bad,days_bad,cols=[],[],{}
    for r in rows:
        n,x,exam,y=(r[k] for k in ('name','pillars','exam','cycleYear'))
        check(len(x)==8 and all(x[j:j+2] in G for j in range(0,8,2)),x)
        check([a for a in range(exam-59,exam+1) if G[(a-4)%60]==x[:2]]==[y],n)
        check(ok(x),n)
        if not legal(x):
            form_bad.append((n,hour(x[4:],x[-1])))
        hits=hit(y,x)
        if not hits:
            days_bad.append(n)
        print(n,x,y,[(k,lunar(y,k)) for k in hits],hour(x[4:],x[-1]))
        if n not in D['registers']:
            continue
        _,_,_,age,m,d,first=D['registers'][n]
        check(exam-age+1==y,(n,age))
        k=lunar_day(y,m,d)
        check(day(y,k-d+1)==first,(n,first))
        check(G[(G.index(first)+d-1)%60]==day(y,k),n)
        prefix=G[(y-4)%60]+solar_month(y,k)+day(y,k)
        cols[n]=(x[:6],prefix)
        check((dist(x[:6],prefix),hour(prefix[4:],x[-1])==x[6:])==
              (int(n=='林大欽'),True),n)
        check(hits==([] if n=='林大欽' else [k]),n)
        print('  register',k,date.fromordinal(jd(y,k)-1721425),prefix)
    check(form_bad==[('孫賢','辛丑'),('羅倫','己丑')],form_bad)
    check(days_bad==['林震','林大欽'],days_bad)
    check(len(rows)-len({n for n,_ in form_bad}|set(days_bad))==12,'both')
    # Only the four rows of this physical column. Birth hours are not supplied by the registers.
    names=[r['name'] for r in rows[8:12]]
    ranks=sorted((sum(dist(cols[n][0],cols[m][1]) for n,m in zip(names,p)),p)
                 for p in permutations(names))
    check(ranks[0]==(1,tuple(names)) and ranks[1][0]>1,ranks)
    print('alignment',ranks[:2])
    for y,pairs in [(1511,[(11,6,329,'己亥壬子'),(12,6,359,'庚子壬午')]),
                    (1525,[(12,12,359,'戊子丙申'),(13,12,389,'己丑丙寅')])]:
        for m,d,k,z in pairs:
            check(lunar_day(y,m,d)==k and solar_month(y,k)+day(y,k)==z,(y,z))
    check([term(1511,i) for i in (22,24)]==[331,362],'1511')
    check([term(1525,i) for i in (24,26)]==[361,392],'1525')
    check([day(1511,i) for i in (324,354,384)]==['丁未','丁丑','丁未'],'朔')
    check([day(1525,i) for i in (348,378)]==['乙酉','乙卯'],'闰')


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--dir',type=Path)
    parser.add_argument('--table',type=Path)
    test(verify(parser.parse_args()))
