"""Birthdays, two month boundaries and a twelve-position test. No product imports.
python3 FILE [calendarData.js [PDF directory]]
"""
from hashlib import sha256
from itertools import accumulate
import json
from pathlib import Path
import sys

G = "甲乙丙丁戊己庚辛壬癸"
B = "子丑寅卯辰巳午未申酉戌亥"
CYCLE = [G[i % 10]+B[i % 12] for i in range(60)]
ROWS = {1012:(26,56,85,31,62,92), 924:(39,68,98,32,62,93)}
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


# Sets read from Sanche 61-64. Keep written order separate from generated order.
READ = ["丙寅 丙子", "丁亥", "戊戌", "己酉", "庚申", "辛未", "壬午", "癸巳", "甲辰", "乙丑 乙卯"]
CAI = ["壬子", "癸卯", "庚戌", "庚辰"]
LIU = ["甲申", "丙寅", "己卯", "丙寅"]


def sets(start):
    out = []
    for i in range(10):
        sequence = [CYCLE[(12*(i % 5)+j) % 60] for j in range(start, start+12)]
        out.append({p for p in sequence if p[0] == G[(i+2) % 10]})
    return out


def check():
    eq(1066-55+1, 1012)
    eq(1067-56+1, 1012)
    eq(CYCLE[(1066-4) % 60], "丙午")
    eq(CYCLE[(1012-4) % 60], "壬子")
    # The 30-day candidate would use the last attested first-month date.
    eq([add("戊辰", -j) for j in (30,29)], ["戊戌","己亥"])
    eq(add("己亥", 11), "庚戌")
    eq([day(1012,n) for n in (55,56,57,67,85)], ["戊戌","己亥","庚子","庚戌","戊辰"])
    eq([n for n in range(56,85) if day(1012,n) == "庚戌"], [67])
    eq(31+29+7, 67)
    eq(62 < 67 < 92, True)
    eq([hour(CAI[2],b) for b in B].count("庚辰"), 1)
    eq(hour(CAI[2],"辰"), CAI[3])
    eq(CYCLE[12*(G.index(CAI[0][0]) % 5)+3], CAI[1])
    eq("甲辰" in CAI, False)
    eq("甲" in "".join(CAI), False)
    eq([p for p in CAI if p[-1]=="辰"], ["庚辰"])
    eq([p for p in CAI if p[-1] in "卯巳"], ["癸卯"])
    eq((B.index("卯")+1, B.index("巳")-1), (B.index("辰"),)*2)
    # Do not use the date of the poem as the year of birth.
    print("Cai", CAI[:3], "hour conditional", CAI[3], "seasonal and civil agree")

    targets = [set(row.split()) for row in READ]
    fits = [k for k in range(60) if sets(k) == targets]
    print("starts 0..59", fits)
    eq(fits, [2])
    eq([G[i] for i in range(10) if sets(0)[i] != targets[i]], ["甲","乙","丙","癸"])
    eq(sets(0)[1], {"丁丑","丁亥"})
    eq(sets(2)[1], {"丁亥"})
    eq(sets(0)[9], {"乙卯"})
    for g, row in zip(G, READ):
        print(g, row, "from 子", sorted(sets(0)[G.index(g)]))
    # A literal ten-day block cannot have two occurrences of the same stem.
    for j in range(0,60,10):
        eq(len({v[0] for v in CYCLE[j:j+10]}), 10)
    eq(sum(p in targets[0] for p in LIU[1:]), 2)
    eq(sum(p in targets[G.index("己")] for p in LIU[1:]), 0)
    eq(hour("己卯","寅"), "丙寅")
    eq(CYCLE[(CYCLE.index("甲申")+2) % 60], "丙戌")
    eq(CYCLE.index("甲申")//10 == CYCLE.index("丙寅")//10, False)
    # Explicit age window avoids treating a sexagenary label as a unique year.
    eq([y for y in range(965-99,966) if CYCLE[(y-4) % 60]=="甲申"], [924])
    eq(day(924,39), "庚子")
    eq(day(924,68), "己巳")
    eq((CYCLE.index("己卯")-CYCLE.index("庚子")) % 60, 39)
    eq([n for n in range(1,99) if day(924,n) == "己卯"], [18,78])
    for a, b, others in ((39,68,["己酉","己未"]), (32,62,["己亥","己酉","己未"])):
        days = [day(924,n) for n in range(a,b)]
        eq("己卯" in days, False)
        eq([v for v in days if v[0] == "己"], others)
        print("Liu", a, b, others)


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
            eq(tuple(lunar[1:4]+terms[2:7:2]),info)
        print("table verified")
    if len(sys.argv) > 2:
        for item in m["files"]:
            eq(sha256((Path(sys.argv[2])/item["cache"]).read_bytes()).hexdigest(),item["sha256"])
        print("PDFs verified",len(m["files"]))


if __name__ == "__main__":
    check()
    verify()
    print("PASS")
