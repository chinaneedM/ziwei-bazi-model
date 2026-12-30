"""明正德四年茅状元图。仅核文献和位置，不接入排盘。"""
from argparse import ArgumentParser
from datetime import date, timedelta
from hashlib import sha256
import json
from itertools import combinations, product
from pathlib import Path

B = '子丑寅卯辰巳午未申酉戌亥'
T = '甲乙丙丁戊己庚辛壬癸'
G = [T[i%10] + B[i%12] for i in range(60)]
P = Path(__file__)
D = json.loads(P.with_name(P.stem+'-evidence.json').read_bytes())


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def verify(args):
    if args.dir:
        for k,v in D['sources'].items():
            check(sha256((args.dir/k).read_bytes()).hexdigest()==v['sha256'],k)
        print(len(D['sources']),'source files OK')
    if args.table:
        raw=args.table.read_bytes()
        c=D['calendar']
        check(sha256(raw).hexdigest()==c['sha256'],'table')
        s=raw.decode()
        for key in ('ChineseToGregorian','calendricalSolarTerms'):
            i=s.index('[',s.index('function '+key+'()'))
            check(json.loads(s[i:s.index('];}',i)+1])[1509+105]==c[key],key)
        print('calendar rows OK')


def plus(s,n):
    return G[(G.index(s)+n)%60]


def names(*ns):
    return ''.join(B[i%12] for i in ns)


def calc():
    chart=D['A239L']
    check(chart['date']==D['X245R']['date']==['己巳',8,23,'申'],'chart')
    y,age,m,d=D['Jiajing17']['read']
    born=y-age+1
    check((born,G[(born-4)%60],m,d)==(1509,'己巳',9,6),'Mao')
    y0,age0,m0,d0=D['Hongzhi6']['read']
    check((G[(y-39+1-4)%60],y0-age0+1,G[(y0-age0+1-4)%60],m0,d0)
          ==('庚申',1460,'庚辰',8,22),'age and homophone')
    t=D['calendar']['ChineseToGregorian']
    check((t[0],t[14],t[15])==(born,9,384),'year')
    starts=[t[i] for i in [*range(1,10),13,10,11,12]]+[t[1]+t[15]]
    lengths=[b-a for a,b in zip(starts,starts[1:])]
    check(set(lengths)=={29,30} and sum(lengths)==384,'months')
    ss=[D['wuzong'][str(i)] for i in range(53,57)]
    lens=[(G.index(b)-G.index(a))%60 for a,b in zip(ss,ss[1:])]
    check(lens==lengths[7:10]==[29,30,29],lens)
    days=[starts[7]+22,starts[8]+5,starts[9]+5]
    pivots=[plus(s,d) for s,d in zip(ss,[22,5,5])]
    check(pivots==['癸未','乙未','乙丑'] and [d-days[0] for d in days]==[0,12,42],days)
    # In 1509, nominal Julian Jan 1 corresponds to Gregorian Jan 11.
    for n,s in list(zip(starts[7:11],ss))+list(zip(days,pivots)):
        dt=date(born,1,11)+timedelta(n-1)
        check(plus('甲子',(dt-date(2000,1,7)).days)==s,s)
        print(n,s,dt.isoformat())
    return lengths


def fields(m,d,h):
    # 命、辅、弼、昌、曲、台、座
    return names(m+1-h,m+3,11-m,10-h,4+h,m+2+d,12-m-d)


def water(d):
    return names(1+(d+1)//2-d%2)


def compare(lengths):
    target=D['A239L']['positions']
    check(target==fields(8,23,8)+water(23)=='丑亥卯寅子酉巳子','target')
    for z,days in D['water'].items():
        check([d for d in range(1,31) if water(d)==z]==days,z)
    check([d for d in range(1,31) if fields(8,d,8)[-2:]==target[5:7]]==[11,23],'台座')
    check(fields(8,22,8)=='丑亥卯寅子申午','day 22')
    # Enumerate physical lunations. Only apply the water table after matching 丑.
    for mode in ['repeat','next','split','ordinal']:
        rows=[]
        for k,n in enumerate(lengths,1):
            for d in range(1,n+1):
                m=k if k<=9 or mode=='ordinal' else k-1
                if k==10 and (mode=='next' or (mode=='split' and d>15)):
                    m=10
                for h in range(12):
                    if (a:=fields(m,d,h))[0]==target[0]:
                        rows.append(((k,d,B[h]),a+water(d)))
        check(len(rows)==384,mode)
        good=[ids for k in (1,2,3) for ids in combinations(range(1,8),k)
              if sum(all(v[i]==target[i] for i in ids) for _,v in rows)==1]
        check(good==list(product(range(1,5),(5,6),(7,))),(mode,good))
        print(mode,'minimum triples',len(good))
        # 丑命 in 己 is 丁丑, water 2. Keep names distinct, including 台 and 座.
        for skip in ((),(5,),(6,),(7,),(5,6)):
            hits=[k for k,v in rows if all(v[i]==t for i,t in enumerate(target) if i not in skip)]
            days={(5,6):[22,23],(7,):[11,23]}.get(skip,[23])
            check(hits==[(8,d,'申') for d in days],(mode,skip,hits))
            if mode=='repeat':
                print('omit',skip,'hits',hits)
    for m in (9,10):
        hits=[(B[h],fields(m,6,h)+water(6)) for h in range(12) if fields(m,6,h)[0]=='丑']
        check(hits=={9:[('酉','丑子寅丑丑巳酉辰')],10:[('戌','丑丑丑子寅午申辰')]}[m],hits)
        print('month',m,hits)
    check(fields(9,6,8)=='寅子寅寅子巳酉','preserve 申')
    check(names(0-3,5-0,4-3,5-4)=='酉巳丑丑','sun moon')
    check(names(11+8,11-8)=='未卯','劫空')
    print('nominal cases per policy',sum(lengths)*12)


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--dir',type=Path)
    parser.add_argument('--table',type=Path)
    verify(parser.parse_args())
    compare(calc())
