"""Zeng Lugong, 999 CE. Independent exact checks, not a calendar implementation.
Usage: python3 FILE [calendarData.js [directory-of-PDFs]].
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import accumulate
from pathlib import Path
import json
import sys

CYCLE = tuple("甲乙丙丁戊己庚辛壬癸"[n % 10] + "子丑寅卯辰巳午未申酉戌亥"[n % 12]
              for n in range(60))
ROWS = {999: (20, 50, 79, 31, 62), 1059: (46, 76, 105, 31, 61),
        1119: (43, 72, 102, 30, 60)}
D = 2940
V = (30543977 + 999 - 981) * 214764
LAST = V - V % 17364
M = 29*D + 1560
STEP = F(15*D) + F(1285, 2)


def eq(x, y):
    if x != y:
        raise ValueError((x, y))
    return x


def day(y, n):
    return CYCLE[(1721423 + 365*(y-1) + (y-1)//4 + n + 49) % 60]


def hour(d, z):
    return CYCLE[(12 * (CYCLE.index(d) % 5) + "子丑寅卯辰巳午未申酉戌亥".index(z)) % 60]


def birthday():
    eq(1078-80+1, 999)
    eq([CYCLE[(y-4) % 60] for y in ROWS], ["己亥"]*3)
    eq([y for y in range(960, 1127) if CYCLE[(y-4) % 60] == "己亥"], list(ROWS))
    eq([1 + (CYCLE.index(s) - CYCLE.index("丙子")) % 60 for s in ("戊戌","己亥")], [23,24])
    fmt = {}
    for y,(a,b,c,j,k) in ROWS.items():
        spring = [n for n in range(1, 122) if day(y,n) == "乙酉"]
        fmt[y] = (spring, [n for n in spring if j <= n < k],
                  [n for n in spring if a <= n < b], day(y,b))
    eq(fmt, {999: ([50,110],[50],[],"乙酉"), 1059: ([35,95],[35],[],"丙寅"),
             1119: ([20,80],[],[],"丁丑")})
    eq([day(999,n) for n in (20,31,46,50,62,64,74,79)],
       "乙卯 丙寅 辛巳 乙酉 丁酉 己亥 己酉 甲寅".split())
    eq([hour(d,"丑") for d in ("乙酉","己酉","己亥")], ["丁丑","乙丑","乙丑"])
    eq(hour("乙酉","酉"), "乙酉")
    eq([CYCLE[(12*(CYCLE.index("己亥") % 5)+m+1) % 60] for m in (1,2)],
       ["丙寅","丁卯"])
    # Limited diagnostic: where does the group 丙丁酉亥 occur at the chosen hours?
    def contains_pair(month, date, z):
        s = "己亥" + month + date + hour(date,z)
        return sorted(ch for ch in s if ch in "丙丁酉亥")
    eq(contains_pair("丙寅","乙酉","丑"), sorted("亥丙酉丁"))
    eq(contains_pair("丁卯","乙酉","丑"), sorted("亥丁酉丁"))
    eq(contains_pair("丙寅","乙酉","酉"), sorted("亥丙酉酉"))
    eq(contains_pair("丁卯","己酉","丑"), sorted("亥丁酉"))
    print("Yiyou, solar month 1, lunar month 1, first of month 2", fmt)


def mean():
    eq(30543977 + 1281-981, 30544277)
    eq(V, 6559750542180)
    eq(V % 17364, 14628)
    eq(5*214764, STEP*24)
    eq(M, 5*17364)
    eq(M, (7*D+1125)*4)
    eq((17364*5-1560)//29, 2940)
    eq((214764*5-24*F(1285,2))/(24*15), 2940)
    eq([29*d+1560-5*17364 for d in (940,2940,2990)], [-58000,0,1450])
    sol = V % 70560 * 5
    eq(divmod(sol,D), (17,120))
    eq(day(999,-14), "辛巳")
    yq = [sol+i*STEP for i in range(6)]
    dates = [-14+int(t//D)-17 for t in yq]
    eq(dates, [-14,1,16,31,46,62])
    eq([day(999,n) for n in dates], [CYCLE[int(t//D)%60] for t in yq])
    eq([t % D for t in yq[3:]], [F(4095,2),2690,F(785,2)])
    mean0 = LAST % 105840 * 5
    eq(divmod(mean0,D), (112,480))
    base = mean0+3*M
    eq(divmod(base,D), (200,2220))
    eq(day(999,49), CYCLE[200%60])
    eq(divmod((base-yq[4]) % (60*D), D), (2,2470))
    return base


def corrected(base, emend):
    # In units of 1/10000 fen. One tabular revolution = 5 times the divisor.
    mod = 162021204 if emend else 162001204
    period = 5*mod
    raw = LAST*10000 % mod * 5
    residual = (raw + 3*(M*10000-period)) % period
    eq(residual, (LAST+3*17364)*10000 % mod * 5)
    first = divmod(raw, D*10000)
    a,r = divmod(residual, D*10000)
    quarter = [(F(i*period, 40000) % D) for i in (1,2,3,4)]
    if emend:
        eq(first, (2,24228420))
        eq((a,r), (8,22110360))
        eq(period, 27*D*10000+16306020)
        eq(M*10000-period, D*10000+28693980)
        eq(max(abs(x-y) for x,y in zip(quarter,[2612,2285,1958,1632])) < 2,True)
        moon = 1128-F(102*r, D*10000)
    else:
        eq(first, (18,10830760))
        eq((a,r), (24,9012700))
        eq(27*D*10000+16306020-period, 100000)
        moon = -843+F(191*r, D*10000)
    # Conditional bounds alone, not a choice of interpolation.
    low,high = (base % D + moon + x for x in (475,518))
    if emend:
        eq((int(low-D),int(high-D)),(806,849))
        eq(D*F(5,24) < low-D < high-D < D*F(7,24), True)
        eq(24*(low-D) > 4*D, True)
    else:
        eq((int(low),int(high)),(1910,1953))
        eq(0 < low < high < D, True)
    print("modulus*1e4",mod,"moon",round(float(moon),4),
          "raw end fen", [round(float(u), 4) for u in (low,high)])
    return low,high


def sensitivities():
    # Counterfactual: retain the printed increment instead of direct reduction.
    r = F(8350)
    linear = 475 + 43*r/STEP
    mean_rate = F(43*120,1826)
    gap = F((14-43)*120,1826)
    start = mean_rate-gap/2
    delta = gap*120/1826
    n,t = divmod(r/D, 1)
    daily = 475 + n*start + n*(n-1)//2*delta + t*(start+n*delta)
    eq([int(x) for x in (linear,daily)], [483,485])
    for mod, phase, c, f in ((162001204,(25,9312700),-657,229),
                              (162021204,(9,22710360),1026,-141),
                              (162021204,(8,22110360),1128,-102)):
        step = 58093980 if phase[0] == 8 else 68093980
        rem = (LAST*10000%mod*5+3*step)%(5*mod)
        eq(divmod(rem,D*10000),phase)
        moon = c + F(f*phase[1],D*10000)
        tests = [2220 + x + moon for x in (linear,daily)]
        if phase[0] == 25:
            eq([int(x) for x in tests],[2118,2120])
        elif phase[0] == 8:
            eq([int(x-D) for x in tests],[814,816])
        else:
            eq(min(tests) > D+F(4*D,24), True)
        print("advance", step, phase[0]+1, [round(float(x),3) for x in tests])


def month_order():
    # No date supplied for any conjunction. Check that the mean Zhongqi stays
    # within its month if the mean first-day number changes by -1, 0, 1 or 2.
    for y, n in [(987,2),(991,2),(999,3)]:
        v = (30543977+y-981)*214764
        w = 5*(v%70560) % (60*D)
        p = w-5*(v%17364)
        eq(p % (60*D), ((v-v%17364)%105840*5) % (60*D))
        starts = [(p+i*M)//D for i in range(n+2)]
        zq = [int((w+2*i*STEP)//D) for i in range(n+1)]
        eq(all(starts[i]+2 <= t < starts[i+1]-1 for i,t in enumerate(zq)),True)
        if y == 999:
            eq(starts,[-8,21,51,80,110])
            eq(zq,[17,47,77,108])


def independent():
    # Use the first month in two other years, without using the Zeng family.
    diffs = {5:(923,1057), 6:(1057,1150), 18:(-995,-750), 20:(-1165,-1081)}
    dates = []
    for y, known, i, sun in ((987,"甲子",3,(404,475)),(991,"壬申",2,(303,404))):
        v = (30543977+y-981)*214764
        w = v-v%17364
        mn = w%105840*5+2*M
        eq(mn%D, 2040)
        eq((mn-v%70560*5) % (60*D) // STEP,i)
        line = []
        for mod, step in ((162001204,None),(162001204,68093980),(162021204,None)):
            md = 5*mod
            advance = step if step is not None else M*10000-md
            a = (w*10000%mod*5+2*advance) % md // (D*10000)+1
            lo,hi = (mn+u+f for u,f in zip(sun,diffs[a]))
            eq(lo//D,hi//D)
            line.append((a,CYCLE[int(lo//D)%60],lo%D,hi%D))
        eq(line[-1][1], known)
        eq([r[1] == known for r in line],[False,False,True])
        dates.append(line)
    eq([[a for a,b,l,h in row] for row in dates], [[5,6,18],[20,20,5]])
    eq([r[0][1] for r in dates],["乙丑","辛未"])
    print("987 and 991 before any late-day rule", dates)
    nxt = V+214764
    next_epoch = nxt-nxt%17364
    eq(next_epoch-LAST,13*17364)
    mod = 162021204
    f = lambda z: z*10000%mod*5
    eq(f(next_epoch),28144140)
    eq((f(LAST)+13*58093980)%(5*mod), f(next_epoch))
    eq(((f(LAST)+13*68093980)-f(next_epoch))%(5*mod),13000*10000)


def modern():
    # Published new moon, Feb 18 22:38 UT. Express minutes after the next local midnight.
    t = 22*60+38-24*60
    eq([t+4*lon for lon in (105,120,129)], [338,398,434])
    eq(t+4*105-60 > 4*60,True)


def verify(table=None, folder=None):
    p = Path(__file__).with_name(Path(__file__).stem+"-evidence.json")
    manifest = json.loads(p.read_text(encoding="utf-8"))
    if table:
        data = Path(table).read_bytes()
        eq(sha256(data).hexdigest(), manifest["table"]["sha256"])
        s = data.decode()
        def rows(k):
            return json.JSONDecoder().raw_decode(s[s.index("[",s.index("function "+k+"()")):])[0]
        l,q = rows("ChineseToGregorian"), rows("calendricalSolarTerms")
        for y,row in ROWS.items():
            m,b = l[y+105],q[y+105]
            eq(m[0],y)
            terms = list(accumulate([b[0]]+[i+14 for i in b[1:]]))
            eq(tuple(m[1:4]+terms[2:5:2]), row)
        eq(l[999+105][13:15],[109,3])
        for y, span in ((987, (338,368,32)), (991, (324,354,19)), (999, (326,356,20))):
            eq(tuple(l[y-1+105][11:13]+l[y+105][1:2]),span)
            eq(l[y-1+105][13],0)
    if folder:
        for key,f in zip(("N3","Q2","ZU1","ZU2","ZU3","ZU4","ZU5","ZU6","CNK3","K3"), manifest["files"], strict=True):
            data = (Path(folder)/(key+".pdf")).read_bytes()
            eq(len(data),f["bytes"])
            eq(sha256(data).hexdigest(),f["sha256"])


if __name__ == "__main__":
    birthday()
    for use in (False,True):
        corrected(mean(), use)
    sensitivities()
    month_order()
    independent()
    modern()
    verify(*sys.argv[1:])
