"""Diagnostic only. Fractional day -> branch, half-branch, ke. Run alongside LIRUI and TERM-AND-DAILY."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

k = run_path(str(Path(__file__).with_name("TIANWEN-R1-HUITIAN-1256-LIRUI-PENTAD-RECONSTRUCTION-20270101.py")))
names = k["h"]["NAMES"]
stamps = [24*(d%1) for d in k["reconstruct"]()[::3]]
branches = "子丑寅卯辰巳午未申酉戌亥"
# 0 = 初刻; 其夜 preserved separately. Missing times and partial fields are not filled in.
I = """申正0 亥初1 丑正2 辰初3 未初0 酉正1 子初2 寅正3 巳正0 寅正1 戌正2 午初3
辰初0 午正2 酉初2 亥正3 寅初4 巳初0 未正1 戌初2 子正4 卯正0 午初1 申正2""".split()
H = """申正0 亥初1 丑正2 辰初3 未初0 酉正1 子初2 寅正3 巳正0 --- --- -初3
辰初0 午正1 酉初2 亥正3 寅初4 巳初0 未正1 戌初2 子正4 卯正0 午初1 申正2""".split()
W = """申正0 亥初1 丑正2 辰初3 未初0 酉正1 子初2 寅正3 巳正0 --- --- -初3
辰初0 午正1 酉初2 亥正3 寅初4 巳初0 未正1 戌初2 子正4 卯正0 午初1 申正2""".split()


def encode(t, scale):
    j = int(t%24)
    return branches[((j+1)//2)%12] + "正初"[j%2] + str(int((t%1)*scale/24))


def window(code, scale):
    # Hours from 子正; short final segment in each half-branch.
    j = (2*branches.index(code[0]) - (code[1]=="初"))%24
    width = F(24,scale)
    unit = int(code[2])
    return j+unit*width, j+min(F(1), (unit+1)*width)


def best(rows, scale):
    # Adjust all instants equally, retaining each date. Count full codes only.
    intervals = []
    for t,code in zip(stamps,rows,strict=True):
        if "-" in code:
            continue
        a,b = window(code,scale)
        if a < b:
            intervals.append((a-t,b-t))
    edges = sorted({e for ab in intervals for e in ab})
    return max((sum(lo<=a<hi for lo,hi in intervals),a,b) for a,b in zip(edges,edges[1:]))


def main():
    assert H == W and len(I) == len(H) == len(stamps) == 24
    for label, rows in [("I",I),("H",H),("W",W)]:
        for scale in (100,96):
            out = [encode(x,scale) for x in stamps]
            score = [sum(a[j]==b[j] for a,b in zip(rows,out)) for j in range(3)]
            complete = [i for i,r in enumerate(rows) if "-" not in r]
            missed = [names[i] for i in complete if rows[i] != out[i]]
            n,a,b = best(rows, scale)
            print(label, scale, score, len(complete)-len(missed), missed, "best", n,
                  "one maximizing interval in seconds",float(a*3600),float(b*3600))
            if scale == 100:
                assert missed == (["夏至","大暑","处暑"] if label == "I" else [])
                assert n == 21 and a<=0<b
            else:
                assert len(complete)-len(missed)==18 and n==19
    # Free scale with fixed phase. The last ke in a half-branch can be short.
    bounds = [(int(code[2])*24/(t%1), (int(code[2])+1)*24/(t%1))
              for code,t in zip(H,stamps,strict=True) if "-" not in code]
    lo, hi = max(x for x,_ in bounds), min(y for _,y in bounds)
    assert lo==F(155840,1561) and hi==F(17532,175) and 99<lo<=100<hi<101
    print("fixed phase",float(lo),float(hi))
    fitted = [scale for scale in range(90,122) if best(H,scale)[0]==21]
    assert fitted==[99,100,101,102]
    print("free phase, search 90..121",fitted)
    for i,t in enumerate(stamps):
        print(f"|{names[i]}|{I[i]}|{H[i]}|{W[i]}|{float(t%1*100/24):.4f}|{encode(t,100)}|{encode(t,96)}|")
    assert window("子初2",100)==(F("23.48"),F("23.72"))
    assert window("子正4",100)==(F(".96"),1)
    assert encode(stamps[6],100)=="子初2" and encode(stamps[20],100)=="子正4"


if __name__ == "__main__":
    main()
