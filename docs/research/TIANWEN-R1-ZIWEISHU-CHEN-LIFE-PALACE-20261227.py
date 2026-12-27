"""Reproduce conditional tests on one historical chart. No network or writes."""
from datetime import datetime
import importlib
import json
from pathlib import Path
import sys
from types import ModuleType

ROOT = Path(__file__).resolve().parents[2]
Z = "子丑寅卯辰巳午未申酉戌亥"
# Near-centre sector -> outer branch and number. Do not auto-fill faint sectors.
OBS = {"子": ("未", 6), "辰": ("卯", 2), "巳": ("寅", 1), "午": ("丑", 12),
       "未": ("子", 11), "申": ("亥", 10), "酉": ("戌", 9), "戌": ("酉", 8),
       "亥": ("申", 7)}
# NLK summary: Xun, Zhen. The last list expands *headings* in the 2015 transcription.
XUN = "太極 天驛 大常 天雷 鳳凰 天暴 天庫 天醫 嚴蛇 白衣 天相 進神 暗金 五鬼".split()
ZHEN = "大極 天醫 大常 白衣 天庫 嚴蛇 鳳凰 天相 天暴 進神 五鬼 天雷 暗金 天驛".split()
HEADINGS = "太極 天宜 太常 白衣 天庫 鳳皇 天相 喧蛇 天暴 五鬼 進神 天雷 暗金 天驛".split()


def check(ok, label):
    if not ok:
        raise ValueError(label)


def locate(labels):
    """Compete 12 starting sectors x 2 directions. Numerals only."""
    return [(Z[h], sign) for h in range(12) for sign in (-1, 1)
            if all(Z[(h+sign*(month-1)) % 12] == sector
                   for sector, (_, month) in labels.items())]


def named_anchors(start, n):
    return (start+n-1) % 12, (start-n+1) % 12


def invert(t, k):
    """Assumptions: labelled anchors, both counts inclusive, 2..6 only."""
    distance = (t-k) % 12
    if distance not in (2, 4, 6, 8, 10):
        return None
    n = distance//2 + 1
    return Z[(t-n+1) % 12], n


def placement_control():
    anchor_sets = {named_anchors(b, n): (Z[b], n)
                   for b in range(12) for n in range(2, 7)}
    check(len(anchor_sets) == 60, "ordered pair injectivity")
    for t in range(12):
        for k in range(12):
            check(invert(t, k) == anchor_sets.get((t, k)), (t, k))
    check(invert(5, 1) == ('卯', 3) and invert(1, 5) == ('酉', 5), 'labels')
    check(locate(OBS) == [('巳', -1)], 'dial')
    check(all(b == Z[(m+1) % 12] for b, m in OBS.values()), 'month labels')
    check(all(locate({k:v for k,v in OBS.items() if k != omit}) == [('巳', -1)]
              for omit in OBS), 'leave one out')
    # Choose direction from the dial, not from the sex or 命宮 labels.
    hour = Z.index('巳')
    seven = {(hour + sign*6) % 12 for sign in (-1, 1)}
    check(seven == {11}, "the seventh month alone cannot tell the direction")
    paths = {}
    for sign in (-1, 1):
        start = (hour+sign*6) % 12
        paths[str(sign)] = ''.join(Z[(start-sign*i) % 12] for i in range(hour+1))
    check(paths == {'-1': '亥子丑寅卯辰', '1': '亥戌酉申未午'}, 'opposite return')
    check(Z[(hour-7+hour) % 12] == '卯', 'one more counted month')
    # Positions following 太極 from its own verse, no claim of a complete image.
    check([Z[(5-i) % 12] for i in (0, 1, 3, 4, 5, 8)] == list('巳辰寅丑子酉'), 'offsets')
    # For a Si-hour example, fixed Si and variable birth-hour origins coincide.
    # Keep the hour polarity fixed, then use a different hour as a discriminator.
    check([(h, (h-6+h) % 12, (5-6+h) % 12) for h in (5,7)] ==
          [(5,4,4), (7,8,6)], 'one chart cannot choose an origin rule')
    return dict(sectors=len(OBS), fits=locate(OBS), seventh_month_paths=paths,
                ordered_anchor_pairs=len(anchor_sets), inverse=invert(5, 1),
                if_reversed=invert(1, 5))


