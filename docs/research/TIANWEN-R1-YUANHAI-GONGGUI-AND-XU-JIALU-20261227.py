"""书影转录的条件检验。Python 3 标准库。没有运行时排盘依赖。"""
import json

G = "甲乙丙丁戊己庚辛壬癸"
Z = "子丑寅卯辰巳午未申酉戌亥"
JZ = tuple(G[i % 10] + Z[i % 12] for i in range(60))
CANG = dict(zip(Z, "癸 癸辛己 甲丙戊 乙 乙戊癸 庚丙戊 丁己 乙己丁 庚壬戊 辛 辛丁戊 壬甲".split()))
YI = dict(zip(G, "丑未 子申 亥酉 亥酉 丑未 子申 丑未 午寅 卯巳 卯巳".split()))
LU = dict(zip(G, "寅卯巳午巳午申酉亥子"))
# 甲起，依次取克我而异阴阳的一干。编码不按甲乙合化取官。
GUAN = dict(zip(G, "辛庚癸壬乙甲丁丙己戊"))
PROSE = "甲寅甲子 壬子壬寅 甲申甲戌 戊申戊午 乙未乙酉 辛丑辛卯".split()
# 依卷二对齐。卷五末两项的先后按日支另核。
VERSE = "甲寅甲子 壬辰壬寅 甲申庚午 戊申戊午 乙未乙酉 辛丑辛卯".split()
XU = "戊辰戊午 丁巳丁未 己未己巳 壬戌壬子 癸丑癸亥".split()


def check(test, label):
    if not test:
        raise ValueError(label)


def hour(day, branch, delta=0):
    d = (JZ.index(day) + delta) % 60
    return G[(d * 2 + Z.index(branch)) % 10] + branch


def month(year, branch):
    i = (Z.index(branch) - 2) % 12
    return G[(2 * G.index(year[0]) + 2 + i) % 10] + branch


def classify(pair):
    check(len(pair) == 4 and pair[:2] in JZ and pair[2:] in JZ, pair)
    g, d, t, h = pair
    a, b = Z.index(d), Z.index(h)
    mids = [z for i, z in enumerate(Z) if {(i-1) % 12, (i+1) % 12} == {a, b}]
    if len(mids) != 1:
        return None
    z = mids[0]
    return dict(pair=pair, middle=z, hour=hour(pair[:2], h), same=g == t,
                officer=GUAN[g] in CANG[z], noble=z in YI[g], lu=z == LU[g])


def replay():
    check(len(set(JZ)) == 60 and len(CANG) == 12 and len(YI) == 10, "tables")
    expected = "甲丙戊庚壬" * 2
    for d in JZ:
        for h in Z:
            check(hour(d, h) == G[(G.index(expected[G.index(d[0])]) + Z.index(h)) % 10] + h, d+h)
    all_pairs = [classify(d + hour(d, h)) for d in JZ for h in Z]
    sides = [r for r in all_pairs if r is not None]
    check(len(all_pairs) == 720 and len(sides) == 120, "adjacency")
    check(classify("甲子甲子") is None and classify("甲子乙丑") is None, "degeneracies")
    check(classify("甲戌甲子")["middle"] == "亥", "wrap")
    check(classify("甲戌甲子")["lu"] is False, "wrong anchor")
    rows = {r["pair"]: r for r in sides}
    model = {}
    for name, src in (("II", PROSE), ("V", VERSE)):
        check(len(set(src)) == 6, name)
        selected = [rows[k] for k in src]  # keys enforce both the geometry and the hour
        check(all(r["hour"] == r["pair"][2:] for r in selected), name)
        model[name] = {k: sum(r[k] for r in selected) for k in ("same", "officer", "noble")}
    check(model == {"II": {"same": 6, "officer": 6, "noble": 4},
                    "V": {"same": 5, "officer": 4, "noble": 6}}, "layers")
    shared = set(PROSE) & set(VERSE)
    check({k for k, r in rows.items() if r["same"] and r["officer"] and r["noble"]} == shared,
          "common quartet")
    extras = {}
    for key, predicate, observed in (
            ("II_same_officer", lambda r: r["same"] and r["officer"], PROSE),
            ("V_noble", lambda r: r["noble"], VERSE),
            ("V_same_noble", lambda r: r["same"] and r["noble"], VERSE)):
        allowed = {k for k, r in rows.items() if predicate(r)}
        extras[key] = {"total": len(allowed), "not_listed": sorted(allowed-set(observed)),
                       "unexplained": sorted(set(observed)-allowed)}
    check(set(extras["II_same_officer"]["not_listed"]) == {"癸酉癸亥", "丁酉丁未", "癸卯癸丑"}, "II controls")
    check(extras["V_same_noble"]["unexplained"] == ["甲申庚午"], "heterogeneous")
    check(extras["V_same_noble"]["not_listed"] == ["丙戌丙申"], "external control")
    examples = {}
    for line in ["丁巳丙午甲寅甲子", "辛丑辛丑甲寅甲子"]:
        y, m, d, t = (line[a:a+2] for a in range(0, 8, 2))
        check(y in JZ and month(y, m[1]) == m and hour(d, t[1]) == t, line)
        z = rows[d+t]["middle"]
        examples[line] = {"noble": [z in YI[p[0]] for p in (y, m, d, t)],
                          "filled": [j for j, p in zip("年月", (y, m)) if p[1] == z]}
    check([r["noble"] for r in examples.values()] == [[False,False,True,True]]*2, "reference")
    check([r["filled"] for r in examples.values()] == [[],["年","月"]], "fill")
    xu = [classify(p) for p in XU]
    check(all(r["same"] and r["lu"] for r in xu), "Xu middle")
    check([r["pair"] for r in xu if r["hour"] != r["pair"][2:]] == ["壬戌壬子"], "Xu hour")
    controls = {d: [hour(d, "子", x) for x in (-1, 0, 1)] for d in ("壬戌","甲寅")}
    check(controls == {"壬戌":["戊子","庚子","壬子"], "甲寅":["壬子","甲子","丙子"]}, "Zi")
    check(classify("癸亥壬子") is None, "full rollover")
    check(month("庚午","亥") == "丁亥" and hour("己未","巳") == "己巳", "Song")
    check(Z[(Z.index("巳")+6) % 12] == "亥" and classify("己未己巳")["middle"] == "午", "Song positions")
    return dict(ordered=720, flanking=len(sides), scores=model, controls=extras,
                eight=[rows[p] for p in dict.fromkeys(PROSE+VERSE)], examples=examples,
                xu=xu, zi=controls)


if __name__ == "__main__":
    print(json.dumps(replay(), ensure_ascii=False, sort_keys=True))
