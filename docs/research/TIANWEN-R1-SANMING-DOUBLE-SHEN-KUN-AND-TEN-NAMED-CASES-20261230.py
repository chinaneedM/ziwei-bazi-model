"""状元图考与三命两卷。复查全名、人身、传签、科录与日时。仅用标准库。"""
from argparse import ArgumentParser
from datetime import date
from fractions import Fraction
from hashlib import sha256
import re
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


def extract(path,names):
    hits=[]
    for v in ('008','009'):
        fn=v+'.txt'
        mp={l.split()[2]:l.split('/')[-1] for l in
            (path/('map'+fn)).read_text(encoding='utf8').splitlines() if l.strip()}
        for k,w in D['WYG'].items():
            if k.startswith(v):
                check(mp[k]==w,k)
        lines=(path/fn).read_text(encoding='utf8').splitlines()
        h=None
        for i,l in enumerate(lines,1):
            if l.startswith('<pb:'):
                page=l.split('_')[-1].split('>')[0]
            if re.match('^..日..時',l):
                h=[i,page,l[:6]]
            for n in names:
                if n in l:
                    c=[g for g in re.findall(r'\(([^()]+)\)',l) if n in g]
                    check(l.count(n)==len(c)==1,l)
                    hits.append((n,h,[i,page,c[0]]))
        if v=='009':
            check('六已日甲子時斷' in lines[10],'title')
            check(D['notes']['009-149a-b'] in
                  (lines[2678]+lines[2680]).replace('¶','').replace('　',''),'end')
    check(hits==[(r['name'],r['heading'],r['label']) for r in D['cases']],'extraction')


def test(prev,path):
    names={a['name']:a for a in prev['rows']}
    check(len(names)==16,'previous cells')
    if path:
        extract(path,names)
    case={}
    conflicts={}
    for r in D['cases']:
        n=r['name']
        h,s=r['heading'],r['label']
        a=s[2]
        x=a[:2]+a.split('/')[1][:2]+h[2][:2]+h[2][3:5]
        check(x==r['asRead'] and n in a and h[0]<s[0] and h[1][:3]==s[1][:3],n)
        check(h[1] in D['WYG'] and s[1] in D['WYG'],h)
        x=x.replace('夘','卯')
        check(ok(x) and all(x[i:i+2] in G for i in range(0,8,2)),x)
        role=r['role']
        if '女命子' in a:
            check((role,n,x)==('mother','李春芳','癸丑甲子乙未庚辰'),a)
            continue
        if '星案傳' in a:
            check(role=='星案傳' and n=='沈坤' and x=='庚申戊子己巳庚子' and not legal(x),a)
            other=x
            continue
        if n=='沈坤':
            check('原本' in a and role=='原本傳',a)
        else:
            check(role=='self',a)
        check(legal(x) and n not in case,n)
        case[n]=x
        p=names[n]['pillars']
        different=[i//2+1 for i in range(0,8,2) if x[i:i+2]!=p[i:i+2]]
        if different:
            conflicts[n]=different
        print(n,p,x,different)
    check(len(D['cases'])==12 and len(case)==10,'counts')
    check(set(names)-set(case)==set('陳循 林震 柯潛 王一夔 馬愉 孫賢'.split()),'excluded')
    check(conflicts=={'羅倫':[4],'陳謹':[4],'沈坤':[4],'丁士美':[3,4],'林大欽':[3]},conflicts)
    check([n for n in case if not legal(names[n]['pillars'])]==['羅倫'],'hour')
    check(case['沈坤'] in D['notes']['m17-3'] and names['沈坤']['pillars'] in D['notes']['L97'],'Shen')
    check(all(case[n] in D['notes']['L89'] for n in ('韓應龍','林大欽')),'Han & Lin')
    check(case['丁士美'] in D['notes']['m17-10'],'Ding')
    _,_,_,age,m,d,first=prev['registers']['沈坤']
    check((age,m,d,first)==(35,11,10,'庚子'),'Shen register')
    check(names['沈坤']['exam']-age+1==1531-25+1==1507,'age')
    check(hour(other[4:6],'子')=='甲子' and legal(other[:6]+'甲子'),'upper heading')
    a=case['沈坤']
    check(legal(a[:6]+'乙亥') and day(1507,348)=='庚戌' and hour('庚戌','子')=='丙子','midnight')
    for y,x,k,mo,dd in [(1500,other,344,11,19),(1507,a,347,m,d),
                        (1511,case['林大欽'],359,12,6),
                        (1521,case['丁士美'],103,3,7),
                        (1521,names['丁士美']['pillars'],113,3,17)]:
        check(G[(y-4)%60]==x[:2] and hit(y,x)==[k],(y,k,x))
        check(lunar_day(y,mo,dd)==k and solar_month(y,k)==x[2:4],y)
        print(y,k,lunar(y,k),day(y,k))
    check(jd(1507,347)-jd(1500,344)==2560,'interval')
    check(day(1507,lunar_day(1507,m,1))==first,'Shen first')
    v=D['Ding']
    check(v['exam']-v['age']+1==1521 and (v['month'],v['day'])==(3,7),'Ding')
    check(day(1521,lunar_day(1521,3,1))==v['first']=='癸丑','Ding first')
    check([G[(G.index(v['first'])+r)%60] for r in [6,16]]==['己未','己巳'],'Ding check')
    print('PASS 16 names / 12 hits / 11 self / 10 names / 5 full matches')


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--dir',type=Path)
    parser.add_argument('--table',type=Path)
    args=parser.parse_args()
    test(verify(args),args.dir)
