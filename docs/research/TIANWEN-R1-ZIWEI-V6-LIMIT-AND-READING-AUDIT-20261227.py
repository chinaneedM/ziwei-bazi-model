"""南阳堂卷六伤使与限位。数值仅检查相邻研究札记里的条件读法。"""

import json
from itertools import product

B = "子丑寅卯辰巳午未申酉戌亥"
G = "甲乙丙丁戊己庚辛壬癸"
GANZHI = tuple(G[i % 10] + B[i % 12] for i in range(60))
LU = "寅卯巳午巳午申酉亥子"
GUI = ("丑未", "子申", "亥酉", "亥酉", "丑未", "子申", "丑未", "午寅", "卯巳", "卯巳")
JU = (4, 6, 3, 5, 4, 6, 2, 5, 4, 3, 2, 5, 6, 3, 2) * 2
MODELS = set(product(range(2), range(1, 11)))
# 图读位置为常量。每列依次为人、顺逆、命、奴仆天伤、疾厄天使。
READINGS = (("孔", 1, "子", "巳", "未"), ("颜", -1, "寅", "未", "酉"),
            ("路", -1, "申", "丑", "卯"))


def check(label, actual, expected):
    if actual != expected:
        raise ValueError((label, actual, expected))
    return actual


def shift(branch, gap):
    return B[(B.index(branch) + gap) % 12]


def year(gz, gap):
    return GANZHI[(GANZHI.index(gz) + gap) % 60]


