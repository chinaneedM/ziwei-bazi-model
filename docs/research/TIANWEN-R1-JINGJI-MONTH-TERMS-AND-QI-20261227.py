"""《五行精纪》卷十二、三十三的条件复算。校读、输入和限制见同名文章。"""
import json
from fractions import Fraction as F
from math import floor

G, Z = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
CYCLE = tuple(G[i % 10] + Z[i % 12] for i in range(60))
JIAN = "建除满平定执破危成收开闭"
SONG = "建执开平收满危建破闭定收"  # 正月为建，二月至十二月按歌
SHI = [JIAN.index(c) for c in SONG]


def check(got, expected):
    if got != expected:
        raise ValueError(f"实得 {got!r}，预期 {expected!r}")


def time_pair(day, branch):
    i = Z.index(branch)
    return G[(2 * G.index(day[0]) + i) % 10] + branch


def pairs():
    # 月、日和时均出自例句。十月以同一庚寅日贯读，另反求其可行性。
    examples = {
        "六月": {"丙申": ["庚寅"], "庚寅": ["甲申"]},
        "七月": {"壬辰": ["辛亥"], "辛巳": ["癸巳"], "丙午": ["丙申"],
               "丙子": ["丙申", "癸巳"], "甲申": ["乙亥"]},
        "十月": {"庚寅": "己卯 丁亥 甲申 乙酉 癸未 戊寅".split()},
        "十一月": {"辛丑": ["癸巳"], "壬申": ["辛亥"]},
    }
    rows = []
    for month, days in examples.items():
        for d, hours in days.items():
            check(d in CYCLE, True)
            for h in hours:
                check(time_pair(d, h[1]), h)
                rows.append((month, d, h))
    check((len(rows), len({r[1:] for r in rows})), (16, 15))
    hs = examples["十月"]["庚寅"]
    options = [d for d in CYCLE if all(time_pair(d, h[1]) == h for h in hs)]
    stems = [g for g in G if any(d[0] == g for d in options)]
    filtered = [d for d in options if d[1] == "寅"]
    check((len(options), stems, filtered), (12, ["乙", "庚"], ["庚寅"]))
    for h in hs:
        check([d for d in CYCLE if time_pair(d, h[1]) == h], options)
    # 韩本另有甲申时异文，独立检验，不消去矛盾。
    counter = {day: time_pair(day, "申") for day in ("丙子", "壬子")}
    check(counter, {"丙子": "丙申", "壬子": "戊申"})
    check("甲申" in counter.values(), False)
    valid = [d for d in CYCLE if d[1] == "子" and time_pair(d, "申") == "甲申"]
    check(valid, ["庚子"])
    return {"例": rows, "异组合数": 15, "十月合时序日数": len(options),
            "可取日干": stems, "再限寅日": filtered, "异文申时应配": counter,
            "子日配甲申时可取": valid}


def month_pillar(year, m):
    # 仅测试年干起月，m 从正月起。以丙寅为甲年首月。
    return CYCLE[(12 * G.index(year[0]) + m + 1) % 60]


def luck():
    hours = (29 - 24) * 12 + Z.index("申") - Z.index("巳")
    check(hours, 63)
    months = F(hours, 36) * 12
    check((months, months * 30), (21, 630))
    rows = {}
    for m in [10, 12]:
        birth = month_pillar("甲子", m)
        rows[m] = [birth, CYCLE[(CYCLE.index(birth) + 1) % 60]]
    check(rows, {10: ["乙亥", "丙子"], 12: ["丁丑", "戊寅"]})
    return {"实过时数": hours, "折月": int(months), "折日": int(months * 30),
            "起算月与下一柱": rows}


def shifts(step, phase):
    return [floor(k * step + phase) % 12 for k in range(12)]


def marks(step, per_day):
    # 各时内以一刻为起点，加足间隔后截尾，不处理日内刻号编排。
    unit = F(per_day, 12)
    start = 1 / unit
    result = []
    for delta in (step, step / 2):
        ticks, residue = divmod(start + delta, 1)
        result.append([Z[(Z.index("寅") + ticks) % 12], residue * unit])
    return result


