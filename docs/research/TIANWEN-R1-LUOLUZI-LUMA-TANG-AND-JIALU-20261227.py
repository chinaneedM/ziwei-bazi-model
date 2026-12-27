"""《四家注》卷三的条件检验。书影手录、跨注假设与历日窗口分开。"""
import json

G = "甲乙丙丁戊己庚辛壬癸"
Z = "子丑寅卯辰巳午未申酉戌亥"
J = tuple(G[i % 10] + Z[i % 12] for i in range(60))
LU = dict(zip(G, "寅卯巳午巳午申酉亥子"))
MA = dict(zip(Z, "寅亥申巳" * 3))
# 庚午无月。狄、庚申的七月和正月按月序补干支，仅供比较。
CASES = {
    "昙莹": ("庚午", None, "壬辰", "丁未"),
    "王注": ("甲申", "丁丑", "己亥", "丙寅"),
    "狄相": ("戊申", "庚申", "辛未", "癸巳"),
    "庚申人": ("庚申", "戊寅", "丙午", "乙未"),
    "魏大夫": ("戊戌", "乙卯", "戊午", "丁巳"),
}
SOLSTICE = {1006: "壬戌", 1066: "丁丑", 1126: "辛卯", 1186: "丙午", 1246: "庚申"}


def check(got, want):
    if got != want:
        raise ValueError((got, want))


def zi(g, b):
    return G[(G.index(g) * 2 + Z.index(b)) % 10] + b


def month(g, b):
    return G[(G.index("丙戊庚壬甲"[G.index(g) % 5]) + (Z.index(b)-2) % 12) % 10] + b


def compare(pillars):
    y, m, d, h = pillars
    check(all(p in J for p in pillars if p is not None), True)
    if m is not None:
        check(month(y[0], m[1]), m)
    check(zi(d[0], h[1]), h)
    b = LU[y[0]]
    horses = "".join(k for k, p in zip("年月日时", pillars) if p and MA[p[1]] == b)
    a, u, v = (zi(p[0], b) for p in (y, d, h))
    return dict(pillars=pillars, branch=b, horse=horses, year=a, day=u, hour=v, equal=u == v)




def bracket(d, h):
    check(d in J and h in J and d[0] == h[0], True)
    i = Z.index(LU[d[0]])
    sides = {Z[(i-1) % 12], Z[(i+1) % 12]}
    return [{d[1], h[1]} == sides, zi(d[0], h[1]) == h]


def replay():
    check(len(set(J)), 60)
    for g in G:
        for b in Z:
            check(zi(g, b)[0], G[(G.index("甲丙戊庚壬"[G.index(g) % 5])+Z.index(b)) % 10])
            check(month(g, b)[0], G[(2*G.index(g)+Z.index(b)+(12 if b in "子丑" else 0)) % 10])
    rows = {k: compare(v) for k, v in CASES.items()}
    check([r["horse"] for r in rows.values()], ["年", "年", "日", "月日", "月"])
    check([r["day"] + r["hour"] for r in rows.values()],
          ["戊申戊申", "丙寅庚寅", "癸巳丁巳", "丙申甲申", "丁巳乙巳"])
    # 同支是前提，整柱同值是另加的强条件。逐年用各自年禄支。
    cohort = [p for p in J if LU[p[0]] == MA[p[1]]]
    check(set(cohort), set("甲申 甲子 甲辰 庚寅 庚午 庚戌".split()))
    grid = {}
    for y in cohort:
        b = LU[y[0]]
        n = 0
        for d in J:
            for t in Z:
                h = zi(d[0], t)
                same = zi(d[0], b) == zi(h[0], b)
                check(same, (G.index(d[0]) + Z.index(t)) % 5 == 0)
                n += same
        check(n, 144)
        grid[y] = n
    changed = compare(("庚午", None, "壬辰", "丙午"))
    check([changed[k] for k in ("year", "day", "hour")], ["甲申", "戊申", "丙申"])
    month_test = {g: zi(g, "申") for g in G}
    check(month("庚", "申"), "甲申")
    check([g for g, p in month_test.items() if p == "甲申"], ["乙", "庚"])
    literal = [d for d in J if d[0] in "乙庚" and d == zi(d[0], "申")]
    check(literal, [])
    check([zi("壬", z) for z in "午申寅子"], ["丙午", "戊申", "壬寅", "庚子"])
    check(month("丙", "子"), "庚子")
    check(zi("丙", "子"), "戊子")
    check(LU["庚"], "申")
    starts = {t: "".join(g for g in G if zi(g, t)[0] == "庚") for t in "午申"}
    check(starts, {"午": "甲己", "申": "戊癸"})
    offsets = {}
    for y, p in SOLSTICE.items():
        check(J[(y-4) % 60], "丙午")
        offsets[y] = {d: (J.index(d)-J.index(p)+30) % 60 - 30 for d in ("壬子", "壬午")}
        for before in range(12, 18):
            for after in range(12, 18):
                selected = [d for d, a in offsets[y].items() if -before <= a <= after]
                check(selected, ["壬子" if y in (1006, 1186, 1246) else "壬午"])
    originals = "戊寅戊午 戊辰戊午 丁巳丁未 己未己巳 壬戌壬子 癸丑癸亥".split()
    pairs = {p: bracket(p[:2], p[2:]) for p in originals}
    check(list(pairs.values()), [[False, True], [True, True], [True, True],
                                 [True, True], [True, False], [True, True]])
    legal = [d+h for d in J for h in J if d[0] == h[0] and all(bracket(d, h))]
    check(set(legal), set("戊辰戊午 丁巳丁未 己未己巳 癸丑癸亥 癸亥癸丑".split()))
    return dict(rows=rows, synthetic=changed, per_year_out_of_720=grid,
                month_test=month_test, literal_day_matches=literal, starts=starts,
                solstice=SOLSTICE, offsets=offsets, pairs=pairs, legal=legal)


if __name__ == "__main__":
    print(json.dumps(replay(), ensure_ascii=False))
