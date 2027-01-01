"""1256: read the two columns separately. Python 3.10+, astronomy-engine==2.1.19."""
import re
from datetime import date, timedelta
from fractions import Fraction as F
from pathlib import Path
import astronomy as a

NAMES = "立春 雨水 惊蛰 春分 清明 谷雨 立夏 小满 芒种 夏至 小暑 大暑 立秋 处暑 白露 秋分 寒露 霜降 立冬 小雪 大雪 冬至 小寒 大寒".split()
MONTHS = [30,29,30,29,29,30,29,29,30,30,30,29]
# I pp.5-6. Normalized graphs. H page index followed by month/day and day label.
FRONT = """1/1癸巳 1/16戊申 2/2甲子 2/17己卯 3/3甲午 3/18己酉
4/3甲子 4/19庚辰 5/5乙未 5/20庚戌 6/6乙丑 6/22辛巳
7/7丙申 7/22辛亥 8/8丙寅 8/23辛巳 9/10丁酉 9/25壬子
10/10丁卯 10/25壬午 11/11戊戌 11/26癸丑 12/11戊辰 12/26癸未""".split()
DAILY = """4左:1/1癸巳 5左:1/16戊申 6左:2/2甲子 7左:2/17己卯 8左:3/3甲午 9左:3/18己酉
10左:4/3甲子 11左:4/19庚辰 13右:5/5乙未 13左:5/20庚戌 15右:6/6乙丑 16右:6/22辛巳
17右:7/7丙申 18右:7/22辛亥 19右:8/7乙丑 20右:8/23辛巳 21右:9/10丁酉 22右:9/25壬子
23右:10/10丁卯 24右:10/25壬午 25右:11/11戊戌 26右:11/26癸丑 27右:12/11戊辰 28右:12/26癸未""".split()
ROW = [1256,29,59,88,118,147,176,206,235,264,294,324,354,0,0,354]
FIRST = date(1256,1,1) + timedelta(days=ROW[1]-1+7)
CYCLE = ["甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12] for i in range(60)]


def check(rows):
    days, bad = [], []
    for name, item in zip(NAMES, rows, strict=True):
        m, d = map(int, item[:-2].split("/"))
        assert 1 <= m <= 12 and 1 <= d <= MONTHS[m-1]
        day = sum(MONTHS[:m-1])+d-1
        days.append(day)
        if CYCLE[(29+day)%60] != item[-2:]:
            bad.append(name)
    return days, bad, sum(x < y for x,y in zip(days,days[1:]))


def limits(days, omit=()):
    # Hours since the first midnight. Each day is a half-open 24-hour window.
    starts = [24*d-i*F("365.2425") for i,d in enumerate(days) if i not in omit]
    return max(starts), min(starts)+24


def main():
    old = next(Path(__file__).parent.glob("*BINTUILU*20261221.md")).read_text(encoding="utf-8")
    rows = [m+"/"+d+g for m,d,g in re.findall(r"\[(\d+),(\d+),(..)\]",old)]
    assert len(rows)==len(FRONT)==len(DAILY)==24
    assert check(rows)[1:] == (["处暑","大雪","小寒"],22)
    assert [NAMES[i] for i,x in enumerate(rows) if x != FRONT[i]] == "春分 清明 谷雨 处暑 大雪 小寒".split()
    entries = [r.split(":")[1] for r in DAILY]
    assert [n for n,x,y in zip(NAMES,FRONT,entries) if x != y] == ["白露"]
    days, other = check(FRONT)[0], check(entries)[0]
    assert check(FRONT)[1:] == check(entries)[1:] == ([],23)
    assert ROW[1:13] == [29+sum(MONTHS[:i]) for i in range(12)]
    assert sum(MONTHS)==ROW[-1]==354 and (FIRST-date(2000,1,7)).days%60==29
    lo,hi = limits(days)
    assert lo < hi and limits(other)[0] >= limits(other)[1]
    for i in (6,14):
        l,h = limits(days,(i,))
        z = i*F("365.2425")-days[i]*24
        print(NAMES[i], "held out, hours", float(l+z), float(h+z))
        if i == 6:
            assert 22 < l+z < 23 < 24 < h+z < 25
        else:
            assert 0 <= l+z < h+z <= 24
    print("phase",float(lo),float(hi))
    t = a.Time.Make(1256,1,2,0,0,0)
    diffs = []
    for i,name in enumerate(NAMES):
        x = a.SearchSunLongitude((315+15*i)%360,t,60)
        t = x.AddDays(1)
        ref = (x.Utc()+timedelta(hours=8)).date()
        hist = FIRST+timedelta(days=days[i])
        diffs.append((ref-hist).days)
        print(f"|{name}|{FRONT[i]}|{DAILY[i]}|{hist:%m-%d}|{ref:%m-%d}|{diffs[-1]:+d}|")
    assert [diffs.count(i) for i in range(-2,3)] == [3,8,3,5,5]
    print([diffs.count(i) for i in range(-2,3)])


if __name__ == "__main__":
    main()
