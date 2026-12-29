"""政和三年十月、十一月《纪元历》局部复算。兼检验跨柱遁干。可选参数 calendarData.js [影像目录]。"""

from fractions import Fraction as Q
from itertools import product, accumulate
from hashlib import sha256
import json
from pathlib import Path
import sys


def require(test):
    if not test:
        raise ValueError("inconsistent reconstruction")


F, YEAR, MONTH = 7290, 2662626, 215278
QI = 15 * F + 1592 + Q(3, 4)
TURN = 200873 + Q(990, 10000)
W = (28613460 + 1113 - 1100) * YEAR
EPOCH_MOON = W - W % MONTH
LIMIT = Q(3, 4) * F
RATE = Q(119, 1811)


def gz(index):
    return "甲乙丙丁戊己庚辛壬癸"[index % 10] + "子丑寅卯辰巳午未申酉戌亥"[index % 12]


def split(total):
    # 先保留气积分全值算入转，求干支时才按旬周取余。己卯在甲子零起序为15。
    whole, rem = divmod(total, F)
    return gz(whole + 15), rem


def quantize(value, mode):
    # 此例所有待量化的商均非负。逐项向上取整仅作逆向压力测试。
    if mode == "exact":
        return value
    if mode == "trunc100":
        return Q(value * 100 // 1, 100)
    if mode == "trunc":
        return value // 1
    if mode == "nearest":
        return (value + Q(1, 2)) // 1
    if mode == "up":
        return -(-value // 1)
    raise ValueError(mode)


def correct(j, modes):
    # 只列立冬与大雪后的两个目标经朔。天正十一月经朔记作 j=0。
    mean = EPOCH_MOON + j * MONTH
    term, elapsed = divmod(mean - W, QI)
    days, part = divmod(elapsed, F)
    turn_days, turn_rem = divmod(mean % TURN, F)
    # 常气朏积、损率、相邻损率。至前一气大雪沿用前气合差。
    sun0, loss, adjacent = {21: (965, 257, 323), 23: (385, 385, 323)}[term]
    # 入转命日算外。满十五日查第十六日，满十七日查第十八日。
    moon0, gain = {16: (867, 643), 18: (2061, 431)}[turn_days + 1]
    mid, half, delta, half_delta, partial, lunar = modes
    a, b = (quantize(n * RATE, mid) for n in (loss, adjacent))
    diff = abs(b - a)
    change = quantize(diff * RATE, delta)
    first = a - quantize(Q(diff, 2), half) + quantize(Q(change, 2), half_delta)
    # 秋分后，初率从中平率减半合差，加半日差。日差逐日累加。
    used = sum(first + i * change for i in range(days))
    sun = sun0 - used - quantize((first + days * change) * part / F, partial)
    moon = moon0 + quantize(gain * turn_rem / F, lunar)
    fixed = mean - sun + moon
    day, rem = split(fixed)
    # 秋分后常规注历门限。未执行日食、月长连排等另行调整。
    label = split(fixed + F * (rem >= LIMIT))[0]
    return day, rem, label, sun, moon


def main():
    require(YEAR == 24 * QI == 365 * F + 1776)
    require(MONTH == 29 * F + 3868 == TURN + F + 7114 + Q(9010, 10000))
    require((W, W % (60 * F), W % MONTH) == (76186977160098, 432498, 175280))
    require(split(W) == ("戊寅", 2388))
    require(gz(15) == "己卯")
    # 儒略1113年元旦记为1，取上年十二月唯一戊寅日定位天正冬至。
    base = 1721423 + 365 * 1112 + 1112 // 4
    solstices = [n for n in range(-30, 1) if gz(base + n + 49) == split(W)[0]]
    require(solstices == [-16])

    def ordinal(total):
        return solstices[0] + total // F - W // F

    for z, name, expected in [(21, "立冬", "丁酉"), (22, "小雪", "癸丑"), (23, "大雪", "戊辰")]:
        day, rem = split(W + z * QI)
        require(day == expected)
        require(ordinal(W + z * QI) == {21: 303, 22: 319, 23: 334}[z])
        print(name, day, "余", rem, "年内序", ordinal(W + z * QI))
    starts = []
    for j, expected in [(12, ("戊申", 4744)), (13, ("戊寅", 1322))]:
        mean = EPOCH_MOON + j * MONTH
        require(split(mean) == expected)
        term, elapsed = divmod(mean - W, QI)
        print("经朔", j, *expected, "入气", term, *divmod(elapsed, F),
              "入转", *divmod(mean % TURN, F))
        for mode in ("exact", "trunc100", "trunc", "nearest", "up"):
            day, rem, label, sun, moon = correct(j, [mode] * 6)
            require(day == expected[0])
            require(label == ("己酉" if (j, mode) == (12, "up") else day))
            if mode == "exact":
                require(round(rem, 6) == Q({12: 5436073789, 13: 3641868556}[j], 10**6))
                starts.append(ordinal(mean - sun + moon) + int(rem >= LIMIT))
            print(f"  {mode:8} 气朏 {float(sun):10.6f} 转朒 {float(moon):11.6f}"
                  f" 定朔 {day} {float(rem):11.6f} 距阈 {float(LIMIT - rem):11.6f} 注历 {label}")
        variants = [correct(j, m) for m in product(("exact", "trunc", "nearest"), repeat=6)]
        require(len(variants) == 729 and all(v[2] == expected[0] for v in variants))
        values = [v[1] for v in variants]
        print("  六处量化组合", len(values), "小余范围", float(min(values)), float(max(values)))
    # 排定十月、十一月朔，再以所录碑文日序、官书十一月五日核对。
    require(starts == [314, 344])
    n = starts[0]
    for offset, day in [(-11, "丁酉"), (6, "甲寅"), (5, "癸丑"), (20, "戊辰"),
                        (24, "壬申"), (30, "戊寅"), (34, "壬午")]:
        require(gz(base + n + offset + 49) == day)
    require(base + n + 6 == 2127901 and n + 6 == 304 + 16)
    print("十月初七 甲寅 儒略1113-11-16 JDN", base + n + 6)


ROWS = {
    # 十月，十一月，闰月起与名，立冬，大雪。日序以该年儒略元旦为一。
    993: (291,350,321,10,305,335), 1053: (317,347,229,7,304,335),
    1113: (314,344,137,4,303,334), 1173: (311,341,45,1,303,333),
    1233: (308,337,0,0,303,333)
}


def sexday(y, n):
    return gz(1721423 + (y-1)*365 + (y-1)//4 + n + 49)


def m(g, b):
    return (2*g + 2 + (b-2) % 12) % 10


def h(g, b):
    return (2*g + b) % 10


def test_cases():
    require(1186 - 74 + 1 == 1113 and 1165 - 69 + 1 == 1097)
    require((gz(1113-4), gz(1097-4)) == ("癸巳", "丁丑"))
    for y, (a,b,leap,num,i,j) in ROWS.items():
        require(gz(y-4) == "癸巳")
        days = [n for n in range(min(a,i), max(b,j)+1) if sexday(y,n) == "甲寅"]
        require(days == {993:[350],1053:[335],1113:[320],1173:[305],1233:[]}[y])
        print(y, "民十", (a,leap if num==10 else b), "节亥", (i,j),
              "并查至最晚末界当日的甲寅", days, "十月七日", sexday(y,a+6))
        require((sexday(y,a+6) == "甲寅") == (y==1113))
    require([sexday(1186,n) for n in (199+21,317,347+21,377+20)] ==
            ["丁酉","甲戌","乙丑","甲午"])
    require([n for n in range(377,365+41) if sexday(1186,n) == "甲午"] == [397])
    require((m(9,11),m(9,2),h(0,7)) == (9,0,7))
    require([gz(k) for k in (29,59,50,7)] == ["癸巳","癸亥","甲寅","辛未"])
    # 四个备选以年或月干为起点，以寅或子为序首。给定月支、日支时，比较所配天干。
    counts = {}
    sample = None
    for year,b,d in product(range(60), range(12), range(12)):
        g = year % 10
        f = m(g,b)
        candidates = (m(f,d),h(f,d),m(g,d),h(g,d))
        k = len(set(candidates))
        counts[k] = counts.get(k,0) + 1
        if k == 4 and sample is None:
            sample = (gz(year), b, d, candidates)
        if (year,b,d) == (29,11,2):
            require(candidates == (0,0,0,0))
    print("候选干的不同值数 → 格数", counts, "首个四分例（支以子零起）", sample)
    require(counts == {1:1440, 2:6048, 3:576, 4:576})
    require(sample == ("甲子", 0, 0, (6, 4, 2, 0)))

def verify():
    m = json.loads(Path(__file__).with_name(Path(__file__).stem+"-evidence.json").read_text(encoding="utf-8"))
    if len(sys.argv) > 1:
        data = Path(sys.argv[1]).read_bytes()
        require(sha256(data).hexdigest()==m["table"]["sha256"])
        s = data.decode()
        def table(name):
            return json.JSONDecoder().raw_decode(s[s.index("[",s.index("function "+name+"()")):])[0]
        l,q = table("ChineseToGregorian"), table("calendricalSolarTerms")
        for y,info in ROWS.items():
            lunar,raw = l[y+105],q[y+105]
            terms = list(accumulate([raw[0]]+[d+14 for d in raw[1:]]))
            require(lunar[0] == y)
            require(tuple(lunar[10:12]+lunar[13:15]+terms[20:23:2]) == info)
        require([l[1186+105][i] for i in (7,10,11,12)] == [199,317,347,377])
        require(l[1187+105][1] == 41)
        print("table verified")
    if len(sys.argv) > 2:
        for item in m["files"]:
            require(sha256((Path(sys.argv[2])/item["cache"]).read_bytes()).hexdigest()==item["sha256"])
        print("PDFs verified",len(m["files"]))


if __name__ == "__main__":
    main()
    test_cases()
    verify()
    print("PASS")
