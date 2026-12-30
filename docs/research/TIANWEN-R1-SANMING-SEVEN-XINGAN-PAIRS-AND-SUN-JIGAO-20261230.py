"""三命两卷原本传与星案传。复查小题与孙、范的科录历日。仅用标准库。"""
from argparse import ArgumentParser
from datetime import date
from fractions import Fraction
from hashlib import sha256
import re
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
    check(30<=b-a<=31,(a,b,x))
    return [k for k in range(a+1,b) if day(y,k)==x[4:6]]


def extract(path,rows):
    found={}
    for v in ('008','009'):
        mp={l.split()[2]:l.split('/')[-1][-9:-4] for l in
            (path/('map'+v+'.txt')).read_text(encoding='utf8').splitlines() if l.strip()}
        lines=(path/(v+'.txt')).read_text(encoding='utf8').splitlines()
        h=None
        for i,l in enumerate(lines,1):
            if l.startswith('<pb:'):
                img=mp[l.split('_')[-1].split('>')[0]]
            if re.match('^..日..時',l) and not l.startswith('六'):
                h=[i,img,l[:6]]
            if '星案' in l or '原本' in l:
                if (v,i)==('009',2679):
                    check('以上諸命原本' in l,'end')
                    continue
                matches=[g for g in re.findall(r'\(([^()]+)\)',l) if '星案' in g or '原本' in g]
                check(len(matches)==1,l)
                found[v+':'+str(i)]=(h,[img,matches[0]])
    check(found=={r['key']:(r['head'],r['caption']) for r in rows},'marks')
    for f in ['6752o4.jpg','6793o8.jpg']:
        i,j=D['limits'][f]
        check(j-i+1==(path/f).stat().st_size,f)


def test(prev,path):
    rows=D['pairs']
    if path:
        extract(path,rows)
    check(len(rows)==16 and [r['key'] for r in rows[-2:]]==['008:784','009:162'],'filter')
    check('據星案' in rows[-2]['caption'][1] and '即此公所惠' in rows[-1]['caption'][1],'asides')
    heads={(p[0],p[1]):p for group in prev['groups'] for p in group[3:]}
    check(len({(r['key'][:3],r['head'][0]) for r in rows})==16,'distinct headings')
    for r in rows:
        a,b,c=r['head']
        check(heads[(int(r['key'][:3]),a)][3:]==[b,c],r)
        for k in [b,r['caption'][0]]:
            check('WYG0810-'+k+'.png' in D['sources'],k)
        check(c.replace('夘','卯')==r['harvard'][0],c)
        if r['role']!='aside':
            mark='星案' if r['role']=='xing' else '原本'
            check(mark in r['caption'][1] and mark+'傳' in r['harvard'][2],r['key'])
    def pillars(r):
        # Use the fuller Harvard caption, keeping the WYG lacuna separate.
        h,loc,cap=r['harvard']
        z=cap[:2]+cap.split('／')[1][:2]+h[:2]+h[3:5]
        check(all(z[i:i+2] in G for i in range(0,8,2)) and ok(z),z)
        if r['key']=='008:2195':
            check(r['caption'][1]=='選侍郎/原本傳' and '洪朝選' in cap,'lacuna')
        else:
            s=r['caption'][1]
            check(s[:2]+s.split('/')[1][:2]==z[:4],s)
        return z
    by_name={}
    differences=[]
    for j,(src,name,reading) in enumerate(D['jicheng']):
        r={v['role']:v for v in rows[j*2:j*2+2]}
        x=pillars(r['xing'])
        a=pillars(r['original'])
        check(a==reading and legal(a),name)
        check(legal(x)==(name!='沈坤'),(name,x))
        diff=[i//2+1 for i in range(0,8,2) if a[i:i+2]!=x[i:i+2]]
        differences.append(diff)
        by_name[name]=(a,x)
        print(name,a,x,diff)
    check(differences==[[4],[3,4],[1,2,3,4],[3],[4],[3],[4]],differences)
    check('花應期' in rows[10]['caption'][1] and '范應期' in rows[11]['caption'][1],'name')
    check('己卯' in rows[7]['ming'][1] and rows[7]['harvard'][0].startswith('己酉'),'Sun')
    for y,m,d,gz,term_name,_ in D['terms']:
        k=lunar_day(y,m,d)
        check(day(y,k)==gz and term(y,18 if term_name=='寒露' else 20)==k,(y,m,d))
    for n,(f,word,exam,age,m,d,first) in D['registers'].items():
        y=exam-age+1
        k=lunar_day(y,m,d)
        check(day(y,lunar_day(y,m,1))==first,n)
        check(day(y,k)==G[(G.index(first)+d-1)%60],n)
        wanted=G[(y-4)%60]+solar_month(y,k)+day(y,k)
        a,x=by_name[n]
        direct,table=D['additional'][n]
        if n=='孫繼皋':
            check(wanted==x[:6]==direct[-6:]=='庚戌丙戌己卯' and hit(y,x)==[271],n)
            check(hit(y,a)==[] and term(1550,18)==270 and term(1550,20)==300,n)
            check(lunar(y,k+30)=='9/19' and day(y,k+30)==a[4:6] and
                  solar_month(y,k+30)=='丁亥',n)
            variants=[''.join(z) for z in permutations(table[i:i+2] for i in range(0,8,2))]
            check(len(set(variants))==24 and not any(v.startswith(wanted) for v in variants),'order')
            for v,yy,dt in [(table,1549,'7/20'),(variants[-1],1550,'10/12')]:
                hits=hit(yy,v)
                check(legal(v) and v[:2]==G[(yy-4)%60] and len(hits)==1 and
                      lunar(yy,hits[0])==dt,v)
        else:
            check(wanted==a[:6]=='丁亥辛亥辛亥' and table==a and direct[-4:]==a[:4],n)
            check(hit(y,a)==[304] and hit(y,x)==[314] and lunar(y,314)=='10/17',n)
        print(n,y,k,lunar(y,k),wanted)
    print('PASS 16 marked captions / 7 proposed pairs / 2 asides / 2 registers')


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--dir',type=Path)
    parser.add_argument('--table',type=Path)
    args=parser.parse_args()
    test(verify(args),args.dir)
