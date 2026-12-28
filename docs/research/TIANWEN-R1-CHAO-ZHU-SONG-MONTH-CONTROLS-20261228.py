"""Recheck the scoped Song examples. Python 3, standard library, offline.
The two annual steps are competing readings. No production calendars imported.
"""
import hashlib
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

E = json.loads(Path(__file__).with_name(Path(__file__).stem + "-evidence.json").read_text(encoding="utf-8"))
G = "甲乙丙丁戊己庚辛壬癸"
B = "子丑寅卯辰巳午未申酉戌亥"
C = tuple(G[i % 10] + B[i % 12] for i in range(60))


def check(test, label):
    if not test:
        raise ValueError(label)


def idx(pair):
    return C.index(pair)


def advance(pair, n):
    return C[(idx(pair) + n) % 60]


def pillar(reference, number, hour=False):
    # Independent rows in the received month/hour table, zero-based 子 for hours.
    check(0 <= number <= 11 if hour else 1 <= number <= 12, "outside comparison table")
    start = ("甲丙戊庚壬" if hour else "丙戊庚壬甲")[G.index(reference[0]) % 5]
    return advance(start + ("子" if hour else "寅"), number if hour else number - 1)


def cycle_cases():
    first, leap = E["chao"]["new_moons"]
    found = []
    for m1, m2 in product((29, 30), repeat=2):
        if advance(first, m1+m2) != leap:
            continue
        for n in range(m1+m2):
            if advance(first, n) == E["chao"]["chart"][2]:
                found.append([m1, m2, advance(first, m1), n, 1 if n < m1 else 2,
                              1 + (n if n < m1 else n-m1)])
    check(found == [[30, 30, "丙辰", 34, 2, 5]], "pair of lunations")
    check(not any(advance(first, i) == "庚申" for i in range(30)), "first month")
    for n in range(60):
        check(pillar(C[n], 2) + pillar(C[n], 3) == E["spring"][n % 5], "branch shift")
    check(difference("甲子", "甲子", 58, 60) == 60, "full cycle is not zero")
    return found[0]


def difference(a, b, lower, upper):
    hits = [n for n in range(lower, upper+1) if advance(a, n) == b]
    check(len(hits) == 1, (a, b, hits))
    return hits[0]


def guantian():
    a = E["guantian"]
    U, Y, N, base, epoch, sec = (a[k] for k in ("unit", "year", "lunation", "count", "epoch", "seconds"))
    check((U, Y, N, base, epoch, sec) == (12030, 4393880, 355253, 5944808, 1092, 36), "source constants")
    check(U*60 == 721800 and base % 60 == idx("壬申"), "epoch")
    q = F(Y, 24)
    printed = lambda x: 15*U + 2628 + F(x, sec)
    check(q == printed(12) and Y - 24*printed(11) == F(2, 3), "seconds variant")
    winter_rows = []
    for winter, observed in a["controls"]:
        steps = winter + 1 - epoch
        row = []
        for rate in (1, 2):
            # The backward instruction is -1 for both variants.
            years = base + (steps if steps < 0 else rate * steps)
            day, small = divmod(years*Y % (60*U), U)
            row.append([years, C[day], small])
        check(row[0][1] == observed, "winter " + str(winter))
        check((row[1][1] == observed) == (steps < 0), "annual step control")
        winter_rows.append([winter, *row])
    check([row[0] for row in winter_rows] == [1090,1092,1098,1101], "winter witnesses")
    check(advance("乙巳",19) == "甲子" and advance("乙巳",30) == "乙亥", "1098 month")
    check(difference("乙巳", "辛丑", 0, 59) >= 30, "double step outside month")
    result = {}
    for rate in (1,2):
        years = base + (1097-epoch)*rate
        t = years * Y
        z = t % (60*U)
        rows = []
        for i in (0,3,4,5):
            d, r = divmod(z+i*q, U)
            lo = int(r)
            rows.append([C[int(d)%60], lo, int((r-lo)*sec)])
        result[rate] = [C[years%60], rows]
        if rate == 1:
            offset = difference(rows[0][0], "丙戌", 1, 90)
            check(offset == 32, "winter to first month")
            for reading in (11,12):
                days = [F(z%U + k*printed(reading), U)-offset for k in (3,4,5)]
                check([int(x) for x in days] == [14,29,44], "spring offsets")
                check(days[0] < 34 and 35 < days[2], "entire day within term month")
            # At k=3 after the mean eleventh moon. No equating mean and fixed new moon.
            day, rem = divmod((t-t%N+3*N)%(60*U), U)
            check((C[day], rem) == ("乙卯",9835), "mean moon")
    check(result == {1:["丁丑",[["甲寅",4940,0],["庚子",795,0],["乙卯",3423,12],["庚午",6051,24]]],
                     2:["壬午",[["庚辰",7560,0],["丙寅",3415,0],["辛巳",6043,12],["丙申",8671,24]]]},
          "two readings of the elapsed years")
    return winter_rows, result


