"""TN213 纸格复核。匿名手读为输入。Python 3 标准库，无网络和文件依赖。"""
import json

BRANCH = "子丑寅卯辰巳午未申酉戌亥"
INDEX = BRANCH.index
STARS = "紫微 太阳 武曲 天同 廉贞 天府 太阴 贪狼 巨门 天梁 七杀 破军".split()
# 局、日、查表格、按上列顺序读纸格、单记的“天將”候字格。
# 59至61的十二星沿用前文，问号不填。加号表示合看两半图。
READ = {
    "10+11": (6, 28, "申", "申巳辰卯子申酉戌亥丑寅午", "子"),
    "59": (6, 28, "申", "申巳辰卯子申?酉戌子丑巳", "亥"),
    "16+17": (5, 10, "卯", "卯子亥戌未丑寅卯辰午未亥", "巳"),
    "61": (4, 8, "卯", "卯子亥戌未丑卯辰巳未申子", "午"),
    "60": (3, 10, "未", "未辰卯寅亥酉戌亥子寅卯未", "丑"),
}
# 顶边接缝从左到右为午、未，底边为丑、子。保留图面顺序。
SEAMS = {"10+11": ("寅丑", "未申"), "16+17": ("午巳", "亥子")}
# 亥卯未年，起宫丑。两格沿纸面顺时针读丑、寅。
INNER = {"10+11": "未午", "60": "未申"}


def require(ok, context):
    if not ok:
        raise ValueError(context)


def place(x):
    return BRANCH[x % 12]


def difference(a, b):
    return (INDEX(a) - INDEX(b) + 6) % 12 - 6


def compare(key, row):
    n, d, table, observed, jiang = row
    q = (d + n - 1) // n
    r = n * q - d
    z = (1 + q + (-1) ** r * r) % 12
    f = (4 - z) % 12
    require(table == place(z) and len(observed) == len(STARS), key)
    want = "".join(place(z + i) for i in (0, -3, -4, -5, -8))
    want += "".join(place(f + i) for i in (0, 1, 2, 3, 5, 6, 10))
    diff = [difference(a, b) if a != "?" else None for a, b in zip(observed, want)]
    require(diff[:6] == [0] * 6, key)
    tail = [x for x in diff[6:] if x is not None]
    require(len(set(tail)) == 1, key)
    delta = tail[0]
    # 只用原十二项定差，不以“將”选差值。
    require(jiang == place(f + 4 + delta), key)
    require((INDEX(jiang) - INDEX(observed[8])) % 12 == 1, key)
    require((INDEX(observed[9]) - INDEX(jiang)) % 12 == 1, key)
    gap = (INDEX(observed[5]) - INDEX(observed[11]) - 1) % 12
    require(gap == (1 - delta) % 12, key)
    return {
        "predicted": want, "observed": observed, "matched": diff.count(0),
        "read": len(diff) - diff.count(None), "tail_delta": delta,
        "ju_jiang_liang": observed[8] + jiang + observed[9],
        "gap_after_pojun": gap,
        "sun_pojun": observed[1] == observed[11],
        "lian_liang": observed[4] == observed[9],
    }


def main():
    results = {k: compare(k, row) for k, row in READ.items()}
    for k, v in results.items():
        require(v["tail_delta"] == {"59": -1, "61": 1}.get(k, 0), k)
        require(v["sun_pojun"] == v["lian_liang"] == (k in ("59", "61")), k)
        require(v["read"] == (11 if k == "59" else 12), k)
    require(READ["10+11"][:3] == READ["59"][:3], "same table cell and input")
    require(READ["16+17"][:2] != READ["61"][:2] and
            READ["16+17"][2] == READ["61"][2], "same cell, different input")
    for k, (upper, lower) in SEAMS.items():
        require(difference(upper[1], upper[0]) == -1, k)
        require(difference(lower[1], lower[0]) == 1, k)
        require(difference(lower[0], upper[0]) == 5, k)
    directions = {k: difference(b, a) for k, (a, b) in INNER.items()}
    require(all(v[0] == "未" for v in INNER.values()), "起宫")
    require(directions == {"10+11": -1, "60": 1}, "阴女两图")
    print(json.dumps({"plates": results, "inner_direction": directions},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
