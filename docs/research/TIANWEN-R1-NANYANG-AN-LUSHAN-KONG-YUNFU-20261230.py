"""Image readings and bounded replays, research only. No inference on persons."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from datetime import date,timedelta
from itertools import product
import json

B="子丑寅卯辰巳午未申酉戌亥"
S="甲乙丙丁戊己庚辛壬癸"
G=[S[i%10]+B[i%12] for i in range(60)]
P=Path(__file__)
INFO=json.loads(P.with_name(P.stem+'-evidence.json').read_text(encoding='utf-8'))
LY="寅卯巳午巳午申酉亥子"
MONTHS={719:(203,232,261),751:(32,62),757:(25,54)}


def ck(x,label):
    if not x:
        raise ValueError(label)


def ps(*xs):
    return ''.join(B[i%12] for i in xs)


def day(y,d):
    # Integer JDN at noon on the d-th day of Julian year y.
    j=1721424+365*(y-1)+(y-1)//4+d-1
    return ((date(y,1,1)+timedelta(days=d-1)).isoformat(),date.fromordinal(j-1721425).isoformat(),G[(j+49)%60])


def verify_calendar(path=None):
    if path:
        b=path.read_bytes()
        ck(sha256(b).hexdigest()==INFO['calendar']['sha256'],'calendarData.js')
        s=b.decode()
        i=s.index('[',s.index('function ChineseToGregorian()'))
        table=json.loads(s[i:s.index('];}',i)+1])
        for y,vals in MONTHS.items():
            r=table[y+105]
            ck(r[0]==y and r[14]=={719:7,751:0,757:8}[y],y)
            ck(((r[7],r[13],r[8]) if y==719 else tuple(r[1:3]))==vals,y)
    ck(G[(757-4)%60]=='丁酉','year')
    for age,gz in [(39,'己未'),(55,'癸卯')]:
        ck(G[(758-age-4)%60]==gz,age)
    ordinary,leap,eighth=MONTHS[719]
    ck(leap-ordinary==eighth-leap==29,'seven')
    rows=[day(719,m+d-1) for m in (ordinary,leap) for d in (7,9)]
    ck([r[0][5:] for r in rows]==['07-28','07-30','08-26','08-28'],rows)
    ck([r[1][5:] for r in rows]==['08-01','08-03','08-30','09-01'],rows)
    ck([r[2] for r in rows]==['甲午','丙申','癸亥','乙丑'],rows)
    for y,shuo,targets in [(751,'乙酉',{20:'甲辰'}),(757,'庚戌',{5:'甲寅',6:'乙卯',19:'戊辰'})]:
        a,b=MONTHS[y]
        ck(day(y,a)[2]==shuo,y)
        for n,gz in targets.items():
            ck(b>a+n-1 and (G.index(gz)-G.index(shuo))%60+1==n, (n,gz))
            ck(day(y,a+n-1)[2]==gz,(y,n))
    print('719 (Julian, proleptic Gregorian, day)',rows)


def zifu(n,d):
    q=(d+n-1)//n
    pad=q*n-d
    z=q+1+(-1 if pad%2 else 1)*pad
    return ps(z,4-z)


def slots(m,h,d,n):
    l,r=m+3,11-m
    return (ps(m+1-h),ps(l,r),ps(10-h,4+h),ps(11+h,11-h),
            ps(l+d-1,r-d+1),zifu(n,d))


def checks():
    # Palace stem lookup restricted to these four charts and the alternate August.
    pair_ju={'甲戌':6,'乙亥':6,'丙午':2,'丙子':2,'甲子':4}
    def palace(g,m,h):
        i=(m+1-h)%12
        return S[(S.index(g)*2+2+(i-2)%12)%10]+B[i]
    def matches(read,pred):
        return all(x=='?' or x==y for x,y in zip(read,pred,strict=True))
    def limits(birth,ming,n,a):
        return ps(B.index(ming)-1-(a-n)//10,10-3*B.index(birth[1])+a-1)
    for k,v in INFO['charts'].items():
        birth,m,d,sh,n,*rest=v
        ming,lr,cq,jk,tz,zf,year,age,dl,xl=rest
        h=B.index(sh)
        ck(S.index(birth[0])%2==1 and G[(G.index(birth)+age-1)%60]==year,k)
        ck(pair_ju[palace(birth[0],m,h)]==n,k)
        ck(limits(birth,ming,n,age)==dl+xl,k)
        ck(zifu(n,d)==zf,k)
        hc={b for i,b in enumerate(B) if matches(cq,ps(10-i,4+i))}
        hj={b for i,b in enumerate(B) if jk==ps(11+i,11-i)}
        ck(hc=={sh} and hj==({'丑'} if k=='220L' else {sh}),k)
        goal=ming+lr+cq+'??'+tz+zf
        possible=[(a,B[b],c) for a,b,c in product(range(1,13),range(12),range(1,31))
                  if matches(goal,''.join(slots(a,b,c,n)))]
        print(k,'4320 inputs without Jie/Kong',possible,'hours',hc,hj,dl+xl)
        ck(possible==[(m,sh,d)],possible)
        if k=='220R':
            ck(possible==[(7,'戌',7)],possible)
        if k=='220L':
            ck(all(ps(11+B.index(x[1]),11-B.index(x[1]))!=jk for x in possible),k)
        if k=='199L':
            ck([limits(birth,ming,n,x)[0] for x in (61,62,71)]==list('午巳巳'),k)
    ck([d for d in range(1,31) if zifu(6,d)[0]=='戌']==[7,26],'Ziwei')
    ck([d for d in range(1,31) if slots(7,10,d,6)[4]=='辰戌']==[7,19],'Tai Zuo')
    for m,d in product((7,8),(7,9)):
        pair=palace('己',m,10)
        print(m,d,pair,ps(m+1-10,m+1+10),slots(m,10,d,pair_ju[pair]))
    # Test all ten possible stems and the parity of the actual transit year.
    def yangtuo(s):
        i=B.index(LY[S.index(s)])
        return ps(i+1,i-1)
    ck([s for s in S if yangtuo(s)[0]=='酉']==['庚'] and '庚酉' not in G,'酉年')
    ck(yangtuo('己')==yangtuo('丁')=='未巳','alias')
    ck([s for s in S if yangtuo(s)=='午辰']==list('丙戊'),'Kong')
    ck(yangtuo('戊')=='午辰' and '戊申' in G,'戊申')
    marks=INFO['paired_marks']
    for k,obs in marks.items():
        g=INFO['charts'][k][0]
        z=B.index(g[1])%4
        ck(obs['火铃']==['寅戌','卯戌','丑卯','酉戌'][z],k)
        if '流羊陀' in obs:
            ck(yangtuo(INFO['charts'][k][11][0])==obs['流羊陀'],k)
    ck(marks['220R']['禄羊陀']=='午'+yangtuo('己'),'本年')
    ck(marks['220R']['题语羊行']!=yangtuo('丁')[0],'题语')
    ck(marks['220L']['四化'].split()[-1]=='巨门' and marks['220R']['四化'].split()[-1]=='文曲','忌')
    models={'A':('亥酉','丑未','午寅'),'B':('亥戌','丑未','寅午'),
            'C':('亥酉','午寅','午寅'),'D':('亥酉','丑未','寅午')}
    ok={k for k,v in models.items() if v[0]==marks['220L']['魁钺']}
    ck(ok=={'A','C','D'},ok)
    observed=[marks['220L']['魁钺']]
    for k,(b,ky,fl) in INFO['additional'].items():
        ck(b in G and b[0]=='丁庚辛'[len(observed)],k)
        ck(fl==['寅戌','卯戌','丑卯','酉戌'][B.index(b[1])%4],k)
        observed.append(ky)
    ck([k for k,v in models.items() if v==tuple(observed)]==['A'],'ordered stars')
    print('丁干魁钺后剩余',sorted(ok),'丁庚辛合读',observed,'A')


def files(root):
    for name,x in INFO['sources'].items():
        path=root/name
        ck(path.stat().st_size==x['bytes'] and sha256(path.read_bytes()).hexdigest()==x['sha256'],name)
    ck(len(INFO['sources'])==24,'source count')
    print('24 object digests PASS')


if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('--dir',type=Path)
    ap.add_argument('--calendar',type=Path)
    args=ap.parse_args()
    verify_calendar(args.calendar)
    checks()
    if args.dir:
        files(args.dir)