def compare(record, seq, aliases):
    labels = [aliases.get(c, c) for c in seq]
    check(len(set(labels)) == len(set(record)) == len(labels) == len(record) == 14, 'collision')
    p = [record.index(c)+1 if c in record else None for c in labels]
    return dict(members=len(set(labels) & set(record)),
                same_slots=[i for i, n in enumerate(p, 1) if i == n], positions=p)


def order_control():
    tests = [compare(XUN, ZHEN, {}), compare(XUN, ZHEN, {'大極':'太極'}),
             compare(ZHEN, HEADINGS, {}),
             compare(ZHEN, HEADINGS, dict(zip('太極 天宜 太常 鳳皇 喧蛇'.split(),
                                              '大極 天醫 大常 鳳凰 嚴蛇'.split())))]
    check([(r['members'], len(r['same_slots'])) for r in tests] ==
          [(13, 2), (14, 3), (9, 6), (14, 9)], 'member versus order')
    check(tests[-1]['positions'] == [1,2,3,4,5,7,8,6,9,11,10,12,13,14], 'order')
    return tests


def decade_rows(life, sex, n):
    direction = sex * (-1 if life % 2 else 1)
    return [(Z[(life + direction*i) % 12], n + 10*i) for i in range(12)]


def hour_control():
    """Same non-intercalary month, gender and 子 branch. No calendar conversion."""
    # Only the 3 explicit worked cases, using the received date table.
    cases = {}
    for day, pillar, n, b in [(7,'丙子',2,'辰'), (8,'丙子',2,'巳'), (7,'甲子',4,'寅')]:
        t, k = named_anchors(Z.index(b), n)
        cases[pillar+str(day)] = [n, b, Z[t], Z[k]]
    check(list(cases.values()) == [[2,'辰','巳','卯'],[2,'巳','午','辰'],[4,'寅','巳','亥']],
          'conditional examples')
    check(decade_rows(7, 1, 6)[:3] == [('未', 6), ('午', 16), ('巳', 26)],
          'received example: male, 未, six')
    # 子 is branch zero. With that branch, old 命 is independent of the day.
    for m in range(12):
        for sex in (-1, 1):
            def aligned(d):
                life = (sex*m) % 12
                limits = decade_rows(life, sex, cases['丙子'+str(d)][0])
                return life, limits, (4+m+d-1) % 12, (10-m-d+1) % 12
            a, b = aligned(7), aligned(8)
            check(a[:2] == b[:2] and [(y-x) % 12 for x,y in zip(a[2:], b[2:])] == [1, 11],
                  'mixed shifts')
    return cases


def modern_control():
    # Load the real chart modules in an isolated package. No external ephemeris
    # is needed for an already supplied lunar month/day and hour branch.
    name = '_tianwen_chart_comparison'
    package = ModuleType(name)
    package.__path__ = [str(ROOT / 'src/fortune_training/ziwei_chart')]
    sys.modules[name] = package
    try:
        natal = importlib.import_module(name + '.natal')
        main = importlib.import_module(name + '.main_stars').MainStarGenerator
        # 1972 supplies a Ren-Zi cycle label only. The clock only supplies Si.
        value = natal.NatalStructureInput(1972, 7, 8, False, 30, datetime(1972,1,1,10), 'CURRENT_MONTH')
        result = natal.NatalStructureGenerator().generate(value)
        check(result.ziwei_birth_year_stem+result.ziwei_birth_year_branch == '壬子'
              and result.birth_hour_branch.branch == '巳', 'proxy roles')
        z = main.ziwei_anchor(8, result.bureau.number)
        row = [result.life_address.branch, result.bureau.life_palace_ganzhi,
               result.bureau.number, Z[z], Z[main.tianfu_anchor(z)]]
        check(row == ['卯','癸卯',4,'卯','丑'], 'current functions')
        return row
    finally:
        for module in list(sys.modules):
            if module == name or module.startswith(name+'.'):
                del sys.modules[module]


if __name__ == '__main__':
    sys.dont_write_bytecode = True
    print(json.dumps(dict(dial=placement_control(), order=order_control(), late_zi=hour_control(),
                          modern=modern_control()), ensure_ascii=False))
