"""Research-only conditional comparisons. Uses the adjacent, pinned R1 enumeration."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import runpy

prior = runpy.run_path(str(Path(__file__).with_name(
    'TIANWEN-R1-LIXUZHONG-ANNOTATION-ORDER-20261227.py')))
G, B, C, CL, PAIRS, month, hour, fetus, require = [
    prior[k] for k in 'G B C CL PAIRS month hour fetus require'.split()]


def palace(s, h):
    return B[(B.index(s) + 3 - B.index(h)) % 12]


def sun(m, shift=0):
    return B[(1 - m + shift) % 12]


def complete(row, p):
    """Independent literal HE expansion from the five given stems + 5+1 branches."""
    stems = {x[0] for x in row}
    branches = {x[1] for x in row} | {p}
    tg = set().union(*(set(G[i]+G[i+5]) for i in range(5)
                       if G[i] in stems or G[i+5] in stems))
    dz = set().union(*(set(pair) for pair in PAIRS if branches.intersection(pair)))
    return tg == set(G) and dz == set(B)


def replay():
    for h, s in product(B, B):
        # place h at s, count h itself once, stop on Mao
        mark, cell = B.index(h), B.index(s)
        while mark != 3:
            mark, cell = (mark+1) % 12, (cell+1) % 12
        require(palace(s, h) == B[cell], 'palace direction')
    require({palace(s, '卯') for s in B} == set(B)
            and all(palace(s, '卯') == s for s in B), 'Mao anchor')
    shifts = [-1, 0, 1]
    cols = [Counter() for _ in shifts]
    before, wang, flags = Counter(), {}, Counter()
    data = {}
    cases = prior['permute']()[1]
    tested = 0
    dh = [(d, hour(d, h)) for d, h in product(C, B)]
    for y, m in product(C, range(1, 13)):
        z = month(y, B[(m + 1) % 12])
        f = fetus(z)
        for d, h in dh:
            tested += 1
            row = (y, z, d, h, f)
            if len({G.index(x[0]) % 5 for x in row}) != 5:
                continue
            covered = {CL[x[1]] for x in row}
            if len(covered) != 5:
                continue
            gap, = set(PAIRS)-covered
            before[gap] += 1
            good = ''.join(s for s in B if complete(row, palace(s, h[1])))
            require(len(good) == 2 and {palace(s, h[1]) for s in good} == set(gap),
                    'inverse gap')
            hits = []
            for idx, shift in enumerate(shifts):
                p = palace(sun(m, shift), h[1])
                ok = p in gap
                require(ok == (sun(m, shift) in good), 'formal classes')
                hits.append(int(ok))
                cols[idx][gap] += int(ok)
            flags[''.join(map(str, hits))] += 1
            key = ' '.join(row)
            if key in cases:
                wang[key] = dict(required_sun=good, proxy=sun(m),
                                 palace=palace(sun(m), h[1]), hits=hits)
            if set(x[0] for x in row) == set('甲戊庚辛壬'):
                data[key] = hits
    rows = {p: [before[p]]+[c[p] for c in cols] for p in PAIRS}
    require(tested == 518400 and sum(before.values()) == 2496, 'prior search space')
    require(wang.keys() == cases and len(data) == 60, 'prior subsets')
    require([sum(c.values()) for c in cols] == [376,416,504], 'solar shifts')
    require([sum(col) for col in zip(*data.values())] == [14,14,10], 'Jingji stems')
    require(flags == {'000':1328,'001':408,'010':288,'100':344,'011':96,'110':32},
            'overlap of solar shifts')
    return dict(tested=tested, gap=rows, hits_by_shift=[sum(c.values()) for c in cols],
                shift_order=shifts, mask=flags, wang=wang,
                jing_stems_only=[sum(col) for col in zip(*data.values())])


def day_windows():
    # Previous month 11, possible leap 11, month 12, month 1, optionally month 2. No birth time in annals.
    rows = [(1534, '己亥 己巳 戊戌 戊辰', 1, '戊辰'),
            (1544, '辛丑 辛未 庚子', 19, '戊午'),
            (1594, '辛亥 辛巳 庚戌', 19, '戊辰'),
            (1604, '癸丑 壬午 壬子', 7, '戊午')]
    q = F(3652425, 240000)
    def calc(first, n):
        return C[(C.index(first)+n-1) % 60]
    require([calc('庚辰', j) for j in (18, 19, 20)] == ['丁酉','戊戌','己亥'],
            '1594 first month dates')
    require(calc('庚戌', 19) == '戊辰', '1594 second month')
    out = {}
    for y, starts, ordinal, expected in rows:
        ss = starts.split()
        spans = [(C.index(b)-C.index(a)) % 60 for a,b in zip(ss,ss[1:])]
        require(set(spans) <= {29,30}, starts)
        t = (550375 + (y-1384)*3652425) % 600000
        require(t == (550600 + (y-1281)*3652425) % 600000, 'prior epoch')
        w, part = divmod(t, 10000)
        offset = (w-C.index(ss[0])) % 60
        require(offset < spans[0], 'winter day in month 11')
        day = sum(spans)-offset + ordinal-1
        require(calc(ss[-1], ordinal) == expected == C[(w+day) % 60], 'ordinal')
        a, b = day+F(5,24), day+F(7,24)
        base = F(part, 10000)
        start, rain, end = [base+j*q for j in (3,4,5)]
        require(start <= a < b <= end, 'Yin month window')
        require(base+2*q+6 < a and b < base+6*q+2, 'neighbour boundaries')
        change = rain+2
        s = '子' if b <= change else '亥' if a >= change else '子亥'
        yy, hh = C[(y-4) % 60], hour(expected, '卯')
        mm = month(yy, '寅')
        row = (yy, mm, expected, hh, fetus(mm))
        require(' '.join(row) in prior['permute']()[1], 'explicit four cases')
        nominal = 12 if y == 1594 else len(ss)-2
        obs = [sun(1), sun(nominal), s]
        lunar_y = C[(y - 4 - (nominal == 12)) % 60]
        lunar_m = month(lunar_y, B[(nominal+1) % 12])
        lunar = (lunar_y, lunar_m, expected, hh, fetus(lunar_m))
        out[y] = dict(starts=ss, spans=spans, winter=t, winter_ordinal=offset+1,
                      date_offset=day, day=expected, formal_row=row,
                      terms=[str(f) for f in [start, rain, change, end]],
                      mao=[str(a), str(b)], sun_options=obs,
                      fits=[[complete(row,palace(p,hh[1])) for p in v] for v in obs],
                      lunar_row=lunar, both_lunar=complete(lunar, sun(nominal)))
    require([v['date_offset'] for v in out.values()] == [63,61,49,46], 'winter offsets')
    require([v['sun_options'][2] for v in out.values()] == ['子亥','子','子','子'], 'crossing')
    require([v['both_lunar'] for v in out.values()] == [False,True,False,True], 'boundary')
    require(out[1534]['terms'][2] == str(63+F(229,800)), 'conditional crossing')
    require(out[1594]['formal_row'][0] != out[1594]['lunar_row'][0], 'before new year')
    return out



def six_places():
    # Extra assumption only: the later Sanming palace stem follows year-to-month.
    require(month('甲子', palace(sun(3), '戌')) == '丁卯', 'Sanming example')
    data = {}
    for label, years, side, target in [
        ('甲年未', C[::10], 1, '未'),
        ('甲年丑', C[::10], 1, '丑'),
        ('亥年甲', C[11::12], 0, '甲'),
    ]:
        counts = [0]*12
        examples = {}
        eligible = 0
        for y,m,d,h in product(years, range(1,13), C, B):
            mm = month(y, B[(m+1) % 12])
            row = [y,mm,d,hour(d,h),fetus(mm)]
            n = sum(x[side] == target for x in row)
            require(n < 4, 'capacity with five')
            if n != 3:
                continue
            eligible += 1
            for j in range(12):
                s = sun(m,j)
                p = month(y, palace(s,h))
                if p[side] == target:
                    counts[j] += 1
                    examples.setdefault(j if j<=6 else j-12, [*row, s, p])
        data[label] = dict(three_before=eligible, four_by_shift=counts,
                           first_by_shift=examples)
    require([r['three_before'] for r in data.values()] == [60,60,144], 'five places')
    require([r['four_by_shift'][0] for r in data.values()] == [0,0,18], 'six places')
    return data


def wanli():
    y = 1587
    stars = '辛卯 辛酉 庚寅 庚申'.split()
    t = (550375 + (y-1384)*3652425) % 600000
    require(t == (550600 + (y-1281)*3652425) % 600000 == 392650, 'Wanli winter')
    w = (t//10000-C.index(stars[0])) % 60
    spans = [(C.index(b)-C.index(a)) % 60 for a,b in zip(stars,stars[1:])]
    n = sum(spans)-w+4
    require(spans == [30,29,30] and w == 12 and n == 81, 'four new moons')
    d = C[(C.index(stars[-1])+4) % 60]
    require(C[(t//10000+n) % 60] == d == '甲子', 'fifth day')
    q, a = F(3652425,240000), F(t % 10000,10000)
    require(a+4*q+2 < a+5*q <= n+F(19,24) < n+F(21,24) < a+6*q+2 < a+7*q,
            'Mao month, between conditional solar boundaries')
    yy, m = C[(y-4) % 60], 2
    mm, hh = month(yy,'卯'), hour(d,'戌')
    columns = [yy, mm, d, hh, fetus(mm), month(yy,palace(sun(m),hh[1]))]
    require(columns == '丁亥 癸卯 甲子 甲戌 甲午 甲辰'.split(), 'assigned Xu')
    return dict(starts=stars, offset=n, assumed_hour='戌', columns=columns,
                jia_counts=[sum(x[0]=='甲' for x in columns[:k]) for k in [4,5,6]])


def mansions():
    order = '角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫'
    require(len(order) == len(set(order)) == 28, 'mansion list')
    runs = {str(k): ''.join(order[(order.index('危') + i*k) % 28] for i in range(11))
            for k in [1,-1]}
    require([r[9] for r in runs.values()] == ['參', '氐'], 'tenth inclusive')
    return runs


if __name__ == '__main__':
    result = dict(branch=replay(), six=six_places(), wanli=wanli(), dates=day_windows(), mansions=mansions())
    print(json.dumps(result, ensure_ascii=False, indent=2))
