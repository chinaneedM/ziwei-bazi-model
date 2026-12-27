"""以本轮各页工作读法复核柱间关系。仅检验干支配套与若干可辨文本条件。"""

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
# 年月日时，集成614省略日时的行据所属小题展开，单独标明。
CASES = {
    "109袁": "甲寅戊辰乙亥丙子",
    "109蘇": "戊子癸亥乙未丙子",
    "109曹": "丁巳壬寅乙卯丙子",
    "110錢": "己巳乙亥甲子甲子",
    "110趙": "丙寅壬辰甲子甲子",
    "110平": "己丑甲戌甲子甲子",
    "607羊二": "甲戌辛未癸未癸丑",
    "607羊三": "庚申癸未辛未乙未",
    "607辛": "壬寅辛亥乙未丙子",
    "607卯": "己丑丙子乙卯丙子",
    "607丑": "丁巳壬子乙丑丙子",
    "614劉推": "甲寅甲辰乙亥丙子",
    "614丐推": "丙午癸巳乙亥丙子",
    "伊藤": "丁亥壬子乙卯丁亥",
}


def check(chart):
    y, m, d, h = [STEMS.index(c) for c in chart[::2]]
    a, b, c, e = [BRANCHES.index(c) for c in chart[1::2]]
    if len(chart) != 8 or any((i-j) % 2 for i, j in zip([y, m, d, h], [a, b, c, e])):
        raise ValueError(chart)
    return m == (2 * y + 2 + (b - 2) % 12) % 10, h == (2 * d + e) % 10


if __name__ == "__main__":
    bad_month = [k for k, v in CASES.items() if not check(v)[0]]
    bad_hour = [k for k, v in CASES.items() if not check(v)[1]]
    if len(CASES) != 14 or bad_month != ["614劉推"] or bad_hour:
        raise ValueError((bad_month, bad_hour))
    if [CASES[k][1::2].count("未") for k in ("607羊二", "607羊三")] != [2, 3]:
        raise ValueError("未数")
    if "巳" not in CASES["109曹"][1::2] or CASES["伊藤"][1::2] != "亥子卯亥":
        raise ValueError("明巳与月子")
    print("失配年/月、日/时", bad_month, bad_hour)
    for key in ("607羊二", "607羊三"):
        z = CASES[key][1::2]
        print(key, z.count("未"), ["".join(i for i in z if i in t) for t in ("亥巳", "酉丑", "酉申")])
    for key in ("109曹", "伊藤", "607辛", "607卯", "607丑"):
        v = CASES[key]
        print(key, v, v[6:] == "丙子", "巳" in v[1::2], "辛" in v[::2], v[1::2].count("子"))
