"""甲生夹命例。只核位置。所有日数为名义日。"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

P = Path(__file__)
D = json.loads(P.with_name(P.stem + '-evidence.json').read_bytes())
B, G = '子丑寅卯辰巳午未申酉戌亥', '甲乙丙丁戊己庚辛壬癸'
Z = range(12)
N = (2,2,6,6,3,3,5,5,4,4,6,6)  # 甲年，命从子起


def ck(ok, desc):
    if not ok:
        raise ValueError(desc)


def read(folder):
    idx = {}
    for name, expected in D['indices'].items():
        raw = P.with_name(name).read_bytes()
        ck(sha256(raw).hexdigest() == expected, name)
        j = json.loads(raw)
        idx.update({k:j[k] for k in ('years','rows','A_normalized','X_normalized','F10_abbreviations') if k in j})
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


def group(z):
    # First traverse the two groups from 紫、府. Only then check the closed forms.
    out = {}
    for start, step, order in [(z,-1,'紫机.日武同..廉...'),
                               ((4-z)%12,1,'府阴贪巨相梁杀...破.')]:
        for j, name in enumerate(order):
            if name != '.':
                out[name] = (start+step*j)%12
    ck(len(out)==14 and out['廉']==(z-8)%12 and out['破']==(2-z)%12, z)
    return out


def place(n, day):
    q = (day+n-1)//n
    r = n*q-day
    return (1+q+(r if r%2 == 0 else -r)) % 12


def neighbours(m):
    return {(m-1)%12, (m+1)%12}


def ring(data):
    ck(all(x[3:7] == list('甲子亥丑') for x in D['fragments'].values()), '引例')
    ck(all(group(B.index(a))['府']==B.index(b) for a,b in D['F7_witness']), '府')
    for n, stars in D['A_days'].items():
        for z, days in stars.items():
            ck([d for d in range(1,31) if B[place(int(n),d)]==z] == days, (n,z))
    tri = {}
    for first, second in combinations('廉破武',2):
        pairs = [(B[m],B[z]) for m,z in product(Z,repeat=2)
                 if {group(z)[first],group(z)[second]} == neighbours(m)]
        tri[first+second] = pairs
    print('分对', tri)
    ck(tri == {'廉破':[('卯','子'),('卯','戌'),('酉','辰'),('酉','午')],
               '廉武':[], '破武':[('巳','申'),('巳','戌'),('亥','寅'),('亥','辰')]}, tri)
    ck(all((group(z)['廉']+group(z)['破'])%12 == 6 for z in Z), '支和')
    ck(not any(neighbours(0) <= {group(z)[k] for k in '廉破武日'} for z in Z), '甲子邻位')
    # No assumption that the 科 and 忌 columns coincide between witnesses.
    tr = str.maketrans('貞機月貪', '廉机阴贪')
    orders = [[row[:2] for row in data[k].translate(tr).split()]
              for k in ['A_normalized','X_normalized','F10_abbreviations']]
    ck(orders[0] == orders[1] == orders[2] and len(orders[0])==10, orders)
    alternatives = []
    for g, (a,b) in zip(G, orders[0]):
        for z in Z:
            pair = ''.join(B[group(z)[s]] for s in a+b)
            if set(pair) == set('亥丑'):
                alternatives.append((g,a+b,B[z],pair))
    ck(alternatives == [('丁','阴同','辰','丑亥'),('丁','阴同','午','亥丑')], alternatives)
    print('十干禄权', alternatives)
    shifts = [(i,j) for i,j in product(Z,repeat=2) if any(
        (group(z)['廉']+i)%12==11 and (group(z)['破']+j)%12==1 for z in Z)]
    ck(len(shifts)==12 and all((i+j)%12==6 for i,j in shifts), shifts)


def borrowed():
    # Keep direct position, allow borrowing only into vacant cells, or allow either.
    for a,b in [(11,1),(1,11)]:
        both, vacancy = [], []
        for z in Z:
            s = group(z)
            missing = [m for k,m in [('廉',a),('破',b)] if s[k]!=m]
            if any((s[k]-m)%6 for k,m in [('廉',a),('破',b)]):
                continue
            ck(len(missing)==1, (z,missing))
            both.append(B[z])
            if not set(missing).intersection(s.values()):
                vacancy.append(B[z])
        expected = (['丑','未'],['丑']) if a==11 else (['卯','酉'],[])
        ck((both,vacancy)==expected, (a,b,both,vacancy))
        print('廉破次序',B[a]+B[b],'任意借',both,'仅空宫借',vacancy)
    for z, names in [('丑',['','紫破','廉贪','相']), ('未',['廉贪','相','','紫破'])]:
        s = group(B.index(z))
        ck([''.join(k for k in s if B[s[k]]==x) for x in '亥丑巳未']==names, z)


def calendar():
    dates, counts = defaultdict(set), Counter()
    for m,h,d in product(range(1,13),Z,range(1,31)):
        life = (m+1-h)%12
        z = place(N[life],d)
        s = group(z)
        counts['all'] += 1
        if life==0:
            counts['子'] += 1
            if s['廉']==11:
                dates['子廉'].add(d)
            if s['破']==1:
                dates['子破'].add(d)
            counts['题例'] += int(s['廉']==11 and s['破']==1)
        if {s['廉'],s['破']}==neighbours(life):
            dates[B[life]].add(d)
            counts['夹'] += 1
    ck([counts[k] for k in ('all','子','题例','夹')] == [4320,360,0,144], counts)
    ck(dates == {'子廉':{12,13}, '子破':{1,24,25}, '卯':{7,9,19,26},
                 '酉':{2,10,12,15,20,21,23,29}}, dates)
    print('甲', counts, {k:sorted(v) for k,v in dates.items()})
    hits = [(m,B[h]) for m,h in product(range(1,13),Z)
            if {(m+1-h)%12,(m+1+h)%12} == {1,3}]
    ck(hits == [(1,'丑'),(1,'亥'),(7,'巳'),(7,'未')], hits)
    print('身命丑卯', hits)
    for pair, mid in [('亥酉','戌'),('巳卯','辰')]:
        ck({B.index(x) for x in pair} == neighbours(B.index(mid)), pair)
    for z, days in [('辰',[1,9,11]), ('午',[7,15,17])]:
        ck([d for d in range(1,31) if B[place(3,d)]==z] == days, z)


def actual(data):
    observed = {}
    for k, year in data['years'].items():
        if year[0]!='甲':
            continue
        m,h,z,l,q,ke,ji,_ = data['rows'][k]
        s = group(B.index(z))
        ck([B[s[a]] for a in '廉破武日'] == [l,q,ke,ji], k)
        observed[k] = l+q
    ck(len(observed)==17 and {k for k,v in observed.items() if v[0]=='亥'} ==
       {'244R','244L'} and all(v[1]!='丑' for v in observed.values()), observed)
    print('A甲', len(observed), Counter(observed.values()))
    for side, (year,m,d,h,life,n,z,l,q) in D['A244'].items():
        k = '244'+side
        ck(year == data['years'][k] and data['rows'][k][:5] == [m,h,z,l,q], k)
        ck(B[(m+1-B.index(h))%12]==life and N[B.index(life)]==3 and n=='木三', k)
        ck(B[place(3,d)]==z and l+q=='亥未', k)


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--dir', type=Path, help='同名图件目录，选用此项需 PyMuPDF')
    data = read(parser.parse_args().dir)
    ring(data)
    borrowed()
    calendar()
    actual(data)
