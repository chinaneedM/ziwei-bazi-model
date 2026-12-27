"""TN213 限与月时旁注的条件复算。Python 3 标准库，无外部文件或网络。"""
import json

Z = "子丑寅卯辰巳午未申酉戌亥"
STEMS = "甲乙丙丁戊己庚辛壬癸"
X0 = {"寅午戌": "辰", "申子辰": "戌", "巳酉丑": "未", "亥卯未": "丑"}
# 年、性别、纸面命宫、读到的岁数及内缘支字。二字一组，前纸格、后内缘。
CHARTS = {
    "35": ("丙戌", "男", "辰", {"辰": 2, "巳": 12, "午": 22}, "辰戌 巳亥 戌辰"),
    "37": ("甲午", "女", "戌", {"戌": 6, "酉": 16, "申": 26, "未": 36, "午": 46},
           "辰午 巳巳 卯未 寅申 子戌 戌子"),
    "41": ("乙丑", "男", "亥", {"亥": 5, "戌": 15, "酉": 25, "申": 35}, "未丑 申寅 酉卯"),
    "42": ("癸丑", "女", "巳", {"巳": 5, "午": 15, "未": 25, "申": 35},
           "未丑 申子 酉亥 戌戌 巳卯"),
}
# 逆数时用作方位检验的旁注。夹界小字只在文中讨论。
MONTH_NOTES = {
    "37": (12, "卯", {1: "卯", 2: "寅", 6: "戌", 7: "酉", 10: "午", 12: "辰"}),
    "42": (8, "辰", {1: "巳", 2: "辰", 8: "戌"}),
}


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def step(p, n):
    return Z[(Z.index(p) + n) % 12]


def shift(y, n):
    return STEMS[(STEMS.index(y[0]) + n) % 10] + step(y[1], n)


def paths(notes):
    """只看月标，盲试十二个正月起格与两个方向。"""
    return [(p, d) for p in Z for d in (1, -1)
            if all(step(p, d * (m - 1)) == q for m, q in notes.items())]


def pair(p, month, hour):
    b = step(p, 1 - month)
    return p + b + step(b, Z.index(hour))


def compare(key):
    y, sex, ming, ages, letters = CHARTS[key]
    inner = dict(letters.split())
    n = ages[ming]
    x = next(p for triad, p in X0.items() if y[1] in triad)
    s = 1 if sex == "男" else -1
    d = s * (-1) ** (STEMS.index(y[0]) % 2)
    digits = [(offset, direction) for offset in (0, 1) for direction in (1, -1)
              if all(step(ming, direction * (offset + (a - n) // 10)) == p
                     and (a - n) % 10 == 0 for p, a in ages.items() if a != n)]
    branches = [direction for direction in (1, -1)
                if all(step(x, direction * (Z.index(v) - Z.index(y[1]))) == p
                       for p, v in inner.items())]
    check(digits == [(0, d)] and branches == [s], (key, digits, branches))
    result = {"directions": [d, s]}
    if key == "41":
        return result
    if key == "37":
        # 未只取自限字旁的支字，无独立流年题。
        ages_test = [a for a in range(n, n + 120) if shift(y, a - 1)[1] == inner["卯"]]
    else:
        label = "壬辰" if key == "35" else "辛卯"
        ages_test = [a for a in range(n, n + 120) if shift(y, a - 1) == label]
        if key == "35":
            check(ages_test == [7, 67], ages_test)
            ages_test = [67]  # 另有明记六十七。
    years = {shift(y, a - 1)[1] for a in ages_test}
    small = {step(x, s * (a - 1)) for a in ages_test}
    check(len(years) == len(small) == 1, key)
    t, xi = years.pop(), small.pop()
    big = "".join(step(ming, d * ((a - n) // 10)) for a in ages_test)
    check(inner[xi] == t, key)
    result.update(ages=ages_test, D=big, S=xi, T=t)
    if key == "35":
        check((big, xi, t) == ("戌", "戌", "辰"), result)
        return result
    m, h, observed = MONTH_NOTES[key]
    check(step("寅", m - 1 - Z.index(h)) == ming, key)
    check(paths(observed) == [(xi, -1)], key)
    masked = paths({i: p for i, p in observed.items() if i != 1})
    check(masked == ([("卯", 1), ("巳", -1)] if key == "42" else [("卯", -1)]), key)
    result["without_first_month"] = masked
    check(xi != t and xi not in big, result)
    result.update(reverse_then_forward={
        "S": pair(xi, m, h), "T": pair(t, m, h), "M": pair(ming, m, h),
        "D": [pair(p, m, h) for p in big],
    })
    return result


def main():
    data = {key: compare(key) for key in CHARTS}
    check(data["37"]["reverse_then_forward"]["S"] == "卯辰未", data["37"])
    check(data["42"]["reverse_then_forward"]["S"] == "巳戌寅", data["42"])
    a = paths({1: "寅", 8: "酉", 9: "戌"})
    b = paths({7: "午", 6: "未", 4: "酉", 2: "亥"})
    check(a == [("寅", 1)] and b == [("子", -1)], (a, b))
    data["month_controls"] = {"3+2": a, "35": b, "35_T": pair("辰", 12, "酉")}
    print(json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
