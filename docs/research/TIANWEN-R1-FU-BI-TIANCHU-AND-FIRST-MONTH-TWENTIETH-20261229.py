"""Fu Bi and Shi Miyuan: day windows and independent text controls.
Usage: python3 FILE [calendarData.js [PDF directory]]. Offline; no product imports.
"""
from hashlib import sha256
from itertools import accumulate
import json
from pathlib import Path
import sys

G = "甲乙丙丁戊己庚辛壬癸"
B = "子丑寅卯辰巳午未申酉戌亥"
CYCLE = [G[i % 10]+B[i % 12] for i in range(60)]
ROWS = {1004:(25,54,31,62), 1064:(21,51,31,62), 1124:(19,48,30,61),
        1184:(45,74,30,60), 1244:(41,71,29,60), 1164:(26,55,30,60)}
WITNESSES = ("甲辰丙寅乙巳辛巳", "甲辰丙寅辛巳癸巳", "甲申丙寅乙卯辛巳")


def eq(x, y):
    if x != y:
        raise ValueError((x, y))
    return x


def day(y,n):
    return CYCLE[(1721423+365*(y-1)+(y-1)//4+n+49) % 60]


def add(d, offset):
    return CYCLE[(CYCLE.index(d)+offset) % 60]


def hour(d, b):
    return CYCLE[(12*(G.index(d[0]) % 5)+B.index(b)) % 60]


def check():
    eq(1083-80+1, 1004)
    eq(add("丙戌", 19), "乙巳")
    eq([day(1004,n) for n in (20,25,31,44,54,62,80)],
       "辛巳 丙戌 壬辰 乙巳 乙卯 癸亥 辛巳".split())
    eq(44,31+13)
    eq(80,31+29+20)
    eq(hour("乙巳","巳"), "辛巳")
    eq(hour("辛巳","巳"), "癸巳")
    # A repeated last pillar would fail if one just shifted left.
    eq(hour("辛巳","巳") == "辛巳", False)
    eq([day(1083,n) for n in (199,220,258,280)], ["乙亥","丙申","甲戌","丙申"])
    eq([220-199+1,280-258+1], [22,23])
    eq((1194-89+1, [y for y in range(1106,1180) if CYCLE[(y-4)%60]=="甲申"]),
       (1106,[1164]))
    eq([day(1164,n) for n in (26,53,54,55)], ["丁亥","甲寅","乙卯","丙辰"])
    eq(hour("乙卯","巳"),"辛巳")
    eq(54-26+1,29)
    eq(54,31+23)
    print("Fu Bi month day 20 = 1004-02-13 (Julian); Shi candidate = 1164-02-23")
    eq([y for y in range(960,1280) if CYCLE[(y-4)%60]=="甲辰"], sorted(set(ROWS)-{1164}))
    for code,tests in [("乙巳",([1004,1064,1184,1244],[1004,1184,1244])),
                       ("辛巳",([],[1124,1184]))]:
        hits = ([],[])
        for y,(a,b,j,k) in ROWS.items():
            if y == 1164:
                continue
            results = []
            for i,(start,stop) in enumerate([(a,b),(j,k)]):
                days = [d for d in range(start,stop) if day(y,d)==code]
                if days:
                    hits[i].append(y)
                results.append(days)
            print(code, y, "lunar and seasonal", *results)
        eq(hits,tests)
    # Day certainty under a one-day shift of either boundary only.
    for f in (-1,0,1):
        for g in (-1,0,1):
            for a,b in [(25,54),(31,62)]:
                eq([d for d in range(a+f,b+g) if day(1004,d) in ("乙巳","辛巳")],[44])
    # The next new month moving one day earlier gives a 28-day month if its start is frozen.
    eq(54-26,28)
    eq([(a,b) for a in (25,26,27) for b in (54,55,56) if b-a in (29,30) and b<=54],[(25,54)])
    for w in WITNESSES:
        eq([p in CYCLE for p in (w[0:2],w[2:4],w[4:6],w[6:8])],[True]*4)
        eq(w[2:4], CYCLE[12*(G.index(w[0])%5)+2])
        eq(w[6:8], hour(w[4:6], w[-1]))
        def pair(pos):
            food = (G.index(w[pos])+2) % 10
            return G[food]+"寅卯巳午巳午申酉亥子"[food]
        def seen(p):
            return [p[0] in w[::2], p[1] in w[1::2]]
        eq((pair(0),seen(pair(0))), ("丙巳",[True,True]))
        eq((pair(4),seen(pair(4))), ("癸子",[True,False]) if w[4]=="辛" else ("丁午",[False,False]))
        eq(("辛" in w[::2], "癸" in w[::2]), (True, w[4]=="辛"))
        print(w, "annual",pair(0),"daily",pair(4),"explicit 辛癸", "癸" in w[::2])


def verify():
    m = json.loads(Path(__file__).with_name(Path(__file__).stem+"-evidence.json").read_text(encoding="utf-8"))
    if len(sys.argv) > 1:
        data = Path(sys.argv[1]).read_bytes()
        eq(sha256(data).hexdigest(),m["table"]["sha256"])
        s = data.decode()
        def table(name):
            return json.JSONDecoder().raw_decode(s[s.index("[",s.index("function "+name+"()")):])[0]
        l,q = table("ChineseToGregorian"), table("calendricalSolarTerms")
        for y,info in ROWS.items():
            lunar,raw = l[y+105],q[y+105]
            eq(lunar[0],y)
            terms = list(accumulate([raw[0]]+[d+14 for d in raw[1:]]))
            eq(tuple(lunar[1:3]+terms[2:5:2]),info)
        mth = l[1083+105]
        eq(mth[13:15]+mth[7:10],[199,6,228,258,287])
        print("table verified")
    if len(sys.argv) > 2:
        for item in m["files"]:
            eq(sha256((Path(sys.argv[2])/item["cache"]).read_bytes()).hexdigest(),item["sha256"])
        print("PDFs verified",len(m["files"]))


if __name__ == "__main__":
    check()
    verify()
    print("PASS")
