"""唐皋与姚淶。复核书中题列、重载、历日与时干。标准库。"""
from argparse import ArgumentParser
from datetime import date
from fractions import Fraction
from hashlib import sha256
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
    check(t[0]==y and (m!=13 or 1<=t[14]<=12),t)
    k=t[m]+d-1
    check(lunar(y,k)==('閏'+str(t[14]) if m==13 else str(m))+'/'+str(d),(y,m,d))
    return k


def solar_month(y,k):
    i=next(j for j in range(2,26,2) if term(y,j)<k<term(y,j+2))
    return month(G[(y-4)%60],B[(i//2+1)%12])


def hit(y,x):
    i=2+2*((B.index(x[3])-2)%12)
    a,b=term(y,i),term(y,i+2)
    check(30<=b-a<=31,(a,b,x))
    return [k for k in range(a+1,b) if day(y,k)==x[4:6]]


def text_check(base,vol,items):
    lines=(base/('008.txt' if vol=='008' else 'k12.txt')).read_text('utf8').splitlines()
    mp={l.split()[2]:l.split('/')[-1][-9:-4] for l in
        (base/('map'+vol+'.txt')).read_text('utf8').splitlines() if l.strip()}
    for n,page,s in items:
        marker=next(l for l in reversed(lines[:n]) if l.startswith('<pb:'))
        check(mp[marker.split('_')[-1].split('>')[0]]==page and s in lines[n-1],(vol,n))


def test(w,base):
    heads={e[1]:(e,g[0]) for g in w['groups'] for e in g if e[0]==8}
    for r in D['cases']:
        name=r['name']
        ke,age,cy=r['exam']
        y=ke-age+1
        yy=G[(y-4)%60]
        check(G[(ke-4)%60]==cy,name)
        m,d,h,shuo=r['birth']
        k=lunar_day(y,m,d)
        check(day(y,k-d+1)==shuo,name)
        m1=month(yy,B[(m+1)%12])
        m2=solar_month(y,k)
        dd=day(y,k)
        a,b,c,f,*extra=[x for _,x in r['charts']]
        check(a==b and a[:4]==yy+m1 and c[:4]==yy+m2==f[:4],name)
        check(all(x[4:6]==dd and ok(x) for _,x in r['charts']),name)
        n,p,i,q,ann=r['WYG']
        head,g=heads[n]
        check(head[3:]==[p,dd+'日'+f[6:]+'時'] and ann[:2]+ann.split('/')[1][:2]==f[:4],ann)
        check(g[4]=='六'+dd[0]+'日'+c[6:]+'時斷',g)
        if base:
            text_check(base,'008',[(n,p,head[4]),(i,q,ann)])
        check(legal(a) and legal(c) and hit(y,c)==[k],name)
        if name=='唐皋':
            check(y==1469 and a==c==f and dd==cy and cy+'科' in ann,ann)
            check(h==a[7] and [term(y,2),k,term(y,4)]==[27,31,57],name)
            alt=lunar_day(y,13,d)
            check(lunar(y,alt)=='閏2/19' and alt-k==60 and day(y,alt)==dd,alt)
            check(term(y,6)==88 and solar_month(y,alt)=='戊辰'!=m2,alt)
            check([G.index(a[i:i+2])//2 for i in (0,2,4)]==[12,1,5],a)
        else:
            check(name=='姚淶' and y==1488 and h is None and extra==[c],name)
            check(lunar(y,lunar_day(y,13,1))=='閏1/1',name)
            check([term(y,8),term(y,10),k,term(y,12)]==[119,149,154,180],name)
            check(lunar(y,149)=='4/18' and hit(y,a)==[],name)
            check(dd not in (day(y,119),day(y,149)),name)
            check(a[7]=='未' and f[7]==c[7]=='丑' and not legal(f),name)
            line,p,s,j,q,u=D['juan12']
            check(s.endswith(c[-2:]) and u[-8:].replace('巳','己')==c,u)
            if base:
                text_check(base,'012',[(line,p,s),(j,q,u)])
        print(name,y,k,dd,m1,m2,[(v,legal(v)) for v in dict(r['charts']).values()])
    locs=[]
    for y,m,d,shuo,gz,label in D['otherDates']:
        k=lunar_day(y,m,d)
        check(day(y,k-d+1)==shuo and day(y,k)==gz,label)
        locs.append(jd(y,k))
    check(locs[1]-locs[0]==33 and locs==sorted(locs),locs)
    print('PASS 2 births / 1 same-year +60 d control / 4 other dated entries')


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--dir',type=Path)
    parser.add_argument('--table',type=Path)
    args=parser.parse_args()
    test(verify(args),args.dir)
