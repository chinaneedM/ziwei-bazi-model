"""Research controls for Gu 7300-10 and the 2015 text. No historic date conversion."""
from datetime import date, datetime, timedelta
from itertools import product
from pathlib import Path
import json
import runpy

STEMS = '甲乙丙丁戊己庚辛壬癸'
ZHI = '子丑寅卯辰巳午未申酉戌亥'
CYCLE = [STEMS[i % 10] + ZHI[i % 12] for i in range(60)]
# Nominal month 7 only. Each first day is a source input, not an ephemeris.
# For the last three rows the third field is the explicit record (ordinal: day).
INPUTS = (
    (1012, '丁卯', {}), (1072, '戊寅', {}), (1132, '己未', {}),
    (1192, '辛未', {}), (1252, '癸未', {}), (1312, '乙未', {}),
    (1372, '丙午', {}), (1432, '丁巳', {7: '癸亥', 8: '甲子'}),
    (1492, '己巳', {7: '乙亥', 8: '丙子'}),
    (1552, '辛巳', {7: '丁亥', 10: '庚寅', 11: '辛卯'}),
)


def check(ok, label):
    if not ok:
        raise ValueError(label)


def hour(day, branch):
    return STEMS[(2 * STEMS.index(day[0]) + branch) % 10] + ZHI[branch]


def calendar():
    root = Path(__file__).resolve().parents[2]
    module = runpy.run_path(str(root / 'src/fortune_training/calendar_foundation/sexagenary.py'))
    for i, pillar in enumerate(CYCLE):
        # A modern test vector verifying the hour function only.
        d = date(2000, 1, 7) + timedelta(days=i)
        check(module['sexagenary_day_pillar'](d) == pillar, 'test vector')
        for h in (5, 11):
            clock = datetime(d.year, d.month, d.day, 2*h)
            check(module['five_rats_hour_pillar'](clock, d) == hour(pillar, h), pillar)
    check({s[0] for s in CYCLE if hour(s, 5) == '己巳'} == set('甲己'), 'inverse hour')
    check([r[0] for r in INPUTS] == list(range(1012, 1553, 60)), 'sample')
    rows = []
    for year, first, refs in INPUTS:
        check(CYCLE[(year-4) % 60] == '壬子', year)
        index = CYCLE.index(first)
        for nth, recorded in refs.items():
            check(CYCLE[(index+nth-1) % 60] == recorded, (year, nth))
        day = CYCLE[(index+7) % 60]
        rows.append((year, first, day, hour(day, 5)))
    check([r[0] for r in rows if r[-1] == '己巳'] == [1012, 1432], 'matching sample')
    check([r[2] for r in rows[-3:]] == ['甲子', '丙子', '戊子'], 'annals')
    return rows


def life(start, month, branch, step, leap_before=0):
    return (start + step*(month - 1 + leap_before - branch)) % 12


def body(ming, month, day, branch):
    return (ming + (-1 if ming % 2 else 1)*(month-1 + day-1 - branch)) % 12


def anchors(t, k):
    answers = [(n, b) for n in range(2, 7) for b in range(12)
               if (b+n-1) % 12 == t and (b-n+1) % 12 == k]
    check(len(answers) == 1, (t, k))
    return answers[0]


def june():
    # L43,45. Only the two observed ranges are used. No emendation of late Water dates.
    dates = {(2, 8): (14, 15), (6, 2): tuple(range(1, 12))}
    output = []
    for t, k in ((9, 7), (7, 9)):
        n, b = anchors(t, k)
        ghost = (k + 10) % 12
        for start in (11, 5):
            outcomes = {life(start, 6, 11, s) for s in (1, -1)}
            check(outcomes == {(start + 6) % 12}, 'direction degeneracy')
            ming = outcomes.pop()
            positions = {d: ZHI[body(ming, 6, d, 11)] for d in dates[n, b]}
            hits = [d for d in positions if positions[d] == ZHI[ghost]]
            check((ghost == ming) == (t == 9 and start == 11), 'life only')
            check(hits == ([] if t == 9 else [5 if start == 11 else 11]), 'body only')
            check(not (ghost == ming and hits), 'both')
            output.append(dict(T=ZHI[t], K=ZHI[k], n=n, point=ZHI[b], ghost=ZHI[ghost],
                               start=ZHI[start], life=ZHI[ming], body_by_day=positions,
                               ghost_in_body=hits))
    for d, signs in product((14, 15), product((-1, 1), repeat=3)):
        check(sum(s*i for s, i in zip(signs, (5, d-1, 11))) % 12 != 0, 'direction stress')
    check({life(a, 6, 11, s, 1) for a in (11, 5) for s in (1, -1)} == {4, 6, 10, 0},
          'extra month')
    check({p[0] for p in CYCLE if hour(p, 11) == '癸亥'} == set('戊癸'), 'water hour')
    check({p[0] for p in CYCLE if hour(p, 11) == '乙亥'} == set('甲己'), 'fire hour')
    return output


def august():
    ming = [life(a, 8, 9, s) for a in (9, 5) for s in (-1, 1)]
    check([ZHI[i] for i in ming] == list('亥未未卯'), 'ordinary month')
    # Phoenix T-5=0. Tianyi K+1. Both anchors always have the same parity.
    candidates = {(5 - 2*(n-1) + 1) % 12 for n in range(2, 7)}
    check(not candidates.intersection(ming) and 0 not in ming, 'literal reading')
    meetings = {ZHI[h]: ZHI[(4+h) % 12] for h in range(12) if (4+h) % 12 == (10-h) % 12}
    check(meetings == {'卯': '未', '酉': '丑'}, 'paired stars')
    return {'life': ''.join(ZHI[m] for m in ming), 'tianyi_geometry': ''.join(ZHI[x] for x in
            sorted(candidates)), 'pool_pavilion': meetings}


def main():
    check(life(5, 7, 5, -1) == 4 and life(5, 7, 5, -1, 1) == 3, 'old diagram')
    check([[m for m in range(1, 13) if life(a, m, 11, -1) == 7] for a in (11, 5)]
          == [[4], [10]], 'unlinked examples')
    check(CYCLE[(CYCLE.index('乙亥') + 46) % 60] == '辛酉', 'age 47')
    print(json.dumps({'month7': calendar(), 'june': june(), 'august': august()},
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
