"""《三命通会》卷八、九日时题。离线用同名附件，--dir 从两卷反查。"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re

P = Path(__file__)
D = json.loads(P.with_name(P.stem+'-evidence.json').read_bytes())
S, B = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
G = {S[n%10]+B[n%12] for n in range(60)}
start = dict(zip(S,'甲丙戊庚壬甲丙戊庚壬'))


def check(ok, label):
    if not ok:
        raise ValueError(label)


def fold(word):
    return word.replace('夘','卯')


def stem(word):
    return '己' if word in '已巳' else word


def pair(g, h):
    return S[(S.index(start[g])+h)%10]+B[h]


def legal_month(s):
    a,b = fold(s[:2]),fold(s[2:])
    k=(B.index(b[1])-2)%12
    return a in G and b==S[(2+2*S.index(a[0])+k)%10]+b[1]


def source(path):
    for name,z in D['sources'].items():
        check(sha256((path/name).read_bytes()).hexdigest()==z['sha256'],name)
    top,sub,poems,prose=[],[],[],[]
    annotations={}
    for v in (8,9):
        f=f'{v:03}.txt'
        lines=['']+(path/f).read_text(encoding='utf8').splitlines()
        mapping={a[:-2]:c.rsplit('-',1)[1][:-4] for a,b,c in
                 (x.split('\t') for x in (path/('map'+f)).read_text(encoding='utf8').splitlines())}
        for i,l in enumerate(lines[1:],1):
            if l.startswith('<pb:'):
                p=l.split('_')[-1].split('>')[0]
                continue

            def point(t):
                return [v,i,p[4:],mapping[p],t]

            if re.match(r'^\s*六.日.{1,2}時斷',l):
                top.append(point(l.strip().split('斷')[0]+'斷'))
                continue
            if len(poems)<len(top):
                poems.append(point(l.strip()[:7]))
            if len(prose)<len(top) and re.match('^六?.日..時',l):
                prose.append(point(l.removeprefix('六')[:5]))
            if re.match(r'^..日..時',l):
                if l.startswith('六'):
                    check((v,i)==(8,676) and len(sub)==84,'extra 六')
                    continue
                sub.append(point(l[:6]))
                check((len(sub)+5)//6==len(top),i)
            if l.startswith('　(') and str(len(sub)) in D['yearMonth']:
                # Only accept split captions with a valid year in the right column.
                for cap in re.findall(r'\(([^()]+/[^()]+)\)',l):
                    if fold(cap[:2]) in G:
                        annotations.setdefault(str(len(sub)),[]).append([i,cap[:2]+cap.split('/')[1][:2]])
            for z in D['controls'].values():
                if [v,i]==z[:2]:
                    check(point(l.strip()[:len(z[-1])])==z,z)
    check(len(top)==len(poems)==len(prose)==120 and len(sub)==720,'source sizes')
    check([list(a)+sub[j*6:j*6+6] for j,a in enumerate(zip(top,poems,prose))]==D['groups'],'source positions')
    check(annotations==D['yearMonth'],annotations)
    v=(path/'master-2.txt').read_text(encoding='utf8').splitlines()
    check('甲巳還加甲' in v[1031] and '壬子是直途' in v[1033],'vol 2')
    print('verified',len(D['sources']),'files, 120 groups and 720 headings')


def test(show=False):
    check(len(D['groups'])==120,'groups')
    rows=[]
    issues={}
    top,verse,main=Counter(),Counter(),Counter()
    stable=[]
    for i,g in enumerate(D['groups']):
        day,h=divmod(i,12)
        a=S[day]
        b=pair(a,h)
        check(b==S[(2*day+h)%10]+B[h],'two formulas')
        check(len(g)==9 and all(x[0]==8+i//60 for x in g),i)
        check(all(x[1]<y[1] for x,y in zip(g,g[1:])),i)
        hd,po,pr=[fold(x[-1]) for x in g[:3]]
        check(stem(hd[1])==stem(pr[0])==stem(po.removeprefix('六')[0])==a and hd[-3]==b[1],i)
        check(stem(pr[0])+pr[1:]==a+'日'+b+'時',pr)
        top['omitted' if len(hd)==6 else 'match' if hd[3:5]==b else 'variant']+=1
        verse['match' if b in po else 'omitted' if '遇午' in po else 'variant']+=1
        if len(hd)>6 and hd[3:5]!=b:
            check(hd=='六戊日戊戌時斷',hd)
        if b not in po:
            check(po in ('六巳日生時遇午','六庚日生時庚寅','六癸日生時癸未'),po)
        for j,p in enumerate(g[3:]):
            raw=p[-1]
            t=fold(raw)
            d=a+[u for u in B if a+u in G][j]
            exp=d+'日'+b+'時'
            check(len(t)==6 and t[2::3]=='日時',p)
            slot=len(rows)+1
            if t==exp:
                key='same' if raw==t else 'graph'
            else:
                if t[:2] not in G or t[3:5] not in G:
                    key='glyph'
                elif t[3:5]!=pair(t[0],B.index(t[4])):
                    key='hour'
                else:
                    key='duplicate'
                issues[str(slot)]=(t,exp,key)
            main[key]+=1
            rows.append((slot,raw,t,exp))
            if show:
                print(slot,*p,exp,key,sep='\t')
        # Recover the group hour again by majority, without using the verse or hour rule.
        freq=Counter(fold(x[-1])[3:5] for x in g[3:])
        choice,n=freq.most_common(1)[0]
        check(n>=5 and choice==b,(i,freq))
        stable.append(n)
    check(top=={'match':55,'omitted':64,'variant':1},top)
    check(verse=={'match':117,'omitted':1,'variant':2},verse)
    check(main=={'same':663,'graph':50,'glyph':3,'hour':3,'duplicate':1},main)
    check(Counter(stable)=={6:115,5:5},Counter(stable))
    check(sum(x.count('夘') for _,x,_,_ in rows)==52,'夘')
    check(list(issues)==['153','267','363','389','396','415','571'],issues)
    pool=Counter(t for _,_,t,_ in rows)
    expected={d+'日'+pair(d[0],h)+'時' for d in G for h in range(12)}
    check({e for _,_,_,e in rows}==expected and len(expected)==720,'cartesian product')
    check(len(pool)==719 and len(expected-pool.keys())==7 and len(pool.keys()-expected)==6,'coverage')
    twin='己亥日乙丑時'
    check([k for k in pool if pool[k]>1]==[twin] and
          [i for i,_,t,_ in rows if t==twin]==[372,396],'repeated heading')
    check(D['controls']['tail'][-1]=='戊日申寅時' and '己巳時' in D['controls']['secondTail'][-1],'tail')
    check(set(D['yearMonth'])==set(D['compare'])==set(issues),'keys')
    totals=Counter()
    for k,(t,exp,key) in issues.items():
        entries=D['yearMonth'][k]
        a,b=D['compare'][k]
        check(all(legal_month(x) for _,x in entries),k)
        check(a==(t if k=='267' else exp),a)
        check(b==({'267':exp,'396':'己亥日乙巳時'}.get(k,t)),b)
        totals[key]+=len(entries)
        if not show:
            print(k,t,exp,key,len(entries),a,b)
    check(totals=={'glyph':16,'hour':16,'duplicate':4},totals)
    check(D['yearMonth']['396'][0][1]=='戊戌丁巳' and
          D['qian']['parts']==['戊戌丁巳己','亥己巳'] and
          ''.join(D['qian']['parts'])=='戊戌丁巳己亥己巳','Qian')
    if not show:
        print('PASS',top,verse,main,totals,'majority',Counter(stable))


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--dir',type=Path)
    parser.add_argument('--rows',action='store_true')
    args=parser.parse_args()
    if args.dir:
        source(args.dir)
    test(args.rows)
