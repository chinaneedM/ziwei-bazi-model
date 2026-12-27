"""Volume 11 controls. No person lookup or product imports. Run with Python 3."""
from datetime import date, timedelta
from fractions import Fraction as F
from pathlib import Path
import json
import runpy

old = runpy.run_path(str(Path(__file__).with_name(
    "TIANWEN-R1-JINGJI-V28-PALACE-AND-HE-20261227.py")))
G, B, C, month, hour, fetus, require = (
    old[k] for k in "G B C month hour fetus require".split())


def step(gz, days):
    return C[(C.index(gz) + days) % 60]


def pair(gz):
    return G[(G.index(gz[0]) + 5) % 10] + B[(1 - B.index(gz[1])) % 12]


def span(starts):
    result = [(C.index(b) - C.index(a)) % 60 for a, b in zip(starts, starts[1:])]
    require(set(result) <= {29, 30}, "invalid consecutive months")
    return result


def julian_gz(year, m, d):
    # Integer Julian calendar JDN. No Gregorian reform correction for these dates.
    a = (14 - m) // 12
    y = year + 4800 - a
    return d + (153 * (m + 12*a - 3) + 2)//5 + 365*y + y//4 - 32083


def song():
    # Table records. Each suffix gives the 12th month start. Leap is an input.
    records = {991: (2, '丙寅'), 1051: (None, '戊寅'), 1111: (None, '己丑'),
               1171: (None, '辛丑'), 1231: (None, '壬子')}
    require([y for y in range(960, 1280) if C[(y-4) % 60] == '辛卯'] == list(records),
            "Song candidate years")
    checks = {y: [leap, gz, step(gz, 20)] for y, (leap, gz) in records.items()}
    require([y for y, row in checks.items() if row[0] == 2] ==
            [y for y, row in checks.items() if row[2] == '丙戌'] == [991], "year screen")
    starts = '辛未 庚子 庚午 己亥 戊辰 戊戌 丁卯 丁酉 丙寅 丙申 丙寅'.split()
    mm = span(starts)
    hist = {0: '辛未', 3: '己亥', 7: '丁酉', 9: '丙申', 10: '丙寅'}
    for i, gz in hist.items():
        require(starts[i] == gz, 'Song History 5')
    possible = [d for d in range(290, 301) if step(hist[0], d) == hist[10]]
    j1, j2 = julian_gz(991, 3, 19), julian_gz(992, 1, 8)
    require(possible == [j2 - j1] == [sum(mm)] == [295], "two endpoints")
    require([C[(i + 49) % 60] for i in (j1, j2)] == ['辛未', '丙寅'], "Julian check")
    first, last = (step(hist[i], 20) for i in (0, 10))
    require([first, last, pair(last), step(last, -300)] ==
            ['辛卯', '丙戌', '辛卯', step(hist[0], 15)], "day labels")
    blocks = [mm[0]-20, sum(mm[1:]), 21]
    require(blocks == [9, 266, 21] and mm[1:].count(29) == 4 and sum(blocks) == 296,
            "end blocks")
    require([month('辛卯', '丑'), hour(last, '亥'), pair('己亥')] ==
            ['辛丑', '己亥', '甲寅'], "adjacent example, no identity inference")
    return dict(screen=checks, new_moons=starts, lengths=mm, hist_by_offset=hist,
                jdn=[j1, j2], days=[first, last], elapsed=possible[0], blocks=blocks,
                inclusive=sum(blocks), alternative_300=['閏二月十六', step(last, -300)])


def winter(y):
    t = (550375 + (y - 1384)*3652425) % 600000
    require(t == (550600 + (y - 1281)*3652425) % 600000, 'epoch agreement')
    return t