def poem(s):
    check(SHI, [0, 5, 10, 3, 9, 2, 7, 0, 6, 11, 4, 9])
    check(Z[(Z.index("申") + SHI[1]) % 12], "丑")
    check((CYCLE[30], Z[2 + 5], Z[2 + 2]), ("甲午", "未", "辰"))
    # 限定 5 <= 每月增时 < 6，各月的取整值必须在 [5k,6k]，其间至多一个同余数。
    unwrapped = []
    for k, obj in enumerate(SHI):
        values = [i for i in range(5 * k, 6 * k + 1) if i % 12 == obj]
        check(len(values), 1)
        unwrapped.append(values[0])
    slope = [max(F(n, k) for k, n in enumerate(unwrapped) if k),
             min(F(n + 1, k) for k, n in enumerate(unwrapped) if k)]
    check(slope, [F(21, 4), F(58, 11)])
    check(shifts(slope[0], 0), SHI)
    check(shifts(floor(slope[0]), 0)[4], 8)
    check(shifts(slope[1], 0) == SHI, False)
    phase = [max(n - k * s for k, n in enumerate(unwrapped)),
             min(n + 1 - k * s for k, n in enumerate(unwrapped))]
    check(phase, [F(22, 505), F(269, 1010)])
    check(shifts(s, phase[0]), SHI)
    check(shifts(s, phase[1]) == SHI, False)
    missed = [k + 1 for k, v in enumerate(shifts(s, 0)) if v != SHI[k]]
    check(missed, [5, 9])
    tests = {}
    for step, count, expected in [(F(21, 4), 96, [3, 6]),
                                  (F(21, 4), 100, [3, 6]),
                                  (s, 96, [2, 5]), (s, 100, [3, 6])]:
        rows = marks(step, count)
        check([z for z, _ in rows], ["未", "辰"])
        check([floor(v) for _, v in rows], expected)
        check(shifts(step, F(12, count)), SHI)
        tests[f"{step} × {count}"] = rows
    return {"歌位": SHI, "展开": unwrapped, "零相位步长半开区间": slope,
            "仪天步长下相位半开区间": phase, "仪天零相位不合月份": missed,
            "惊蛰雨水支与未截尾刻值": tests}


def control():
    # 沿用景德四年复算中的常气、乙未日首和历内余分。十二等分只作数值检验。
    step = F((2207 * 36 + 3) * 24, 10100 * 36)
    alt = F((3207 * 36 + 3) * 24, 10100 * 36)
    check((step, alt), (F(5297, 1010), F(7697, 1010)))
    check([floor(alt), floor(alt) + 1], [7, 8])
    winter = F(716503 * 3688970, 10100)
    check(divmod(winter * 10100, 10100), (261698819, 10))
    qi = F(15) + step / 24
    spring = winter + 3 * qi
    autumn = winter + 15 * qi
    check((autumn - 261699031 - 16) * 10100, F(2816) + F(9, 36))
    n = floor((spring % 1) * 12)
    phase = (spring * 12) % 1
    check((n, phase), (7, F(355, 404)))
    rule = [(n + shift) % 12 for shift in SHI]
    direct = [floor((spring + 2 * k * qi) * 12) % 12 for k in range(12)]
    check(direct, [(n + d) % 12 for d in shifts(step, phase)])
    agree = [k + 1 for k in range(12) if rule[k] == direct[k]]
    check(agree, [1, 5, 9])
    check([(a - b) % 12 for a, b in zip(direct, rule)], [0, 1, 1, 1] * 3)
    check((rule[6], direct[6]), (2, 3))
    check(autumn < 261699031 + 20, True)
    return {"两种步长": [step, alt], "立春格内余": phase, "歌推格": rule,
            "常气格": direct, "同格月份": agree, "节候": poem(step)}


if __name__ == "__main__":
    print(json.dumps({"日时": pairs(), "起运": luck(), "历算对照": control()},
                     ensure_ascii=False, sort_keys=True, default=str))
