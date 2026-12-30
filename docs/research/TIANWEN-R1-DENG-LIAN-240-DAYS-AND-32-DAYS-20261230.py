"""Independent checks for A237 left. See adjacent report for scope and sources."""
from argparse import ArgumentParser
from datetime import date, timedelta
from hashlib import sha256
from pathlib import Path
import json

B = "子丑寅卯辰巳午未申酉戌亥"
T = "甲乙丙丁戊己庚辛壬癸"
G = [T[i % 10] + B[i % 12] for i in range(60)]
P = Path(__file__)


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def plus(s, n):
    return G[(G.index(s)+n) % 60]


def load_table(path):
    data = path.read_bytes()
    check(sha256(data).hexdigest() == 'e8ca2676bc3ade543d8ba6f9f4de255b6a54c55134bbe172e474e60e34f67ee1', 'table')
    s = data.decode()
    start = s.index('[', s.index('function ChineseToGregorian()'))
    return json.loads(s[start:s.index('];}', start)+1])


def checks(y, r, t):
    chart, old = r['chart'], r['other']
    born, m, d, _ = chart['birth']
    exam, age, em, ed = old['exam']
    birth = exam + 1 - age
    table = t[birth+105]
    check(table[0] == birth == y and table[14] == 0, 'year or leap month')
    s, sm, sd, z, zm, zd, za = old['stele']
    a, b, c, f, j = old['starts']
    check(s == born == G[(birth-4) % 60] and (sm, sd) == (em, ed), 'birth')
    # Nine consecutive lunations, 29 or 30 days. Independently of table offsets.
    gaps = [i for i in range(29*9, 30*9+1) if plus(a,i) == b]
    check(gaps == [266] and table[m]-table[em] == gaps[0], gaps)
    check(plus(a,ed-1) == plus(b,d-1) == '辛亥' and gaps[0]+d-ed == 240, 'cycle')
    edges = table[1:13] + [table[1]+table[15]]
    lengths = [i-j for i,j in zip(edges[1:],edges)]
    check(set(lengths) == {29,30} and sum(lengths) == 354, 'lengths')
    starts = old['starts381_390']
    lens = [(G.index(n)-G.index(m)) % 60 for m,n in zip(starts,starts[1:])]
    check(starts[0] == a and starts[-1] == b and lens == lengths[:9], lens)
    check(old['titles381_390'] == [31]*4+[32]+[31]*5, 'year headings')
    also = t[y+106]
    check(also[0] == y+1 and also[14] == 3, '1553')
    alt = [plus(a,table[15]+also[n]-also[1]) for n in (5,6)]
    check(alt == ['丙午','丙子'] and alt != starts[4:6], 'other year')
    print('months',lens,'next year',alt)
    dates = [(mo,k) for mo,n in enumerate(lengths,1) for k in range(1,n+1)
             if plus(a,table[mo]-table[1]+k-1) == '辛亥']
    check(dates == [(1,28),(3,29),(5,30),(8,1),(10,2),(12,3)], dates)
    end, end_age, cm, cd = chart['side']
    y1, y2 = y+za-1, y+end_age-1
    check((y1,y2) == (1599,1600) and plus(s,za-1) == z and plus(s,end_age-1) == end, 'ages')
    u,v = t[y1+105],t[y2+105]
    check(u[0] == y1 and v[0] == y2 and u[14] == 4 and v[14] == 0, 'late leap')
    check((plus(c,zd-1),plus(f,cd-1),plus(j,15)) == ('壬午','甲寅','乙酉'), 'event days')
    check(u[1]+u[15]-u[zm] == (G.index(f)-G.index(c)) % 60 == 30, 'last month')
    check(plus(f,v[12]-v[1]) == j, 'month twelve')
    e1 = date(y1,1,1)+timedelta(days=u[zm]+zd-2)
    e2 = date(y2,1,1)+timedelta(days=v[cm]+cd-2)
    check((e2-e1).days == 30+cd-zd == 32 and (e1,e2) == (date(1600,1,22), date(1600,2,23)), 'death dates')
    for dt, stem in [(e1,'壬午'),(e2,'甲寅')]:
        check(plus('甲子',(dt-date(2000,1,7)).days) == stem, 'day anchor')
    print('辛亥 dates',dates,'birth gap',gaps[0]+d-ed,'death',e1,e2)
    return dates, lengths


def pos(*vals):
    return ''.join(B[x%12] for x in vals)


def slots(m,d,h):
    return pos(m+1-h,m+1+h,m+3,11-m,10-h,4+h,m+2+d,12-m-d)


def purple(d):
    return pos(1+(d+1)//2-(d%2))


def replay(obj, dates, lengths):
    chart = obj['chart']
    _,m,d,h = chart['birth']
    goal = chart['places']
    check(len(goal) == 8 and slots(m,d,B.index(h)) == '未卯丑丑午申寅子','labels')
    check(T[(2*T.index('壬')+2+(B.index('未')-2))%10] == '丁','丁未')
    for branch,ds in obj['other']['w2'].items():
        check([k for k in range(1,31) if purple(k) == branch] == ds, 'water table')
    def match(m,d,h):
        fields = slots(m,d,h)
        return fields[0] == goal[0] and fields[2:] == goal[2:] and purple(d) == chart['major'][0]
    hits = [(i,k,B[j]) for i,size in enumerate(lengths,1)
            for k in range(1,size+1) for j in range(12) if match(i,k,j)]
    check(hits == [(10,2,'辰'),(10,26,'辰')],hits)
    day_hits = [(m,d,b) for m,d,b in hits if (m,d) in dates]
    check(day_hits == [(10,2,'辰')],day_hits)
    other = [slots(1,28,v) for v in range(12)]
    check([v for v,s in enumerate(other) if s[0]=='未'] == [7] and other[7] == '未酉辰戌卯亥未未',other)
    check(len({s[2:4]+s[6:] for s in other}) == 1 and purple(28) == '卯', 'exam')
    z = B.index(purple(d))
    f = 4-z
    ring = pos(z,z-1,z-3,z-4,z-5,z-8,f,f+1,f+2,f+3,f+4,f+5,f+6,f+10)
    check(ring == chart['major'],ring)
    def limits(age):
        return pos(B.index(goal[0])+1+(age-2)//10,10+age-1,age-1)
    check(limits(49) == chart['limits'] and limits(48) == '子酉亥','limits')
    print('354 x 12',hits,'plus 辛亥',day_hits,'age 48/49',limits(48),limits(49))


if __name__ == '__main__':
    ap = ArgumentParser()
    ap.add_argument('table', type=Path)
    ap.add_argument('--dir', type=Path)
    arg = ap.parse_args()
    evidence = json.loads(P.with_name(P.stem+'-evidence.json').read_text(encoding='utf-8'))
    if arg.dir:
        for name,source in evidence['sources'].items():
            file = arg.dir/name
            check(file.stat().st_size == source['bytes'] and sha256(file.read_bytes()).hexdigest() == source['sha256'], name)
        print(len(evidence['sources']), 'source objects checked')
    replay(evidence, *checks(1552, evidence, load_table(arg.table)))
