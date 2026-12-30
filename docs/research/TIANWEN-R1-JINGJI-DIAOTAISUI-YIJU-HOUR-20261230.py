"""Sensitivity of one hypothetical pair condition. Not a reading of a birth."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import runpy

P = Path(__file__).resolve()
prior = runpy.run_path(str(P.with_name("TIANWEN-R1-LIXUZHONG-ANNOTATION-ORDER-20261227.py")))
G, B, C, month, hour, fetus, require = [
    prior[k] for k in "G B C month hour fetus require".split()]
pairs = {frozenset(p) for p in ("甲己","乙庚","丙辛","丁壬","戊癸")}
pairs |= {frozenset(p) for p in ("子丑","寅亥","卯戌","辰酉","巳申","午未")}


def relation(x, y):
    return (G.index(x[0])-G.index(y[0])) % 10 == 5 or (B.index(x[1])+B.index(y[1])) % 12 == 1


def status(a, b, y, z):
    # a: any internal link in FMD. b: H to FMD. y: Y to FMD. z: Y to H.
    return [(a, a or b), (a and not y, (a or b) and not (y or z)),
            (a and not (y or z), (a or b) and not (y or z))]


def tests():
    linked = {x: {y for y in C if relation(x, y)} for x in C}
    for x, y in product(C, repeat=2):
        require((y in linked[x]) == any(frozenset(p) in pairs for p in zip(x, y)), (x, y))
    require({m[1] for m in C if fetus(m) in linked[m]} == set("巳亥"), "fetus-month")
    counts = [Counter(), Counter(), Counter()]
    hrs = {d: [hour(d, b) for b in B] for d in C}
    for y, bm in product(C, B):
        m = month(y, bm)
        f = fetus(m)
        for d in C:
            a = m in linked[f] or d in linked[f] or d in linked[m]
            contact = f in linked[y] or m in linked[y] or d in linked[y]
            reach = linked[f] | linked[m] | linked[d]
            for h in hrs[d]:
                for counter, result in zip(counts, status(a, h in reach, contact, h in linked[y])):
                    counter[result] += 1
    table = [[row[a, b] for a, b in product((False, True), repeat=2)] for row in counts]
    require(table == [[161520,126480,0,230400], [334895,57025,21078,105402],
                      [355973,57025,0,105402]], "reference counts")
    print("FMD -> FMDH [00,01,10,11]", table)
    require(all(sum(r) == 518400 for r in table), "coverage")
    require(table[0][2] == table[2][2] == 0, "fixed exclusion")
    require(table[1][1] == table[2][1] and table[1][2] == table[2][0]-table[1][0], "moving exclusion")
    for day, bh in [(13,"丑"), (14,"卯")]:
        y, d = "甲子", C[(C.index("癸亥")+day-1) % 60]
        m, h = month(y, "寅"), hour(d, bh)
        f = fetus(m)
        edges = [i+j for (i,x),(j,z) in combinations(zip("年胎月日時",(y,f,m,d,h)),2) if relation(x,z)]
        require((d,h,edges) == {13:("乙亥","丁丑",["年時","月日"]),14:("丙子","辛卯",["月時","日時"])}[day], day)
        require((m, f) == ("丙寅","丁巳"), "anchors")
        print(day, y, f, m, d, h, edges)


def verify_sources(folder):
    doc = json.loads(P.with_name(P.stem+"-evidence.json").read_bytes())
    require(len(doc["images"]) == 5, "file count")
    for name, info in doc["images"].items():
        if folder:
            raw = (folder/name).read_bytes()
            require(len(raw) == info["bytes"] and sha256(raw).hexdigest() == info["sha256"], name)
    require([len(s["tail"]) for s in doc["readings"]] == [4,3,3,3], "tail domains")
    require(all(s["first"] == "月日時" for s in doc["readings"]), "first domain")
    y, m, d, h = doc["wang"]["example"]
    require(month(y, "亥") == m and hour(d, "申") == h, "Wang")
    require(fetus(m) == "丙寅" and relation("丙寅", m) and relation(m, h), "Wang comparison")
    require(not any(relation(y, x) for x in (fetus(m),m,d,h)), "Wang base")
    if folder:
        print("files verified", len(doc["images"]))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--dir", type=Path)
    verify_sources(parser.parse_args().dir)
    tests()
