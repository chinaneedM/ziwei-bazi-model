"""南阳堂题图与韩藏问答。全部月日为名义值。Python 3.10+。"""
from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

P = Path(__file__)
D = json.loads(P.with_name(P.stem + '-evidence.json').read_bytes())
B = '子丑寅卯辰巳午未申酉戌亥'
Z = range(12)



def ck(ok, desc):
    if not ok:
        raise ValueError(desc)


def read(folder):
    idx = {}
    for name, expected in D['indices'].items():
        raw = P.with_name(name).read_bytes()
        ck(sha256(raw).hexdigest() == expected, name)
        j = json.loads(raw)
        idx.update({k:j[k] for k in ('years','rows') if k in j})
    if folder:
        for name, info in D['sources'].items():
            ck(sha256((folder/name).read_bytes()).hexdigest() == info['sha256'], name)
            if 'dct_sha256' in info:
                import fitz
                with fitz.open(folder/name) as doc:
                    for i, h in info['dct_sha256'].items():
                        record, = doc[int(i)-1].get_images()
                        ck(sha256(doc.xref_stream_raw(record[0])).hexdigest() == h, i)
        print(len(D['sources']), 'files OK')
    return idx


def names(*values):
    return ''.join(B[x%12] for x in values)


def positions(m,h,z):
    a,b=(m+1-h)%12,(m+1+h)%12
    return B[a],B[b],names(z-3,5-z),names(10-h,4+h),names(m+3,11-m)


def label(life,pair):
    a = B.index(life)
    return {names(a,a):'守', names(a+6,a+6):'对',
            names(a-1,a+1):'夹', names(a+1,a-1):'夹',
            names(a-4,a+4):'三合', names(a+4,a-4):'三合'}.get(pair,'余')


def check_inputs():
    cases = defaultdict(list)
    for m,h in product(range(1,13),Z):
        a,b,_,c,l=positions(m,h,0)
        n=names(B.index(a)-1,B.index(a)+1)
        for key,p,other in [('昌曲',c,l),('左右',l,c)]:
            if set(p)!=set(n):
                continue
            good = [B[z] for z in Z if positions(m,h,z)[2]==a*2]
            ck(good == [{'丑':'辰','未':'戌'}[a]], (a,good))
            cases[key].append((m,B[h],a,p,other,label(a,other),good[0]))
    ck([r[:2] for r in cases['昌曲']]==[(8,'寅'),(8,'申'),(10,'辰'),(10,'戌')],cases)
    ck([r[:2] for r in cases['左右']]==[(3,'酉'),(5,'亥'),(9,'酉'),(11,'亥')],cases)
    ck([r[5] for r in cases['昌曲']]==['三合','余','对','守'],cases)
    ck(not any(r[5]=='夹' for v in cases.values() for r in v),cases)
    for key, group in cases.items():
        print(key, group)
    possible = [(m,B[h],life) for m,h in product(range(1,13),Z)
                for life,_,sun,c,_ in [positions(m,h,6)]
                if sun=='卯亥' and label(life,c)=='夹']
    ck([x[:2] for x in possible if x[2]=='未']==[(8,'寅'),(10,'辰')],possible)
    ck(not any(x[2] in '卯亥' for x in possible),possible)
    ck([B[z] for z in Z if names(z-3,5-z)=='卯亥']==['午'],'日卯月亥')
    ck(positions(8,2,6)==('未','亥','卯亥','申午','亥卯'),'合照')
    ck(positions(10,4,6)==('未','卯','卯亥','午申','丑丑'),'来朝')
    # Check differences and parity separately from the tables.
    for m,h in product(range(1,13),Z):
        a,_,_,c,l=positions(m,h,0)
        ck((B.index(a)-B.index(l[0]))%12==(-2-h)%12,(m,h))
        ck((B.index(a)-B.index(c[1]))%12==(m-3-2*h)%12,(m,h))
        ck(label(a,c)!='夹' or (m%2,h%2)==(0,0),(m,h))
        ck(label(a,l)!='夹' or (m%2,h%2)==(1,1),(m,h))


def check_plates(index):
    rows,years=index['rows'],index['years']
    ck(len(rows)==114 and rows.keys()==years.keys(),'index')
    hits=defaultdict(set)
    for k,(m,h,z,*_) in rows.items():
        life,body,s,c,l=positions(m,B.index(h),B.index(z))
        if k in D['plates']:
            g,month,d,t,n,star,a,sun,cq,lr,_=D['plates'][k]
            ck((g,month,t,star,a,sun,cq,lr)==(years[k],m,h,z,life,s,c,l),k)
            q=(d+n-1)//n
            r=n*q-d
            ck(names(1+q+(-1)**r*r)==z,k)
            print(k,life,body,s,c,l)
        for pair,name in [(s,'日月'),(c,'昌曲'),(l,'左右')]:
            hits[name+label(life,pair)].add(k)
        if c==body*2:
            hits['昌曲守身'].add(k)
    for key,expected in [
        ('日月守','228L'),('日月对','197L'),('日月夹','207L 212L 228R 229R'),
        ('日月三合','204R 213L 218L 237L 239L'),
        ('左右夹','199R 227L 228L'),
        ('昌曲夹','204R 207L 211L 212L 226L 235L 237R 237L 239L 243R 248R')]:
        ck(hits[key]==set(expected.split()),(key,hits[key]))
        print(key, len(hits[key]), sorted(hits[key]))
    ck(hits['昌曲夹'].isdisjoint(hits['左右夹'] | hits['日月守']),'double')
    ck(hits['日月守'] & hits['左右夹'] & hits['昌曲守身']=={'228L'},'白')
    ck(hits['日月三合'] & hits['昌曲夹']=={'204R','237L','239L'},'三合')
    ck(D['plates'].keys() <= rows.keys(),'plates')


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('--dir',type=Path,help='核同名原图与嵌图流，需 PyMuPDF')
    data=read(p.parse_args().dir)
    check_inputs()
    check_plates(data)