def palace(gz, life):
    stem = G[(2 * G.index(gz[0]) + 2 + (B.index(life) - 2) % 12) % 10]
    name = stem + life
    return name, JU[GANZHI.index(name) // 2]


def yang(gz):
    return shift(LU[G.index(gz[0])], 1)


def minor(y, age, direction=1):
    return B[(10 - 3 * B.index(y) + direction * (age - 1)) % 12]


def offset(age, model):
    k, start = model
    return k + (age - start) // 10


def fits(age, direction, delta):
    return {model for model in MODELS if (direction * offset(age, model) - delta) % 12 == 0}


def image_check():
    scores = []
    for swap in (False, True):
        scores.append(sum(shift(m, gap * (d if swap else 1)) == seen
                          for _, d, m, shang, shi in READINGS
                          for gap, seen in ((5, shang), (-5, shi))))
    check("fixed/reverse yin males", scores, [6, 2])
    values = [(age, year("庚戌", age - 1), minor("戌", age), minor("戌", age, -1))
              for age in (62, 73)]
    check("孔", values, [(62, "辛亥", "巳", "卯"), (73, "壬戌", "辰", "辰")])
    return {"fixed_vs_swap": scores, "annual_forward_reverse": values}


def previous(direction, target, table):
    hits = set()
    for model in MODELS:
        m = shift(target, -direction * offset(32, model))
        if any(m in row and palace(gz, m)[1] == 2
               for gz, row in zip(G, table) if (-1) ** G.index(gz) == direction):
            hits.add(model)
    return hits


def contrast():
    rows = {"宝": fits(51, 1, 5), "杭": fits(51, -1, 7), "叶_夹在中间": fits(52, 1, 6),
            "马": fits(47, 1, 5), "赵": fits(78, 1, 7),
            "项_禄": previous(-1, "寅", LU), "刘_贵": previous(1, "巳", GUI)}
    common = {(0, 1)} | {(1, s) for s in range(2, 11)}
    for key in ("宝", "杭"):
        check(key, rows[key], common)
    for key in ("叶_夹在中间", "项_禄", "刘_贵"):
        check(key, rows[key], {(1, 1), (1, 2)})
        check("51与" + key, rows["宝"] & rows[key], {(1, 2)})
    check("马", rows["马"], {(1, s) for s in range(1, 8)})
    check("赵", rows["赵"], {(0, s) for s in range(1, 9)} | {(1, 9), (1, 10)})
    check("马赵", rows["马"] & rows["赵"], set())
    check("不用叶项刘", rows["马"] & common, {(1, s) for s in range(2, 8)})
    check("阴男交换", rows["宝"] & fits(51, -1, 5), set())
    check("51与52顺行", [offset(a, (1, 2)) for a in (51, 52)], [5, 6])
    return {n: sorted(v) for n, v in rows.items()}


def bao():
    data = []
    for g, y in GANZHI[::2]:
        s = minor(y, 51)
        p, j = palace(g, shift(s, -5))
        if j == 2:
            data.append((g + y, p, s, shift(y, 52), shift(y, 58)))
    check("宝年", sorted(r[0] for r in data), sorted(("壬申", "壬辰", "壬子", "甲寅", "甲午", "甲戌")))
    narrowed = [row for row in data if row[2] in row[3:]]
    check("宝借丧虎", narrowed, [("壬申", "丁未", "子", "子", "午"), ("甲寅", "丁丑", "午", "午", "子")])
    return {"years": [r[0] for r in data], "if_on_axis": narrowed}


def hang(direction):
    pairs = []
    for g, y in GANZHI[1::2]:
        m = minor(y, 51, direction)
        if m == shift("午", -B.index(y)) and yang(g) == shift(m, -5):
            pairs.append((g + y, *palace(g + y, m)))
    if direction == -1:
        return check("杭逆", pairs, [])
    check("杭顺", sorted(pairs), [("乙酉", "乙酉", 2), ("辛卯", "辛卯", 3)])
    times = [(gz, month, hour) for (gz, p, j), hour, month in product(pairs, B, range(1, 13))
             if j == 2 and p[1] == shift("亥", B.index(hour)) == shift("丑", month - B.index(hour))]
    check("杭月时", times, [("乙酉", 6, "戌")])
    return {"before_ju": pairs, "water": times}


def ma():
    hits = []
    for g, y in GANZHI[::2]:
        m = shift(minor(y, 47), 6)
        p, j = palace(g + y, m)
        if shift(y, 46) == "辰" and j == 2:
            hits.append((g + y, minor(y, 47), p))
    check("马", hits, [("庚午", "寅", "甲申")])
    compare = [palace("庚午", shift("丑", month - B.index("申"))) for month in (2, 3)]
    check("马借申时", compare, [("癸未", 3), ("甲申", 2)])
    return {"inverse": hits, "month_2_3_if_shen": compare}


def ye():
    gz = year("辛巳", -51)
    return check("叶借巳", (gz, minor(gz[1], 52), shift("巳", 2)), ("庚寅", "未", "未"))


def zhao():
    birth = year("己酉", -77)
    m = yang("己酉")
    d = [shift(m, offset(a, (1, 2))) for a in (77, 78, 79)]
    position = (birth, *palace(birth, m), minor(birth[1], 78), shift(m, -5), d,
                shift(m, offset(78, (0, 2))))
    check("赵", position, ("壬辰", "丁未", 2, "卯", "寅", ["卯"] * 3, "寅"))
    return position


def duanmu():
    # Remove life=未 in the second test only. No assignment of 暗禄.
    rows = []
    for g in G[1::2]:
        m = LU[G.index(g)]
        if palace(g + "卯", m)[1] == 5:
            for model in sorted(MODELS):
                if shift(m, -offset(35, model)) == "亥":
                    rows.append((g + "卯", palace(g + "卯", m)[0], model))
    check("端木未", [row for row in rows if row[1][1] == "未"], [])
    check("端木放开一项", rows, [("乙卯", "己卯", (1, s)) for s in range(1, 6)])
    check("端木41", (shift("卯", -offset(41, (1, 5))), minor("卯", 41), shift("卯", 40)),
          ("亥", "巳", "未"))
    return rows


def main():
    report = {"images": image_check(), "water_models": contrast(), "宝": bao(), "杭": hang(1),
              "杭逆": hang(-1), "马": ma(), "叶": ye(), "赵": zhao(), "端木": duanmu()}
    print(json.dumps(report, ensure_ascii=False, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
