"""Five witnesses, two position exchanges. Ordinary run needs Python 3 only."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

T = "甲乙丙丁戊己庚辛壬癸"
B = "子丑寅卯辰巳午未申酉戌亥"
G = [T[i%10]+B[i%12] for i in range(60)]
S = "生敗冠祿旺衰病死庫絕胎養"
CLASSES = {'貴':'胎生旺庫','平':'冠祿衰養','忌':'死絕病敗'}
P = Path(__file__)


def check(ok, label):
    if not ok:
        raise ValueError(label)


def group(i):
    return next(k for k,v in CLASSES.items() if S[i] in v)


def ending(triple):
    m,d,h = triple
    flags = (m == '忌' and d == '貴', d == '忌' and h == '貴', m == d == '貴' and h == '忌')
    check(sum(flags) < 2, 'overlap in last clauses')
    return 'ABC'[flags.index(True)] if any(flags) else '-'


def exhaustive():
    check(sorted(S) == sorted(''.join(CLASSES.values())), 'partition')
    cases, copies = Counter(), defaultdict(set)
    for triple in product(range(12), repeat=3):
        row = ''.join(map(group,triple))
        tag = ending(row)
        # Reverse construction from the three sentence patterns.
        alt = {**{'忌貴'+c:'A' for c in CLASSES},
               **{c+'忌貴':'B' for c in CLASSES}, '貴貴忌':'C'}
        check(tag == alt.get(row,'-'), row)
        cases[tag] += 1
        copies[tuple(sorted(triple))].add(tag)
    both = [k for k,v in copies.items() if v == set('ABC')]
    check(cases == Counter(A=192,B=192,C=64) + Counter({'-':1280}), cases)
    check(len(copies) == 364 and len(both) == 40, len(both))
    print('ordered',cases,'unordered',len(copies),'all three',len(both))


def moment(s):
    return datetime.fromisoformat('1984-'+s)


def pillar(stem, branch, month=False):
    # Independent starting tables for the 寅 month and 子 hour.
    i = T.index(stem)
    j = B.index(branch)
    off = (j-2)%12 if month else j
    start = ('丙戊庚壬甲' if month else '甲丙戊庚壬')[i%5]
    out = T[(T.index(start)+off)%10]+branch
    check(out in G and out[0] == T[(2*i+(2 if month else 0)+off)%10],out)
    return out


def exchange(r):
    for t,b in product(T,B):
        for m in [False,True]:
            pillar(t,b,m)
    bounds = {b:(moment(r['terms'][s]),moment(r['terms'][e]))
              for b,s,e in [('卯','驚蟄','清明'),('巳','立夏','芒種'),('未','小暑','立秋')]}
    direct = dict(zip(B,'敗冠祿旺衰病死庫絕胎養生'))
    check(all(direct[b] == S[(i-B.index('亥'))%12] for i,b in enumerate(B)), 'wood')
    anchor,_,name = r['anchor']
    rows, tags = [],[]
    for day,lunar,gz,h in r['dates']:
        date = moment(day)
        check(G[(date-moment(anchor)).days%60] == gz and name == G[0], day)
        check(G[(date-datetime(2000,1,7)).days%60] == gz, 'other anchor')
        # Choose nominal hours well away from each month boundary.
        dt = date.replace(hour=2*B.index(h))
        (m,) = [b for b,(lo,hi) in bounds.items() if lo < dt < hi]
        check({'二':3,'四':5,'六':7}[lunar[0]] == B.index(m), 'month check')
        y = '甲子'
        pillars = (y,pillar(y[0],m,True),gz,pillar(gz[0],h))
        phases = ''.join(direct[x[1]] for x in pillars[1:])
        groups = ''.join(group(S.index(x)) for x in phases)
        rows.append(pillars)
        tags.append(ending(groups))
        print(day,pillars,phases,groups,tags[-1])
    check(tags == ['C','A','C','B'], 'order')
    for i,j,column in [(0,1,1),(2,3,2)]:
        a,b = rows[i],rows[j]
        check(sorted(a) == sorted(b) and a[column] == b[3] and a[3] == b[column], 'swap')
    check(rows[0][2] == rows[1][2] == '己未' and rows[2][1] == rows[3][1] == '辛未', 'fixed fields')
    # Competing anchor limited to the first pair, using the same forward order for 土、水.
    for y,m,d,h in rows[:2]:
        st = ''.join(S[(B.index(x[1])-B.index('申'))%12] for x in (m,d,h))
        check(ending(''.join(group(S.index(x)) for x in st)) == '-', st)
        print('己土 from 申',st)


def real_triplets(r):
    # 1974 only. Do not use the time of the jie or a day-switch convention.
    bounds = [datetime.fromisoformat(x).date() for x in r['jie_1974']]
    groups = defaultdict(dict)
    count = 0
    for i,(start,stop) in enumerate(zip(bounds,bounds[1:])):
        branch = B[(i+2)%12]
        for days in range(1,(stop-start).days):
            dt = start+timedelta(days=days)
            day = G[(dt-date(2000,1,7)).days%60]
            for hour in B[1:]:
                pillars = (pillar('甲',branch,True),day,pillar(day[0],hour))
                tag = ending([group((B.index(x[1])-11)%12) for x in pillars])
                key = tuple(sorted(pillars))
                groups[key].setdefault(tag,[]).append((dt.isoformat(),''.join(pillars)))
                count += 1
    winners = {k:v for k,v in groups.items() if set('ABC') <= v.keys()}
    print('1974',count,len(groups),len(winners))
    check((count,len(groups),len(winners)) == (3883,3549,4), '1974 results')
    check(set(winners) == {tuple(sorted(x)) for x in [
        ('丁卯','壬申','己酉'),('己卯','庚午','辛未'),('己卯','庚午','癸酉'),('己卯','庚午','乙亥')]}, 'all triples')
    actual = {tag:vals for tag,vals in winners[tuple(sorted(['丁卯','己酉','壬申']))].items() if tag!='-'}
    check(actual == {k:[tuple(v)] for k,v in r['triple_1974'].items()}, actual)
    for tag in 'ABC':
        print(tag,actual[tag])
    print('sets',sorted(winners))
    # On 1 April the lunar month has already changed, the jie has not.
    check(pillar('甲','辰',True) == '戊辰' and
          ending([group((B.index(x)-11)%12) for x in '辰申酉']) == 'B','lunar test')


def verify_files(r,folder):
    import fitz
    count = 0
    for name,rec in list(r['images'].items())+[(r['almanac']['name'],r['almanac'])]:
        f = folder/name
        check(f.stat().st_size == rec['bytes'] and sha256(f.read_bytes()).hexdigest()==rec['sha256'],name)
        with fitz.open(f) as doc:
            check(len(doc)==rec['total'],name)
            for key,im in rec.get('pages',{}).items():
                (img,) = doc[int(key)-1].get_images()
                check(img[0] == im['xref'], key)
                raw = doc.xref_stream_raw(img[0])
                check(len(raw)==im['bytes'] and sha256(raw).hexdigest()==im['sha256'], key)
                count += 1
            if 'checked' in rec:
                check(all(str(1974 + (p-462)//3) in doc[p-1].get_text() for p in rec['checked'] if p!=2), 'almanac')
                terms = []
                for page in [462,463,464,465]:
                    lines=doc[page-1].get_text().splitlines()
                    for field in ('小寒','立春','惊蛰','清明','立夏','芒种','小暑','立秋','白露','寒露','立冬','大雪'):
                        if field in lines:
                            k=lines.index(field)
                            terms.append(date(1974+(page-462)//3,int(lines[k+1]),int(lines[k+2])).isoformat())
                check(terms[1:14] == r['jie_1974'], 'printed transitions')
    check(count == 12, count)
    print('6 PDFs and 12 old-book image streams verified')


if __name__ == '__main__':
    cli = ArgumentParser()
    cli.add_argument('--dir',type=Path)
    folder = cli.parse_args().dir
    r = json.loads(P.with_name(P.stem+'-evidence.json').read_text(encoding='utf-8'))
    if folder:
        verify_files(r,folder)
    exhaustive()
    exchange(r)
    real_triplets(r)
