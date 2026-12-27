"""Conditional positional tests. CNTS-00047996572, images 5–8, 25–29, 37.

All dates are nominal inputs. No judgement, civil calendar or private charts.
Run with Python 3. Output uses branch names, image coordinates
(column label, one-based row) and null when the image column is absent.
"""

from itertools import product
import json

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
STEMS = "甲乙丙丁戊己庚辛壬癸"
HOURS = range(12)
MONTHS = range(1, 13)
# Image 6, continued on image 7. No column labelled 1.
TABLE = {
    2: "丑寅卯辰巳午未申酉戌亥子",
    3: "辰巳午未申酉戌亥子丑寅卯",
    4: "亥子丑寅卯辰巳午未申酉戌",
    5: "午未申酉戌亥子丑寅卯辰巳",
    6: "酉戌亥子丑寅卯辰巳午未申",
}
# Image 6, for 丙 or 辛 years only. Only these two pillars enter the test.
BUREAU = {"辛丑": 5, "乙未": 4}
# Image 8. Tentative stem-group reading 丁己祿午.
LU = dict(zip(STEMS, (2, 3, 5, 6, 5, 6, 8, 9, 11, 0)))


def branches(*positions):
    return "".join(BRANCHES[x % 12] for x in positions)


def placement(z, shift=0):
    """Image 7. The optional shift affects only the stars following 天府."""
    f = (4 - z) % 12
    return dict(紫=z, 府=f, 日=(z - 3) % 12, 月=(f + 1 + shift) % 12,
                機=(z - 1) % 12, 巨=(f + 3 + shift) % 12, 殺=(f + 6 + shift) % 12)


def chamber(m, h, cdir=-1, qdir=1):
    return ((1 + m - h) % 12, (1 + m + h) % 12,
            (10 + cdir * h) % 12, (4 + qdir * h) % 12)


def flanks(ming, a, b):
    return {a, b} == {(ming + 1) % 12, (ming - 1) % 12}


def literary(cdir=-1, qdir=1):
    """Image 25. Test immediately adjacent positions and two readings of 遇."""
    adjacent, opposite, same = [], [], []
    for m, h in product(MONTHS, HOURS):
        ming, shen, c, q = chamber(m, h, cdir, qdir)
        if flanks(ming, c, q):
            adjacent.append([m, branches(h, ming, c, q)])
        if h in (3, 9) and ming in (1, 7) and c == q:
            if c == ming:
                same.append([m, branches(h)])
            if c == (ming + 6) % 12:
                if not (c == shen):
                    raise ValueError("位置校验失败，昌曲与身宫")
                opposite.append([m, branches(h)])
    return adjacent, opposite, same


def veto(cdir=-1, qdir=1):
    """Images 8, 25, 37. For each flanking case, test all ten stems."""
    rows = []
    for m, h in product(MONTHS, HOURS):
        ming, shen, c, q = chamber(m, h, cdir, qdir)
        void, robbery = (11 - h) % 12, (11 + h) % 12
        if not ((ming == void) == (shen == robbery) == (m == 10)):
            raise ValueError("位置校验失败，十月空劫")
        if m == 10 and h in (0, 6):
            if not (ming == shen == void == robbery == (11 if h == 0 else 5)):
                raise ValueError("位置校验失败，逢空子午例")
        if flanks(ming, c, q):
            accepted = []
            for houses in ({ming}, {ming, (ming + 6) % 12}):
                accepted.append("".join(
                    stem for stem, lu in LU.items()
                    if houses.isdisjoint({void, robbery, (lu + 1) % 12, (lu - 1) % 12})
                ))
            rows.append([m, branches(h, ming, void, robbery), *accepted])
    return rows


def locate(n, d):
    """Conditional column decoding from the earlier opening-table analysis."""
    q = (d + n - 1) // n
    c = n * q - d
    z = (q + 1 + (-1)**c * c) % 12
    if c and q <= 12:
        if not (branches(z) == TABLE[c + 1][q - 1]):
            raise ValueError("位置校验失败，原表行列校验")
        return z, [c + 1, q]
    return z, None


def days():
    out = {}
    for m, hour in literary()[1]:
        ming, shen, c, q = chamber(m, BRANCHES.index(hour))
        # 庚寅起, branch distance forward from 寅, then stem modulo ten.
        stem = STEMS[(6 + (ming - 2) % 12) % 10]
        pillar = stem + branches(ming)
        n = BUREAU[pillar]
        out[hour] = {}
        for d in range(1, 31):
            z, cell = locate(n, d)
            p = placement(z)
            if p['日'] == p['月'] == c == q == shen == (ming + 6) % 12:
                out[hour][d] = [pillar, n, cell, branches(z, p['府'], shen)]
    if not (list(out['卯']) == [21] and list(out['酉']) == [2, 12, 15, 21]):
        raise ValueError("位置校验失败，卯酉时日期集")
    if not (out['卯'][21] == ['辛丑', 5, [5, 5], '戌午未']):
        raise ValueError("位置校验失败，土五廿一")
    if not (out['酉'][21] == ['乙未', 4, [4, 6], '辰子丑']):
        raise ValueError("位置校验失败，金四廿一")
    if not (out['酉'][2][2] == [3, 1] and out['酉'][12][2] is None):
        raise ValueError("位置校验失败，初二与十二")
    visible = [{day for day, result in by_day.items() if result[2]} for by_day in out.values()]
    if not (set.intersection(*visible) == {21}):
        raise ValueError("位置校验失败，零补列排除后交集")
    return out