def ming():
    starts = '丙申 乙丑 乙未 甲子 甲午 癸亥 壬辰 壬戌 辛卯 辛酉 庚寅 庚申 庚寅 庚申'.split()
    mm = span(starts)
    # Day zero is the first day of the third month of Wanli 14.
    offsets = [sum(mm[:i]) for i in range(len(starts))]
    origin = date(1586, 4, 19)
    w = offsets[8] + 12
    q = F(3652425, 240000)
    t, t0 = winter(1587), winter(1586)
    a = w + F(t % 10000, 10000)
    a0 = a - 24*q
    require(t == 392650 and t0 == 340225 and a0 % 1 == F(225, 10000)
            and step(starts[0], w) == '癸卯' and step(starts[0], int(a0//1)) == '戊戌',
            'winter anchors')
    for i, gz in zip(offsets, starts):
        require(C[((origin + timedelta(days=i)).toordinal()+1721425+49) % 60] == gz,
                'Gregorian check')
    def info(i):
        k = next(k for k in range(len(mm)) if offsets[k] <= i < offsets[k+1])
        day = i-offsets[k]+1
        y, m = 1586+(k+2)//12, 1+(k+2) % 12
        yy = C[(y-4) % 60]
        z = a if y == 1587 else a0
        indices = [n for n in range(1, 13) if z+(2*n+1)*q < i and i+1 < z+(2*n+3)*q]
        require(len(indices) == 1, "require full civil day inside one mean-term month")
        return dict(ymd=[y,m,day], civil=(origin + timedelta(days=i)).isoformat(),
                    gz=step(starts[k],day-1), since_winter=i-int(z//1),
                    lunar=month(yy,B[(m+1) % 12]), jie=month(yy,B[(indices[0]+1) % 12]))
    out = []
    for k, d in [(11,5),(12,5),(12,15),(12,25)]:
        i = offsets[k]+d-1
        x, f = info(i), info(i-300)
        require(x['gz'] == f['gz'] and x['lunar'] == x['jie'], 'same sexagenary day')
        base = ['丁亥', x['jie'], x['gz'], hour(x['gz'],'戌')]
        opts = [fetus(x['jie']),f['lunar'],f['jie']]
        counts = [sum(gz[0] == '甲' for gz in base+[v]) for v in opts]
        out.append(dict(target=x, earlier=f, trial=base, month_options=opts, counts=counts))
    require([r['counts'] for r in out] == [[3,2,2],[3,3,4],[3,4,4],[3,4,4]],
            "Jia comparisons before any palace")
    require(offsets[12]-offsets[2] == 295 and
            len(set(out[3]['trial'][1:] + [out[3]['earlier']['jie']])) == 4,
            'distinct pillars for the last trial')
    require(out[0]['trial'] == old['wanli']()['columns'][:4] and
            out[2]['trial'] == '丁亥 甲辰 甲辰 甲戌'.split(), "two trials")
    require([r['earlier']['ymd'] for r in out] ==
            [[1586,3,29],[1586,4,30],[1586,5,10],[1586,5,20]], "calendar positions")
    # A lunar month can contain zero or one match. Do not silently advance it.
    h = pair(out[0]['target']['gz'])
    matches = [info(i) for i in range(offsets[1],offsets[3]) if step(starts[0],i) == h]
    require(len(matches) == 1 and matches[0]['ymd'] == [1586,4,25]
            and matches[0]['jie'] == '甲午' and h == '己丑', 'month disagreement')
    return dict(starts=starts, spans=mm, winter=[t0,t], rows=out,
                pair_day=matches[0], pair_elapsed=offsets[11]+4-(offsets[1]+24))


def limits():
    # Mean term month width. Keep the same time of day (any in the whole day
    # for the four Ming cases). The number of crossed boundaries is 9 or 10.
    length = F(3652425,120000)
    require(9*length < 300 < 10*length, "months crossed")
    ix = [(B.index('卯')-n) % 12 for n in [10,9]]
    require([B[j] for j in ix] == ['巳','午'] and
            [m for m in range(1,13) if old['palace'](old['sun'](m),'未') == '未'] == [2],
            'Wei exclusion, aligned month and solar proxy only')
    require(month('乙丑','卯') == '己卯' and fetus('己卯') == '庚午' and
            fetus('乙卯') == '丙午', 'two transmitted readings')
    return dict(width=str(length), earlier_branches=[B[j] for j in ix],
                stem_controls={'乙卯':fetus('乙卯'),'己卯':fetus('己卯')})


if __name__ == '__main__':
    print(json.dumps(dict(song=song(), ming=ming(), limits=limits()), ensure_ascii=False))
