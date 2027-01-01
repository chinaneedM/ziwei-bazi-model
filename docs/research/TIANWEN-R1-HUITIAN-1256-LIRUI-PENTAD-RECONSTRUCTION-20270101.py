"""1256 Huitian reconstruction. Exact rational arithmetic. Python 3.10+, adjacent term data."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

h = run_path(str(Path(__file__).with_name("TIANWEN-R1-HUITIAN-1256-TERM-AND-DAILY-COLUMNS-20270101.py")))
Y, N = F(3557466, 9740), 11356157 - (1281 - 1256)
# I 7-29: second and third pentad date labels, in order. Last two out of volume.
observed = """1/6 1/11 1/21 1/27 2/7 2/12 2/22 2/27 3/8 3/13 3/23 3/28
4/9 4/14 4/24 4/29 5/10 5/15 5/25 6/1 6/11 6/17 6/27 7/2
7/12 7/17 7/27 8/3 8/13 8/18 8/29 9/5 9/15 9/20 9/30 10/5
10/15 10/20 10/30 11/5 11/16 11/21 12/1 12/6 12/16 12/21""".split()


def relative(row):
    m, d = map(int, row.split("/"))
    assert 1 <= m <= 12 and 1 <= d <= h["MONTHS"][m-1]
    return sum(h["MONTHS"][:m-1])+d-1


def reconstruct(year=Y, count=N):
    # 甲子=0. From the previous winter solstice to 立春 = nine pentads.
    return [(count*year % 60) + (j+9)*year/72 for j in range(72)]


def main():
    f, b, n = h["check"](h["FRONT"])
    d, e, k = h["check"]([s.split(":")[1] for s in h["DAILY"]])
    assert not b and not e and n == k == 23 and len(observed) == 46
    days = list(map(relative, observed))
    x = reconstruct()
    assert int(x[0]) % 60 == h["CYCLE"].index("癸巳")
    origin = int(x[0])
    def errors(values, offsets):
        return [i for i, (v, o) in enumerate(zip(values, offsets, strict=True))
                if int(v) != origin+o]
    assert not errors(x[::3], f) and errors(x[::3], d) == [14]
    assert not errors([v for j,v in enumerate(x[:69]) if j%3], days)
    assert all(int(v) < origin+354 for v in x[:70]) and int(x[70]) >= origin+354
    assert [j for j,t in enumerate(days) if t != f[j//2]+5*(1+j%2)] == [3,12,13,21,30,31]
    for i, name in enumerate(h["NAMES"]):
        t = x[3*i]
        parts = observed[2*i:2*i+2] or ["—","—"]
        offsets = [str(relative(p)-f[i]) if p != "—" else p for p in parts]
        print(f"|{name}|{h['FRONT'][i]}|{float((t%1)*24):.3f}|{7+i if i<23 else '—'}|{'、'.join(parts)}|{'、'.join(offsets)}|")
    # Compare sexagenary labels WITHOUT aligning alternative predictions to the first day.
    scores = []
    for year, count in [(Y,N), (Y,N-1), (Y,N+1), (F("365.2429"),N), (Y,N+1000000)]:
        labels = [int(t)%60 for t in reconstruct(year, count)[::3]]
        target = [h["CYCLE"].index(s[-2:]) for s in h["FRONT"]]
        scores.append(sum(a==b for a,b in zip(labels,target,strict=True)))
        print(year, count, h["CYCLE"][labels[0]], scores[-1])
    assert scores == [24, 0, 0, 13, 0]
    # Infer each first pentad day using ONLY the 46 observed intermediate dates.
    # The phase is measured from the start of the recorded lunar year.
    low = max(F(t) - (3*(j//2)+1+j%2)*Y/72 for j,t in enumerate(days))
    high = min(F(t+1) - (3*(j//2)+1+j%2)*Y/72 for j,t in enumerate(days))
    assert low <= x[0]-origin < high
    print("phase hours",float(low*24),float(high*24))
    ambiguous = []
    for i,t in enumerate(f):
        a,b = low+i*Y/24,high+i*Y/24
        if not (t <= a and b <= t+1):
            ambiguous.append(h["NAMES"][i])
        if i in (6,14):
            print(h["NAMES"][i],float((a-t)*24),float((b-t)*24))
    assert ambiguous == ["立夏"]
    print("ambiguous",ambiguous)
    print("solstice", (N*3557466)%(60*9740), "start", origin, "closest",
          min((float(min(v%1, 1-v%1)*1440), j) for j,v in enumerate(x[:70])))


if __name__ == "__main__":
    main()
