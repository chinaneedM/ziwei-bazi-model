"""《三命指迷赋》八处手录读值的有限复算。只用标准库，不联网。"""
import json

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
PILLARS = tuple(STEMS[i % 10] + BRANCHES[i % 12] for i in range(60))
SOUNDS = "金火木土金火水土金木水土火木水" * 2
# 按版面次序录入干支及五项注字。天乙逐柱标签和禄马第三柱异标另列。
# J19、T20 的禄马日时控制仅为按位置当作日柱的条件试算，非改字。
T_R = {
    "旺禄": ("丁卯 戊午 戊午 戊午 己酉", "火火火火土"),
    "印绶": ("甲午 癸酉 癸酉 癸亥 甲子", "金金金水金"),
    "天乙": ("己未 壬申 戊子 壬子 癸亥", "火金火木水"),
    "攀鞍": ("丁未 丙午 丙午 甲午 丁酉", "水水水金火"),
    "偏官": ("甲子 庚午 庚午 庚辰 辛酉", "金土土金木"),
    "禄马": ("庚午 甲申 庚午 甲申 乙亥", "土水土木火"),
    "驿马": ("丙寅 丙申 辛亥 癸亥 丁亥", "火火金水土"),
    "杀并": ("乙巳 戊寅 甲寅 丙寅 己巳", "火土木火木"),
}
W = {
    **T_R,
    "天乙": ("乙未 壬申 戊子 壬子 癸亥", "火金火木水"),
    "攀鞍": ("丁未 甲午 丙午 甲午 丁酉", "水水水金火"),
    "禄马": ("庚午 甲申 庚午 甲申 乙亥", "土土土水火"),
    "杀并": ("乙巳 戊寅 甲寅 丙寅 己巳", "火土水火木"),
}
# J14 局部核读。未把 T 的其余例整批代入 J。
LABELS = {"J14": "", "T15": "", "W187": "", "R印12": "月日时"}
LUMA_LABELS = {"J19": "年月月时胎", "T20": "年月月时胎", "W189": "年月日时胎", "R印18": "年月日时胎"}
NOBLE = {"乙": "子申", "己": "子申", "戊": "丑未"}  # 限此三干，不分昼夜


def sound(pair):
    return SOUNDS[PILLARS.index(pair) // 2]


def month_stem(year, branch):
    offset = (BRANCHES.index(branch) - 2) % 12
    return STEMS[(2 * STEMS.index(year[0]) + 2 + offset) % 10]


def controls(row):
    """保留原字，只列观察值与通常模型的差异。"""
    text, notes = row
    pillars = text.split()
    year, month, day, hour, fetal = pillars
    if len(notes) != 5:
        raise ValueError(row)
    actual = "".join(map(sound, pillars))  # 同时拒绝不在六十甲子中的配对
    values = {
        "月": (month[0], month_stem(year, month[1])),
        "时": (hour[0], STEMS[(2 * STEMS.index(day[0]) + BRANCHES.index(hour[1])) % 10]),
        "胎": (fetal, STEMS[(STEMS.index(month[0]) + 1) % 10]
               + BRANCHES[(BRANCHES.index(month[1]) + 3) % 12]),
    }
    values.update({pos + "音": (a, b) for pos, a, b in zip("年月日时胎", notes, actual)})
    return {key: a + "→" + b for key, (a, b) in values.items() if a != b}


def mismatches(rows):
    result = {}
    for name, row in rows.items():
        differences = controls(row)
        if differences:
            result[name] = differences
    return result


def noble(row):
    year, month, day, hour, _ = row[0].split()
    return {
        anchor[0]: "".join(pos for pos, pair in zip("月日时", (month, day, hour))
                            if pair[1] in NOBLE[anchor[0]])
        for anchor in (year, day)
    }


def main():
    candidates = {y: [sound(y), month_stem(y, "申") + "申"]
                  for y in PILLARS if y[1] == "未"}
    by_fire = [y for y, (n, _) in candidates.items() if n == "火"]
    by_month = [y for y, (_, m) in candidates.items() if m == "壬申"]
    ty = {"T与R": noble(T_R["天乙"]), "W": noble(W["天乙"])}
    a, b = mismatches(T_R), mismatches(W)
    if not (len(candidates) == 5 and by_fire == by_month == ["己未"]
            and ty == {"T与R": {"己": "月日时", "戊": ""}, "W": {"乙": "月日时", "戊": ""}}
            and [src for src, label in LABELS.items() if label] == ["R印12"]
            and LABELS["R印12"] == ty["T与R"]["己"]):
        raise ValueError("天乙读值或约束改变，请复核")
    if a != {"旺禄": {"月": "戊→丙"}, "禄马": {"时音": "木→水"},
             "驿马": {"时": "癸→己"}, "杀并": {"日音": "木→水"}}:
        raise ValueError(a)
    if b != {"旺禄": a["旺禄"], "驿马": a["驿马"], "禄马": {"月音": "土→水"},
             "天乙": {"月": "壬→甲", "年音": "火→金"},
             "攀鞍": {"月": "甲→丙", "胎": "丁酉→乙酉", "月音": "水→金"}}:
        raise ValueError(b)
    without_day = [src for src, labels in LUMA_LABELS.items() if "日" not in labels]
    if without_day != ["J19", "T20"] or T_R["禄马"][0].split()[2] != "庚午":
        raise ValueError("请复核原柱标")
    print(json.dumps({"禄马原柱标": LUMA_LABELS, "禄马无明标日柱": without_day,
                      "未年候选_纳音与申月": candidates, "火": by_fire, "壬申": by_month,
                      "天乙原缀贵": LABELS, "通常表可匹配位置": ty,
                      "T与R的原读→模型": a, "W的原读→模型": b}, ensure_ascii=False))


if __name__ == "__main__":
    main()
