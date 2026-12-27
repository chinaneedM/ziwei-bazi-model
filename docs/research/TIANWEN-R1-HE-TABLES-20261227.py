"""Compare two ordered lists in their textual roles. No predictive decisions."""
from datetime import date, datetime, timedelta
from pathlib import Path
import json
import runpy

ROOT = Path(__file__).resolve().parents[2]
STEMS, ZHI = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
DAYS = [STEMS[i % 10] + ZHI[i % 12] for i in range(60)]

# DJVU 30–31, Wenyuange volume 809. Parenthetical comments excluded.
LI = """
甲子己丑 甲寅己亥 甲辰己酉 甲午己未 甲申己巳 甲戌己卯
丙子辛丑 丙寅辛亥 丙辰辛酉 丙午辛未 丙申辛巳 丙戌辛卯
戊子癸丑 戊寅癸亥 戊辰癸酉 戊午癸未 戊申癸巳 戊戌癸卯
庚子乙丑 庚寅乙亥 庚辰乙酉 庚午乙未 庚申乙巳 庚戌乙卯
壬子丁丑 壬寅丁亥 壬辰丁酉 壬午丁未 壬申丁巳 壬戌丁卯
""".split()

# Wuxing Jingji 4, Zhenghua. Nominal Ganzhi normalized for comparison only.
JING = """
丙寅辛卯 丙辰辛卯 庚申乙酉 庚戌乙酉 己亥甲子 己丑甲子
癸巳戊午 癸未戊午 戊子癸丑 戊寅癸丑 己酉甲戌 己亥甲戌
乙巳庚辰 乙卯庚辰 壬午丁未 壬申丁未
""".split()


def check(condition, label):
    if not condition:
        raise ValueError(label)


def reverse(pair):
    return pair[2:] + pair[:2]


def double_pair(pair):
    a, i, b, j = pair
    return ((STEMS.index(b) - STEMS.index(a)) % 10 == 5
            and (ZHI.index(i) + ZHI.index(j)) % 12 == 1)


def adjacent(pair):
    return (ZHI.index(pair[3]) - ZHI.index(pair[1])) % 12 in (1, 11)


def hour_pairs():
    """Compare the explicit day-stem primitive to arithmetic, no late-Zi policy."""
    impl = runpy.run_path(str(ROOT / 'src/fortune_training/calendar_foundation/sexagenary.py'))
    pairs = set()
    for i, day in enumerate(DAYS):
        when = date(2000, 1, 7) + timedelta(days=i)
        check(impl['sexagenary_day_pillar'](when) == day, 'day anchor')
        for j, branch in enumerate(ZHI):
            clock = datetime(when.year, when.month, when.day, 2*j)
            result = impl['five_rats_hour_pillar'](clock, when)
            check(result == STEMS[(2*i+j) % 10] + branch, (day, result))
            pairs.add(day + result)
    return pairs


def month_for_branch(year_stem, month_branch):
    # Ordinary Five Tigers arithmetic only. No solar-term or Gregorian dating.
    month_offset = (ZHI.index(month_branch) - 2) % 12
    s = (2 * STEMS.index(year_stem) + 2 + month_offset) % 10
    return STEMS[s] + month_branch


def opposite(pair):
    return ZHI[(ZHI.index(pair[-1]) + 6) % 12]


def compare():
    check(len(set(LI)) == len(LI) == 30 and len(set(JING)) == len(JING) == 16, 'list size')
    check(all(p[:2] in DAYS and p[2:] in DAYS for p in LI + JING), 'invalid pillar')
    check(LI[27] == '壬午丁未' and LI[18] == '庚子乙丑', 'comment position')
    check(set(LI) == {a+b for a in DAYS[::2] for b in DAYS if double_pair(a+b)}, 'table')
    pairs = hour_pairs()
    check(len(pairs) == 720 and set(JING) <= pairs, 'day–hour comparison')
    check(all(adjacent(p) for p in JING), 'adjacency in Zhenghua')
    direct = [p for p in JING if p in LI]
    inverse = [p for p in JING if reverse(p) in LI]
    check(direct == ['戊子癸丑', '壬午丁未'], 'same direction')
    check(inverse == ['己丑甲子', '癸未戊午'], 'reverse direction')
    valid = [p for p in LI if p in pairs]
    other = [p for p in LI if reverse(p) in pairs]
    check(len(valid) == len(other) == 6 and set(valid) & set(other) == {'庚辰乙酉'}, 'orientation')
    check(len(set(valid) | set(other)) == 11, 'distinct table rows')
    constrained = {p for p in pairs if adjacent(p) and double_pair(p)}
    check(constrained == set(direct + inverse), 'constrained intersection')
    check(sum(map(double_pair, pairs)) == 12, 'remove adjacency')
    check(month_for_branch('甲','丑') == '丁丑' and '丙戌辛卯' in pairs, 'four pillars?')
    check(month_for_branch('庚','亥') == '丁亥', 'K3-437, vol. 22: month')
    check([p for p in ('庚辰乙酉','乙酉庚辰') if p in pairs and opposite(p) == '卯']
          == ['庚辰乙酉'], 'K3-437, vol. 22: opposition')
    return dict(both_directions=sorted(set(valid) & set(other)), same=direct, reversed_in_li=inverse, li_day_hour=valid,
                li_valid_after_reversal=[reverse(p) for p in other],
                double_and_adjacent_day_hour=sorted(constrained))


if __name__ == '__main__':
    print(json.dumps(compare(), ensure_ascii=False, indent=2))
