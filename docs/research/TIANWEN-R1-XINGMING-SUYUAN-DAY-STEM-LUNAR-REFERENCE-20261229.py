# -*- coding: utf-8 -*-
"""Finite reference-control models for the historical comparison only.
No predictive, medical, mortality or production chart rule.
"""
STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
ELEMENTS = '木火土金水'
PILLARS = tuple(STEMS[i % 10] + BRANCHES[i % 12] for i in range(60))
NATIVE = dict(zip(STEMS, '木木火火土土金金水水'))
NOMINAL_TRANSFORM = dict(zip(STEMS, '土金水木火土金水木火'))
RELATIONS = (('比肩', '劫财'), ('食神', '伤官'), ('偏财', '正财'),
             ('七杀', '正官'), ('偏印', '正印'))


def need(ok, why):
    if not ok:
        raise ValueError(why)


def direct(day, other):
    a, b = STEMS.index(day), STEMS.index(other)
    delta = (a // 2 * -1 + b // 2) % 5
    return RELATIONS[delta][int(a % 2 != b % 2)]


def main():
    need(len(PILLARS) == len(set(PILLARS)) == 60, 'legal pillars')
    pairs = [(d, x, direct(d, x)) for d in '丙丁甲乙' for x in '庚辛']
    expected = ['偏财', '正财', '正财', '偏财', '七杀', '正官', '正官', '七杀']
    need([r for _, _, r in pairs] == expected, 'direct element/ten-god comparison')
    print('Day-stem reference, ordinary modern visible-stem model:')
    for d, x, rel in pairs:
        print(d, x, rel)
    wealth = sum(r in ('正财', '偏财') for _, _, r in pairs)
    officer = sum(r in ('正官', '七杀') for _, _, r in pairs)
    need((wealth, officer) == (4, 4), 'relation classes')
    print('wealth', wealth, 'officer/killer', officer)
    # The received historical phrase explicitly gives a single Jia day case.
    # The following extension is only the standard nominal five-pair map,
    # not ten independently observed lunar assignments or actual transformation.
    need(NATIVE['甲'] == '木' and NOMINAL_TRANSFORM['甲'] == '土', 'explicit contrast')
    same = [s for s in STEMS if NATIVE[s] == NOMINAL_TRANSFORM[s]]
    need(same == ['己', '庚'], 'conditional map equality')
    identical_days = [p for p in PILLARS if NATIVE[p[0]] == NOMINAL_TRANSFORM[p[0]]]
    need(len(identical_days) == 12, 'conditional day labels')
    print('Conditional ordinary element vs nominal five-pair transform:')
    for s in STEMS:
        print(s, NATIVE[s], NOMINAL_TRANSFORM[s])
    print('same stems', ''.join(same), 'same day labels', len(identical_days),
          'different day labels', 60 - len(identical_days))
    print('PASS: finite reference distinction, not a historical complete table or efficacy test.')


if __name__ == '__main__':
    main()
