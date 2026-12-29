"""Literal-character tests, not a reconstruction of an astrological judgment.
Usage: python3 FILE [calendarData.js [local-pdf-directory]]
"""
import hashlib
from itertools import accumulate, product
import json
from pathlib import Path
import sys

GAN = "甲乙丙丁戊己庚辛壬癸"
ZHI = "子丑寅卯辰巳午未申酉戌亥"
CYCLE = [GAN[n % 10] + ZHI[n % 12] for n in range(60)]
S = set("丙丁酉亥")


def eq(a, b):
    if a != b:
        raise ValueError((a, b))


def date(n):
    return CYCLE[(1721423 + 365*998 + 998//4 + n + 49) % 60]


def pillars(month, day, hour):
    m = CYCLE[month+1]  # only for Jia or Ji year
    h = CYCLE[(12 * (CYCLE.index(day) % 5) + ZHI.index(hour)) % 60]
    return ("己亥", m, day, h)


def fetus(m):
    return GAN[(GAN.index(m[0])+1) % 10] + ZHI[(ZHI.index(m[1])+3) % 12]


def letters(p):
    return "".join(c for c in "".join(p) if c in S)


def scores(p):
    present = S <= set(letters(p))
    layouts = ["".join(row) for row in product(*p) if set(row) == S]
    alternating = [row for row in layouts if row[0] in ZHI and row[2] in ZHI]
    return [present, bool(layouts), bool(alternating), set(letters(p+(fetus(p[1]),))) >= S]


def check():
    original = pillars(1, "乙酉", "丑")
    change_h = pillars(1, "乙酉", "酉")
    change_m = pillars(8, "乙酉", "丑")
    eq([letters(p) for p in (original, change_h, change_m)], ["亥丙酉丁", "亥丙酉酉", "亥酉酉丁"])
    eq([scores(p) for p in (original, change_h, change_m)],
       [[1,1,1,1], [0,0,0,1], [0,0,0,0]])
    eq([fetus(m) for m in ["丙寅", "癸酉", "丙午"]], ["丁巳","甲子","丁酉"])
    eq("丙酉" in CYCLE, False)
    eq("丁酉" in CYCLE, True)
    for p in (original, change_h, change_m):
        print(" ".join(p), letters(p), fetus(p[1]), scores(p))
        eq([len(letters([x])) for x in p], [1,1,1,1])
    # Test the hour reading with day free. Month reading keeps original hour branch.
    # Last two blocks also free the hour branch in You month.
    for m, h in [(1, "酉"), (8, "丑"), (8, "酉"), (8, ZHI)]:
        cases = [pillars(m, d, z) for d in CYCLE for z in h]
        counts = list(map(sum, zip(*(scores(p) for p in cases))))
        eq(counts, {(1, "酉"): [18,7,1,60], (8, "丑"): [0,0,0,0],
                    (8, "酉"): [6,6,0,6], (8, ZHI): [12,12,0,12]}[(m, h)])
        print("formal",m,h,len(cases),counts)
        if m == 8:
            eq(counts[2], 0)
            eq({(p[2][0],p[3]) for p in cases if scores(p)[0]},
               ({("丙","丁酉"),("丁","丙午")} if h == ZHI else
                {("丙","丁酉")} if h == "酉" else set()))
        else:
            eq([p[2] for p in cases if scores(p)[2]], ["辛酉"])
            eq(letters(pillars(m, "辛酉", "酉")), "亥丙酉丁酉")
    eq([date(n) for n in [26,50,230,256,261,266,271,285,290]],
       "辛酉 乙酉 乙酉 辛亥 丙辰 辛酉 丙寅 庚辰 乙酉".split())
    windows = {1: [(20,50),(31,62)], 8: [(256,285),(244,275)]}
    for m, cases in windows.items():
        for start,end in cases:
            opts = ["酉"] if m == 1 else ["丑","酉",ZHI]
            for hours in opts:
                rows = [(n, z, scores(pillars(m, date(n), z)))
                        for n in range(start,end) for z in hours]
                matches = [[(n,z) for n,z,test in rows if test[i]] for i in range(4)]
                print(m, start, end, hours, [len(a) for a in matches], matches[:3])
                if m == 8:
                    dates = {256:[261,262,271,272,281,282],244:[251,252,261,262,271,272]}[start]
                    eq([n for n,z in matches[0]], [] if hours=="丑" else
                       dates[::2] if hours=="酉" else dates)
                    eq([date(n) for n in range(start,end) if date(n) == "乙酉"], [])
                    eq(matches[2], [])
                    eq(matches[0], [] if hours == "丑" else
                       [(n, "酉") for n in range(start,end) if date(n)[0] == "丙"]
                       if hours == "酉" else
                       [(n, "酉" if date(n)[0]=="丙" else "午")
                        for n in range(start,end) if date(n)[0] in "丙丁"])
                else:
                    eq(matches[2], [(26, "酉")] if start == 20 else [])
    eq([(date(n),n) for n in range(200,310) if date(n)=="乙酉"],
       [("乙酉",230), ("乙酉",290)])


def verify():
    manifest = json.loads(Path(__file__).with_name(Path(__file__).stem+"-evidence.json").read_text(encoding="utf-8"))
    if len(sys.argv) >= 2:
        buf = Path(sys.argv[1]).read_bytes()
        eq(hashlib.sha256(buf).hexdigest(), manifest["table"]["sha256"])
        text = buf.decode()
        def row(key):
            idx = text.index("[", text.index("function "+key+"()"))
            return json.JSONDecoder().raw_decode(text[idx:])[0][999+105]
        m, s = row("ChineseToGregorian"), row("calendricalSolarTerms")
        terms = list(accumulate([s[0]]+[i+14 for i in s[1:]]))
        eq(m[:3] + m[8:10] + m[13:15], [999,20,50,256,285,109,3])
        eq(terms[2:5:2]+terms[16:19:2], [31,62,244,275])
        print("table verified")
    if len(sys.argv) >= 3:
        for record in manifest["files"]:
            buf = (Path(sys.argv[2]) / record["cache"]).read_bytes()
            eq(hashlib.sha256(buf).hexdigest(), record["sha256"])
        print("PDFs verified", len(manifest["files"]))


if __name__ == "__main__":
    check()
    verify()
    print("PASS")
