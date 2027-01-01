"""1256. Pair transcription vs four day-level models. Run with Python 3.10+ and astronomy-engine 2.1.19."""
from bisect import bisect_right
from itertools import accumulate
from pathlib import Path
from runpy import run_path

h = run_path(str(Path(__file__).with_name("TIANWEN-R1-HUITIAN-1256-TERM-AND-DAILY-COLUMNS-20270101.py")))
names, cycle = h["NAMES"], h["CYCLE"]
seq = "建除滿平定執破危成收開閉"
# Manual transcription at the dates printed in I's front table. No previous day for 立春.
I = "- 執破 收收 閉建 滿滿 定執 危危 開閉 除除 平定 破破 收開 建建 滿平 執執 危成 閉閉 除滿 定定 破危 開開 建除 平平 執破".split()
H = "- 執破 收收 閉建 滿滿 定執 危危 開閉 除除 平定 破破 收開 建建 滿平 執執 危成 開閉 除滿 定定 破危 開開 建除 平平 執破".split()
extra = {"I": ["定執執破", "危成收開閉閉建"], "H": ["定執執破", "危危開開開閉建"]}
front, bad, count = h["check"](h["FRONT"])
assert not bad and count == 23 and len(I) == len(H) == 24
daily, bad, count = h["check"]([x.split(":")[1] for x in h["DAILY"]])
assert not bad and count == 23 and [i for i in range(24) if front[i] != daily[i]] == [14]
months = list(accumulate([0]+h["MONTHS"][:-1]))
rules = {"表": front[::2], "注": daily[::2], "朔": months, "表次日": [x+1 for x in front[::2]]}


def predict(d, bounds):
    month_branch = 1 + bisect_right(bounds, d)  # before Feb term = 丑
    return seq[(29+d-month_branch) % 12]  # day zero = 癸巳


def sample(pairs, key):
    out = {}
    for d, row in zip(front[1:], pairs[1:], strict=True):
        assert len(row) == 2
        out.update({d-1: row[0], d: row[1]})
    assert len(out) == 46
    for m, start, row in [(8,6,extra[key][0]), (9,5,extra[key][1])]:
        for d, v in enumerate(row, months[m-1]+start-1):
            assert out.setdefault(d, v) == v
    assert len(out) == 53
    return out


def main():
    for key, pairs in [("I", I), ("H", H)]:
        data = sample(pairs, key)
        assert set(data.values()) <= set(seq)
        for title, bounds in rules.items():
            missed = [d for d,v in sorted(data.items()) if predict(d,bounds) != v]
            assert len(data)-len(missed) == {"I": [53,52,37,42], "H": [50,49,39,39]}[key][list(rules).index(title)]
            print(key, title, len(data)-len(missed), [cycle[(29+x)%60] for x in missed])
            if title == "表":
                assert missed == ([] if key == "I" else [months[8]+i for i in (5,6,8)])
        for title, dates in [("表",front), ("注",daily)]:
            repeats = [i for i,d in enumerate(dates) if i and data[d-1] == data[d]]
            expected = set(range(2,24,2))
            if title == "注":
                expected.remove(14)
            if key == "H":
                expected.remove(16)
            assert set(repeats) == expected
            assert all(seq[(seq.index(data[d-1])+1)%12] == data[d] for d in dates[1::2])
            print(key, title, "節", len(repeats), "中氣順進", 12)
        for i in [14,16]:
            # Transition inferred locally from day branch minus observed officer.
            d = front[i]
            print(key, names[i], "".join("子丑寅卯辰巳午未申酉戌亥"[(29+j-seq.index(data[j]))%12]
                                      for j in range(d-(2 if i == 14 else 5),d+2)))
    for i,d in enumerate(front[1:],1):
        print(f"|{names[i]}|{h['FRONT'][i]}|{cycle[(28+d)%60]}|{I[i]}|{H[i]}|")


if __name__ == "__main__":
    main()