def main():
    adjacent, opposite, same = literary()
    if not (adjacent == [[8, '寅未申午'], [8, '申丑寅子'], [10, '辰未午申'], [10, '戌丑子寅']]):
        raise ValueError("位置校验失败，文星暗拱")
    if not (opposite == [[3, '卯'], [3, '酉']] and same == [[9, '卯'], [9, '酉']]):
        raise ValueError("位置校验失败，文桂对宫与同宫月")
    reverse = literary(1, -1)
    if not ([m for m, _ in reverse[0]] == [2, 2, 4, 4] and reverse[1:] == (same, opposite)):
        raise ValueError("位置校验失败，反向月时")
    if not (all(literary(s, s) == ([], [], []) for s in (-1, 1))):
        raise ValueError("位置校验失败，同向昌曲")
    limits, reversed_limits = veto(), veto(1, -1)
    if not ([row[1] for row in limits] == ['寅未酉丑', '申丑卯未', '辰未未卯', '戌丑丑酉']):
        raise ValueError("位置校验失败，空劫支位")
    if not ([row[2] for row in limits] == ['甲乙丙戊辛壬癸', '乙丙丁戊己庚辛壬', '', '']):
        raise ValueError("位置校验失败，四组可用年干")
    if not ([len(row[2]) for row in reversed_limits] == [0, 0, 8, 7]):
        raise ValueError("位置校验失败，反向年干数")
    if any(row[3] for row in limits + reversed_limits):
        raise ValueError("位置校验失败，对宫禁例")
    if not (all(sum(len(row[2]) for row in rows) == 15 for rows in (limits, reversed_limits))):
        raise ValueError("位置校验失败，仅限本宫年干数")
    stars = [placement(z) for z in HOURS]
    if not (all((p['日'] + p['月']) % 12 == 2 and (p['日'] + p['巨']) % 12 == 4
               and (p['紫'] + p['府']) % 12 == 4 for p in stars)):
        raise ValueError("位置校验失败，日月巨门紫府支和")
    for offset in (-1, 1):
        shifted = [placement(z, offset) for z in HOURS]
        if not (all(p['日'] != p['月'] for p in shifted)):
            raise ValueError("位置校验失败，后段偏移")
    anchors = [branches(p['日'] + 6, p['紫'], p['府'], p['日'], p['機'])
               for p in stars if p['日'] == p['月'] and p['巨'] == p['機']]
    if not (anchors == ["未辰子丑卯", "丑戌午未酉"]):
        raise ValueError("位置校验失败，日月与巨机位置")
    if not (all((p['日'] == p['月']) == (p['巨'] == p['機']) for p in stars)):
        raise ValueError("位置校验失败，巨机同宫条件")
    sunmoon = [branches(p['日'], p['月']) for p in stars
               if p['日'] in (3, 4, 5) and p['月'] in (9, 10, 11)]
    if not (sunmoon == ["卯亥", "辰戌", "巳酉"]):
        raise ValueError("位置校验失败，丹墀桂枝")
    if not ([branches(p['日'], p['月']) for p in stars
            if p['日'] in (3, 5) and p['月'] in (9, 11, 1, 7)] == ["卯亥", "巳酉"]):
        raise ValueError("位置校验失败，日月同明")
    flank_sets = [branches(*[m for m in HOURS if any(flanks(m, p[x], p[y]) for p in stars)])
                  for x, y in ('紫府', '日月')]
    if not (flank_sets == ['寅申', '丑未']):
        raise ValueError("位置校验失败，夹命两组")
    if not ([branches(p['日']) for p in stars if p['巨'] == p['日']] == ['寅', '申']):
        raise ValueError("位置校验失败，巨日同宫")
    ju = {branches(p['日'], p['巨']) for p in stars}
    if not ([pair in ju for pair in ('巳亥', '申寅', '寅申')] == [True, False, False]):
        raise ValueError("位置校验失败，巨日异位")
    if not ([p['紫'] for p in stars if p['府'] == 10] == [6]):
        raise ValueError("位置校验失败，天府戌宫")
    pairs = [branches(m, p['紫'], p['府'], p['殺']) for m in (2, 8) for p in stars
             if {p['紫'], p['府']} == {(m + 4) % 12, (m + 8) % 12}]
    if not (pairs == ['寅午戌辰', '寅戌午子', '申子辰戌', '申辰子午']):
        raise ValueError("位置校验失败，紫府朝垣")
    if not (all(row[0] != row[3] for row in pairs)):
        raise ValueError("位置校验失败，七杀与朝垣分读")
    separate = [branches(m, p['紫'], p['府']) for m in (2, 8) for p in stars if p['殺'] == m]
    if not (separate == ['寅申申', '申寅寅']):
        raise ValueError("位置校验失败，七杀坐命")
    four = [branches(p['紫'], p['府'], p['日'], p['月']) for p in stars
            if {p['紫'], p['府']} == {6, 10} and p['日'] in (3, 4) and p['月'] in (9, 11, 1)]
    if not (four == ['午戌卯亥']):
        raise ValueError("位置校验失败，四正同临")
    print(json.dumps(dict(兩傍月及時命昌曲=adjacent, 昌順曲逆=reverse[0], 卯酉時日索引=days(),
                          月及時命空劫與兩種範圍可用年干=limits, 反向兩種範圍可用年干=reversed_limits,
                          命紫府日機=anchors, 丹墀=sunmoon, 夾命=flank_sets,
                          命紫府殺=pairs, 殺坐命時命紫府=separate, 四正紫府日月=four),
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