def roles():
    y, m, d, h = chart = E["chao"]["chart"]
    check(chart == ["丁丑", "壬寅", "庚申", "甲申"], "diplomatic order")
    check(C[(1097-4)%60] == y and C[(1090-4)%60] == "庚午", "birth alternatives")
    check([pillar(y,i) for i in (1,2)] == [m,"癸卯"] and pillar(d,8,True) == h, "month/hour")
    refs = {b:r for g,r in E["wangshen"].items() for b in g}
    check(set(refs) == set(B), "reference groups")
    branches = [refs[p[1]] for p in chart]
    check(branches == ["申","巳","亥","亥"], "year vs day branch")
    counts = [sum(target[1] == loc for target in (d,h)) for loc in branches]
    check(counts == [2,0,0,0] and refs["卯"] == "寅", "two hits")
    check([G[i] for i in range(10) if pillar(G[i], 8, True) == h] == ["乙","庚"], "hour ambiguity")
    check([p for p in C if p[1] == "申" and pillar(p, 8, True) == h] == ["庚申"], "branch recovery")
    # A rival label would point at the same cells. Never infer the label from position alone.
    check("寅卯巳午巳午申酉亥子"[G.index(d[0])] == branches[0], "lu coincidence")
    return branches, counts


def compare():
    out = {}
    for name, civil in E["controls"].items():
        y, mo, start, birth, ht, ws, allowed, k = civil
        year = C[(y-4)%60]
        day = advance(start, birth-1)
        hour = pillar(day, B.index(ht), True)
        if mo == 7:
            starts = E["autumn_start"][str(y)]
            check(starts[0] == start and len(starts) == 5, "July to November")
            lengths = [difference(u,v,29,30) for u,v in zip(starts,starts[1:])]
            check(allowed == [4*29-birth+1, 4*30-birth+1+29], "no leap bounds")
        else:
            check(allowed == ([5,34] if mo == 10 else [0,28]), "near winter")
        gap = difference(day, ws, *allowed)
        if mo == 7:
            check(sum(lengths) - (birth-1) + difference(starts[-1],ws,0,29) == gap,
                  "cross-month distance")
        measures = [F(14244500, 39000*24), F(4393880, 12030*24)]
        intervals = [(gap-i*max(measures), gap+1-i*min(measures)) for i in (k+2,k)]
        check(intervals[0][1] < 0 and intervals[1][0] > 1, "boundary crossing " + name)
        # Gap cases k=1 (亥), -1 (子), 7 (申). Starting with 子 for k=-1.
        branch_month = 11-(k+1)//2
        out[name] = [year, pillar(year,mo), pillar(year,branch_month), day, hour, gap]
    check(advance("己丑", 30) == "己未" and advance("己未", 5) == "甲子", "1075")
    check(advance("丙戌",18) == "甲辰" and advance("丙戌",29) == "乙卯", "1081")
    check(advance("丁酉",29) == "丙寅" and 1127 - 47 + 1 == 1081, "1141 / age")
    check(out == {"朱勔":["乙卯","丁亥","戊子","甲寅","壬申",10],
                  "王黼":["己未","丙子","乙亥","丙寅","辛卯",19],
                  "张邦昌":["辛酉","丙申","丙申","辛丑","己亥",114],
                  "异年对照":["辛酉","丙申","丙申","辛丑","己亥",129]}, "cross-cases")
    return out


def main():
    check(E["authority"] == "SCOPED_READING_ONLY", "scope")
    check(sorted(f["key"] for f in E["facsimiles"]) ==
          sorted("k89 k90 p28 p29 p70 p71 Q26 Q27 N48 N49 JC027 J76 J77 J78".split()),
          "facsimile index")
    q = E["dedup"]
    check(q["status"] == "PASS" and not q["truncated"] and
          (q["files"], q["records"], len(q["hits"])) == (409, 2040, 5), "bounded receipt")
    for f in E["facsimiles"]:
        check(f["bytes"] > 0 and len(bytes.fromhex(f["sha256"])) == 32, "descriptor")
        if f["key"] in ("k89","k90"):
            p = Path(__file__).parent / f["file"]
            data = p.read_bytes()
            check(len(data) == f["bytes"] and hashlib.sha256(data).hexdigest() == f["sha256"], f["key"])
    print("lunations", cycle_cases())
    print("winter, +1 and +2", *guantian())
    print("positions", roles())
    print("year / civil month / term model / day / hour / winter gap", compare())
    print("PASS: readings and conditional calculations only")


if __name__ == "__main__":
    main()
