"""越南胜严寺 TN213 四幅匿名命图的格位比较。仅需 Python 3，无网络、无项目依赖。"""
import json

BRANCH = "子丑寅卯辰巳午未申酉戌亥"
# TN208 第12幅下图左上起顺时针。i=0…11 是纸格编号，P[i] 是待验坐标。
P = "巳午未申酉戌亥子丑寅卯辰"
KEYS = "紫微 太阳 武曲 天同 廉贞 天府 太阴 贪狼 巨门 天梁 七杀 破军".split()
# 图号、日、局、TN208 第10幅查表的紫微落格、内缘支序的工作读法、
# 同一星名顺序的实见纸格（以 P 代号标注）。不输入图中紫微来推算其余星。
ROWS = (
    (44, 26, 4, "戌", "丑子亥戌酉申未午巳辰卯寅", "戌未午巳寅午未申酉亥子辰"),
    (45, 17, 4, "卯", "未申酉戌亥子丑寅卯辰巳午", "卯子亥戌未丑寅卯辰午未亥"),
    (60, 10, 3, "未", "亥子丑寅卯辰巳午未申酉戌", "未辰卯寅亥酉戌亥子寅卯未"),
    (61, 8, 4, "卯", "亥子丑寅卯辰巳午未申酉戌", "卯子亥戌未丑卯辰巳未申子"),
)
# 第61幅以外可另读月时和命宫。不给姓名、出生年或完整日期。
LIFE = {44: (11, "丑", "亥"), 45: (1, "申", "午"), 60: (10, "酉", "寅")}


def predict(day, n):
    q = (day+n-1)//n
    r = q*n-day
    z = (2 + q - 1 + (r if r % 2 == 0 else -r)) % 12
    f = (4-z) % 12
    return [z+x for x in (0, -3, -4, -5, -8)] + [f+x for x in (0, 1, 2, 3, 5, 6, 10)]


def labels(values):
    return "".join(BRANCH[x % 12] for x in values)


def matches(a, b):
    assert len(a) == len(b)
    return sum(x == y for x, y in zip(a, b))


def main():
    options = [(s, k) for s in (1, -1) for k in range(12)]
    total = {pair: 0 for pair in options}
    scores, life, details = [], [], []
    for page, day, n, table, inner, obs in ROWS:
        assert sorted(inner) == sorted(P) == sorted(BRANCH)
        assert len(set(KEYS)) == len(obs) == 12
        ref = labels(predict(day, n))
        assert ref[0] == table
        b = "".join(inner[P.index(c)] for c in obs)
        delta = [(BRANCH.index(x)-BRANCH.index(y)) % 12 for x, y in zip(obs, ref)]
        local = {}
        for s, k in options:
            new = labels(s * BRANCH.index(c) + k for c in obs)
            local[s, k] = matches(new, ref)
            total[s, k] += local[s, k]
        top = max(local.values())
        scores.append((matches(obs, ref), matches(b, ref)))
        details.append(dict(page=page, day=day, n=n, table=table, inner=inner, paper=obs,
                            inner_stars=b, expected=ref, delta=delta,
                            best=[pair for pair in options if local[pair] == top]))
        # 宫内配对事前不筛选。遍历局日，仅用同格关系，不用方位。
        cross = []
        for i in range(5):
            for j in range(5, 12):
                if obs[i] != obs[j]:
                    continue
                count = sum((v[i] - v[j]) % 12 == 0
                            for n0 in range(2, 7) for d in range(1, 31)
                            for v in [predict(d, n0)])
                cross.append([KEYS[i], KEYS[j], obs[i], count])
        details[-1]['same_cell'] = cross
        assert [pair[3] for pair in cross] == {
            44: [26]*2, 45: [25]*3, 60: [25]*4, 61: [0]*3}[page]
        if page in LIFE:
            month, hour, marked = LIFE[page]
            calc = BRANCH[(2+month-1-BRANCH.index(hour)) % 12]
            edge = inner[P.index(marked)]
            assert calc == marked and calc != edge
            life.append([page, month, hour, marked, edge])
        if page == 61:
            assert delta == [0]*6+[1]*6
            assert obs[:6] == ROWS[1][-1][:6] and ref == ROWS[1][-1]
            # 同格在任何统一的坐标更名下都不变。遍历全部起点和全部局日。
            assert obs[0] == obs[6] and KEYS[6] == "太阴"
            joint_cell = obs[0]
            joint_z = [z for z in range(12) if z == (4-z+1) % 12]
            joint_days = [(d, n0) for n0 in range(2, 7) for d in range(1, 31)
                          if (predict(d, n0)[0]-predict(d, n0)[6]) % 12 == 0]
            assert not joint_z and not joint_days
            # 全盘转动、天府全组移位、仅天府后六星移位分开。
            assert top == 6 and details[-1]["best"] == [(1, 0), (1, 11)]
            shift = lambda seq: labels(BRANCH.index(c)+1 for c in seq)
            assert matches(obs, ref[:5]+shift(ref[5:])) == 11
            assert matches(obs, ref[:6]+shift(ref[6:])) == 12
    assert scores == [(12, 1), (12, 0), (12, 0), (6, 0)]
    rank = sorted(((v, s, k) for (s,k), v in total.items()), reverse=True)
    assert rank[:2] == [(42, 1, 0), (9, -1, 2)] and rank[2][0] < 9
    result = dict(order=KEYS, clockwise=P, rows=details, life_month_hour_paper_inner=life,
                  scores_paper_inner=scores, shared_score_sign_offset=rank,
                  p61_counterexamples=dict(ziwei_taiyin_same_cell=joint_cell,
                                           joint_z=joint_z, joint_days=joint_days,
                                           best_whole_plate=6, shift_f_group=11,
                                           shift_after_f_only=12))
    print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
