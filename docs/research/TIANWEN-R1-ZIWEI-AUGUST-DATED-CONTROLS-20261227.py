"""Paired controls on assigned You hours. Neither a birth record nor calendar conversion."""
from datetime import date, datetime, timedelta
from pathlib import Path
from types import ModuleType
import importlib
import json
import runpy
import sys

ROOT = Path(__file__).resolve().parents[2]
G, B = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
C = [G[i % 10] + B[i % 12] for i in range(60)]
# X L39–47. The ambiguous late entries in water are not needed.
X_DAYS = {(4, 2): range(1, 8), (3, 4): range(9, 12), (2, 3): (4, 5)}
HOUR_BUREAU = dict(zip('乙丁己辛癸', (2, 6, 5, 3, 4)))  # You only
# Q L1345–1467, upper-left cell read in vertical pairs.
SI = {2: [8, 9], 3: [4, 12, 14], 4: [6, 16, 19, 25], 5: [8, 20, 24], 6: [10, 24, 29]}
# (first of month, observed days). Sejong 5, 9, 14, 30. All ordinary eighth months.
OBS = {1423: ('己酉', {6: '甲寅', 10: '戊午'}), 1427: ('丙辰', {4: '己未'}),
       1432: ('丁亥', {4: '庚寅'}), 1448: ('甲寅', {6: '己未', 10: '癸亥'})}


def require(condition, label):
    if not condition:
        raise ValueError(label)


def full_life(month, h):
    return B[(month + 1 - h) % 12] + B[(month + 1 + h) % 12]


def x_life(month, h):
    # male then female, applying the two steps of X L26, ordinary months
    sign = -1 if h % 2 else 1
    return ''.join(B[(h + s * (month - 1 - h)) % 12] for s in (sign, -sign))


def inverse(phoenix, second, offset):
    return [(n, b) for n in range(2, 7) for b in range(12)
            if (b + n - 1 - 5) % 12 == phoenix and (b - n + 1 + offset) % 12 == second]


def you_hour(pillar):
    return G[(2 * G.index(pillar[0]) + 9) % 10] + '酉'


def check_rules(main):
    require([full_life(1, i) for i in range(3)] == ['寅寅', '丑卯', '子辰'], 'Q examples')
    require((x_life(8, 9), full_life(8, 9)) == ('亥未', '子午'), 'August')
    require((x_life(6, 11), full_life(6, 11)) == ('巳巳', '申午'), 'June')
    require({B[(k + 10) % 12] for k in (7, 9)}.isdisjoint('申午'), 'ghost')
    meets = {B[h]: B[(h + 4) % 12] for h in range(12) if (h + 4) % 12 == (10 - h) % 12}
    require(meets == {'卯': '未', '酉': '丑'}, 'Chang/Qu')
    note = [(m, B[h]) for m in range(1, 13) for h in range(12)
            if meets.get(B[h]) == '未' and full_life(m, h)[0] == '丑']
    require(note == [(3, '卯')] and full_life(3, 3) == '丑未', 'Q note')
    require(inverse(0, 0, 1) == [(4, 2)] and inverse(1, 4, 2) == [(3, 4)], 'X inverse')
    for n, days in SI.items():
        actual = [d for d in range(1, 31) if main.ziwei_anchor(d, n) == 5]
        require(actual == days, (n, actual, days))
    common = [(n, d) for n, days in SI.items() for d in days if d in X_DAYS[4, 2]]
    require(common == [(3, 4), (4, 6)], 'Si intersection')
    for z in range(12):
        require((main.tianfu_anchor(z) + z) % 12 == 4, 'Q reflection')
    require((main.tianfu_anchor(6) + 2) % 12 == 0, 'Tanlang must be Zi')
    hour_inputs = {h: ''.join(g for g in G if you_hour(g) == h) for h in ('癸酉', '辛酉')}
    require(hour_inputs == {'癸酉': '甲己', '辛酉': '戊癸'}, 'hour stems')
    cal = runpy.run_path(str(ROOT / 'src/fortune_training/calendar_foundation/sexagenary.py'))
    for i, pillar in enumerate(C):
        d = date(2000, 1, 7) + timedelta(days=i)
        require(cal['five_rats_hour_pillar'](datetime(d.year, d.month, d.day, 18), d)
                == you_hour(pillar), 'modern hour control')
    return dict(si_days=SI, intersections=common, hour_inputs=hour_inputs,
                chang_qu=meets, note=note, june_q=full_life(6, 11), june_x=x_life(6, 11))


def run(natal, main):
    checks = check_rules(main)

    def structure(year, day):
        # Proxy year pins the cyclical label only. 18:00 selects You, not an observed time.
        y = 1984 + (year - 4) % 60
        v = natal.NatalStructureInput(y, 8, day, False, 30, datetime(y, 1, 1, 18), 'CURRENT_MONTH')
        r = natal.NatalStructureGenerator().generate(v)
        require(r.ziwei_birth_year_stem + r.ziwei_birth_year_branch == C[(year - 4) % 60], 'label')
        require(r.birth_hour_branch.branch == '酉', 'You')
        require(r.life_address.branch + r.body_address.branch == full_life(8, 9), 'positions')
        return r.bureau.life_palace_ganzhi, r.bureau.number

    for i in range(60):
        require(structure(1984 + i, 4) == [('丙子', 2), ('戊子', 6), ('庚子', 5),
                                           ('壬子', 3), ('甲子', 4)][i % 5], 'bureau map')
    rows = []
    for year, (first, days) in OBS.items():
        for d, day in days.items():
            require(C[(C.index(first) + d - 1) % 60] == day, 'annals')
            h = you_hour(day)
            n = HOUR_BUREAU[h[0]]
            b, = [p for (num, p), span in X_DAYS.items() if num == n and d in span]
            t, k = (b + n - 1) % 12, (b - n + 1) % 12
            x = ''.join(B[i % 12] for i in (t, k, t - 5, k + 1, k + 2))
            life, num = structure(year, d)
            locations = {s.display_name: s.address.branch for s in main().generate(d, num)}
            q = ''.join(locations[s] for s in ['紫微', '天府', '天同', '太阴', '贪狼'])
            if d == 10:
                require((x, q) == ('午寅丑卯辰', '午戌丑亥子'), 'adjacent verse')
            else:
                require(q == '巳亥子子丑', 'Q Zi pair')
                require(x == ('辰寅亥卯辰' if year == 1432 else q), 'X positive / negative')
            rows.append(dict(year=year, year_label=C[(year-4) % 60], first=first, day=d,
                             observed=day, assigned_hour=h, X=[n, B[b], x], Q=[life, num, q]))
    require(len(rows) == 6, 'sample size')
    return dict(controls=checks, observations=rows)


if __name__ == '__main__':
    sys.dont_write_bytecode = True
    name = '_tianwen_august_research'
    pkg = ModuleType(name)
    pkg.__path__ = [str(ROOT / 'src/fortune_training/ziwei_chart')]
    sys.modules[name] = pkg
    try:
        print(json.dumps(run(importlib.import_module(name + '.natal'),
                             importlib.import_module(name + '.main_stars').MainStarGenerator),
                         ensure_ascii=False))
    finally:
        for key in list(sys.modules):
            if key == name or key.startswith(name + '.'):
                del sys.modules[key]
