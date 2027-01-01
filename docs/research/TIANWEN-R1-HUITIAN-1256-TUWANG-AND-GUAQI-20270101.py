"""1256: four 土王 dates and the five-rank cycle. Exact arithmetic, same directory as H and K."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

k = run_path(str(Path(__file__).with_name("TIANWEN-R1-HUITIAN-1256-LIRUI-PENTAD-RECONSTRUCTION-20270101.py")))
Y, rel = k["Y"], k["relative"]
names, cycle = k["h"]["NAMES"], k["h"]["CYCLE"]
starts = [t-89 for t in k["reconstruct"]()[::3]]
earth = ["3/15", "6/19", "9/22", "12/23"]
# I pp.7-30: dates only, no emendations of abbreviated hexagram names.
# Read from the first 大夫 through the last 公. Final two slots are outside the year.
dates = """1/4 1/10 1/16 1/22 1/29
2/5 2/11 2/17 2/23 2/29
3/6 3/12 3/18 3/24 3/30
4/7 4/13 4/19 4/25 5/2
5/8 5/14 5/20 5/26 6/3
6/9 6/15 6/22 6/28 7/4
7/10 7/16 7/22 7/28 8/5
8/11 8/17 8/23 9/1 9/7
9/13 9/19 9/25 10/1 10/7
10/13 10/19 10/25 11/1 11/7
11/14 11/20 11/26 12/2 12/8
12/14 12/20 12/26""".split()


def main():
    assert F(2662626,60)==6*7290+637+F(6,60)
    assert F(2662626,120)==3*7290+318+F(33,60)
    quarter_days = []
    for i, date in zip((5,11,17,23),earth,strict=True):
        q = starts[i]
        predicted, whole = q-Y/120, q+Y/24-18
        assert int(predicted) == int(whole) == int(q)-3 == rel(date)
        assert whole-predicted == Y/20-18
        quarter_days.append(int(predicted))
        print(names[i],date,cycle[(29+rel(date))%60],float(predicted),float(whole))
    print("separation in hours",float((Y/20-18)*24))
    assert quarter_days == [73,165,256,347]
    for delta in (-1,1):
        for i in (5,11,17,23):
            q = starts[i]+89+delta*Y
            a,b = int(q-Y/120),int(q+Y/24-18)
            if a != b:
                print("model only",1256+delta,names[i],cycle[a%60],cycle[b%60])
    actual = list(map(rel, dates))
    targets = [q+r*Y/60 for q in starts[1::2] for r in (-2,-1,0,1,2)]
    assert targets == [targets[0]+i*Y/60 for i in range(60)]
    assert targets[-3] < 354 <= targets[-2] and len(actual)==58
    assert list(map(int,targets[:58])) == actual
    gaps = [b-a for a,b in zip(actual,actual[1:])]
    assert (gaps.count(6),gaps.count(7))==(52,5)
    print("gaps", gaps.count(6),gaps.count(7))
    print("long gaps",[(dates[i],dates[i+1]) for i,g in enumerate(gaps) if g==7])
    wrong = []
    for i, q in enumerate(starts[1::2]):
        block = dates[5*i:5*i+5]
        for j,date in enumerate(block):
            if int(q)+6*(j-2)!=rel(date):
                wrong.append((names[2*i+1],["大夫","卿","公","辟","侯内"][j],date))
        print("|"+ "|".join([names[2*i+1],f"{7+i*2}–{8+i*2+int(7<=i<=10)}",*block,*(["—"]*(5-len(block)))])+"|")
    print("six-day errors",wrong)
    assert [t[2] for t in wrong] == ["1/29","6/9","6/15","9/1","9/7"]
    diff = [d for i,d in enumerate(dates[4::5]) if rel(d)!=int(starts[2*i+2])-3]
    assert diff == ["11/7"]
    assert all(targets[5*i+4] == starts[2*i+2]-Y/120 for i in range(11))
    print("inner vs fixed -3",diff)


if __name__ == "__main__":
    main()
