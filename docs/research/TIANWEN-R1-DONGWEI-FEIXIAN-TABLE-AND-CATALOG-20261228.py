"""逐岁复核现代图三、图四和表三，对照卷七传文。仅用标准库，不联网。"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__)
SOURCE = HERE.with_name(HERE.stem + "-evidence.json")
SVG = HERE.with_suffix(".svg")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def differences(x, y):
    """仅比较共有的岁标。缺录不作相合或相异。"""
    return sorted(k for k in x.keys() & y.keys() if x[k] != y[k])


def audit(d):
    branches, roles = d["branches"], d["roles"]
    require(branches == "寅卯辰巳午未申酉戌亥子丑" and roles == "命貌福官迁疾妻奴子田兄财", "坐标")
    require(len(set(d["zodiac"])) == len(d["zodiac"]) == 12, "宫名")
    starts = d["start_labels"]
    require(len(starts) == 12 and starts[0] == 1 and starts[7] == 78, "段首")
    bounds = list(zip(starts, starts[1:] + [101]))
    index = {n: i for i, (a, b) in enumerate(bounds) for n in range(a, b)}
    require(len(index) == 100 and all(a < b for a, b in bounds), "岁标区间")

    def read_fig(rows):
        require(len(rows) == 12, "图宫数")
        out = {}
        for j, ages in enumerate(rows):
            for age in ages:
                require(type(age) is int and age not in out, f"重复或无效岁标 {age}")
                out[age] = branches[j]
        require(sorted(out) == list(range(1, 74)), "复原图岁标")
        return out

    f3, f4 = map(read_fig, [d["figure3"], d["figure4"]])
    t3 = {}
    for role, ages, zodiac in d["table3_rows"]:
        for age in ages:
            require(role == roles[index[age]] and age not in t3, "表三分段或岁标")
            t3[age] = branches[d["zodiac"].index(zodiac)]
    require(len(t3) == 20 and t3.keys() <= f3.keys(), "表三覆盖")
    w = {}
    halves = d["explicit_half_years"]
    require(halves == [82, 91], "半年项")
    require(len(d["xingxue_detail_rows"]) == 12, "详说段数")
    for i, row in enumerate(d["xingxue_detail_rows"]):
        a, b = bounds[i]
        require(len(row) == b - a and row[0] == roles[i], f"卷七段 {i + 1}")
        for n, char in enumerate(row, a):
            w[n] = branches[roles.index(char)]
    base = d["base_in_half_years"]
    duration = [sum(1 if n in halves else 2 for n in range(a, b)) for a, b in bounds]
    require(duration == d["detail_totals_in_half_years"], "逐段时长")
    require(len(base) == 12 and sum(base) == 201 and sum(duration) == 198, "两种时长")
    gap = {roles[i]: (x-y)/2 for i, (x, y) in enumerate(zip(base, duration)) if x != y}
    require(gap == {"子": 0.5, "财": 1}, "段长差异")

    def predict(kind, signs, end):
        # i 为本限在寅起地支序上的位置，k 是从0开始的段内位置。
        result = {}
        for n in range(1, end+1):
            i = index[n]
            k = n - starts[i]
            a, b = 4*signs[i], -4*signs[i]
            if kind == "six":
                off = (0, 0, 6, 6, a, b)[k % 6]
            elif k < 4:
                off = (0, 0, 6, 6)[k]
            elif kind == "triad":
                off = (a, b, 0)[(k-4) % 3]
            elif kind == "alternate":
                off = (a, 0, b, 0)[(k-4) % 4]
            else:
                raise ValueError(kind)
            result[n] = branches[(i+off) % 12]
        return result

    parity = [(-1)**i for i in range(12)]
    require(f3 == predict("triad", parity, 73), "图三逐岁不符")
    require(f4 == predict("six", parity, 73), "图四逐岁不符")
    old_diff = differences(f3, predict("alternate", parity, 73))
    require(old_diff[0] == 6 and len(old_diff) == 32, "旧条件式差异")
    # 固定段长、本对三合与六位周期，只让每段三合先后可选。
    fits = []
    for i, (a, b) in enumerate(bounds):
        options = [s for s in (1, -1) if not differences(
            {n: w[n] for n in range(a, b)}, predict("six", [s]*12, 100))]
        require(options, f"第{i+1}段不符合六位式")
        fits.append("".join("+" if s == 1 else "-" for s in options))
    require(fits == ["-", "-", "+", "-", "+", "+", "-", "+", "+-", "-", "+", "+-"], "方向集合")
    diff = differences(f3, f4)
    only = sorted(set(diff) & t3.keys())
    require(len(diff) == 17 and only == [44, 59] and sum(k <= 15 for k in diff) == 5, "图间判别位")
    require(sum(any(f4[n] != t3[n] for n in ages) for _, ages, _ in d["table3_rows"]) == 4, "表三异行")
    require(all(t3[n] == f4[n] for n in only), "判别位归属")
    require(differences(f4, w) == [5, 6, 11, 12, 64, 65, 71, 72], "图四与详说")
    require(differences(t3, f3) == [42, 44, 59, 62, 63, 64, 65], "表三与图三")
    require(differences(t3, f4) == [42, 62, 63, 64, 65], "表三与图四")
    require(differences(t3, w) == [42, 62, 63, 71, 72], "表三与详说")
    # 第一次遇到三合的先后无论怎样取，六位式在表三20岁中的可辨范围。
    from itertools import product
    from collections import Counter
    hist = Counter()
    for choices in product((1, -1), repeat=4):
        actual = predict("six", [1]*3 + list(choices) + [1]*5, 73)
        hist[len(t3) - len(differences(t3, actual))] += 1
    require(hist == {18: 2, 17: 2, 16: 4, 15: 4, 14: 2, 13: 2}, "三合先后敏感性")
    cat = d["catalogue"]
    u, v = cat["shidian"], cat["wikisource"]
    k = cat["section_index"]-1
    require(len(u) == len(v) == len(cat["order"]) == 14 and k == 8, "目录项目")
    require(u[:k]+u[k+1:] == v[:k]+v[k+1:] and u[k] == 10 and v[k] == 30, "主条异文")
    residual = sum(u)-u[k]
    require(residual == 43 and cat["subtotal"]-residual == 10, "目录小计")
    stars = cat["anchors_14_22"]
    require(len(stars) == 9 and "".join(stars) == "木火土金水日月炁孛罗计", "九卷十一曜")
    heads = cat["header_lines"]
    require(len(heads) == 30 and heads == sorted(set(heads)), "三十卷题")
    bodies = cat["eleven_bodies_lines"]
    require(len(bodies) == 11 and bodies == sorted(set(bodies)), "十一曜题")
    require([sum(heads[j] <= x < heads[j+1] for x in bodies) for j in range(13,22)]
            == [len(n) for n in stars], "十一曜与卷界")
    require(cat["other_anchors"]["22"] == "三辰通載" and 22 > 3*7, "等分反例")
    result = {
        "两图相异": diff, "表三能区分两图": only, "图三与旧隔位假设相异": old_diff,
        "图四与卷七相异": differences(f4, w), "表三与图三相异": differences(t3, f3),
        "表三与图四相异": differences(t3, f4), "表三与卷七相异": differences(t3, w),
        "卷七各段允许方向": fits, "六位式与表三相合岁数及组合数": dict(sorted(hist.items())),
        "起例减详说年数": gap, "目录试代": {x: residual+x for x in [8,10,12,18,30]},
        "同卷两曜": [i for i,s in enumerate(stars,14) if len(s) == 2],
    }
    return result, (t3, f3, f4, w)

def figure(series):
    """画出有记载的20个岁标。表三留在首行，其他行逐格与它比。"""
    table, f3, f4, w = series
    ages = sorted(table)
    ink, muted = "#122d39", "#46606a"
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="625" viewBox="0 0 1280 625" role="img" aria-labelledby="title desc">',
             '<title id="title">洞微飞限，二十个岁标的四重对读</title>',
             '<desc id="desc">图三与图四在表内仅44、59岁不同，二处均合图四。图四与卷七各合十五岁，分歧见64、65、71、72岁。</desc>',
             '<rect width="1280" height="625" fill="#f8f7f2"/>',
             '<g font-family="Noto Sans CJK SC, Microsoft YaHei, sans-serif">']

    def label(x, y, value, size=18, color=ink, weight=400, anchor="start"):
        lines.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{value}</text>')

    def box(x, y, width, height, color, radius=6):
        lines.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" fill="{color}"/>')

    label(46, 46, "天问   /   星命文献校读                                         洞微飞限     01", 17, "#116a65", 600)
    label(44, 99, "表三的二十个岁标中，只有两处能区分图三与图四", 35, ink, 700)
    label(46, 139, "按梁签判寅宫坐命的图例对位。下三行逐格与首行比较，深色岁标标出两图相异处。", 20, muted)
    for j, n in enumerate(ages):
        x = 185 + j*52
        if f3[n] != f4[n]:
            box(x-23, 163, 46, 39, "#126561")
        label(x, 190, n, 20, "#ffffff" if f3[n] != f4[n] else muted, 700, "middle")
        for i, source in enumerate(series):
            y = 214+58*i
            different = source[n] != table[n]
            bg = ink if i == 0 else ("#f7ddcc" if different else "#e1ede7")
            fg = "#ffffff" if i == 0 else ("#93380d" if different else "#134f4b")
            box(x-23, y, 46, 50, bg)
            label(x, y+34, source[n], 24, fg, 700 if i == 0 or different else 400, "middle")
    label(47, 190, "岁标", 18, muted)
    for i, title in enumerate(["表三", "图三", "图四", "卷七详说"]):
        label(46, 247+58*i, title, 20, ink, 600)
    for x, a, b in [(45, "44、59 岁", "两处都合图四。"), (410, "42、62、63 岁", "两图和卷七都与表三不同。"), (826, "64、65 与 71、72 岁", "前两岁合卷七，后两岁合图四。")]:
        label(x, 494, a, 21, ink, 700)
        label(x, 530, b, 19, muted)
    box(46, 560, 17, 17, "#e1ede7", 2)
    label(73, 575, "与表三同宫", 16, muted)
    box(205, 560, 17, 17, "#f7ddcc", 2)
    label(232, 575, "与表三异宫", 16, muted)
    label(1217, 575, "靳志佳文（2023）图三、图四、表三及《星学大成》卷七受读  ·  现代对读图", 16, muted, 400, "end")
    return "\n".join(lines+["</g>", "</svg>", ""])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-svg", action="store_true", help="重绘同名对读图")
    args = parser.parse_args()
    results, series = audit(json.loads(SOURCE.read_text(encoding="utf-8")))
    data = figure(series).encode("utf-8")
    if args.write_svg:
        SVG.write_bytes(data)
    require(SVG.read_bytes() == data, "对读图与数据不一致")
    print(json.dumps(results, ensure_ascii=False, indent=2))
