#!/usr/bin/env python3
"""TN213 p44, p45, p59, p40: conditional cell readings, not star-placement rules."""
from itertools import permutations

LABELS = ('lu', 'quan', 'ke', 'ji')
P44_STARS = {'liang': 'B4', 'zi': 'R2', 'fu': 'T2', 'wu': 'T2', 'zuofu': 'B1'}
P44_LABELS = dict(zip(LABELS, ('B4', 'R2', 'T2', 'T2')))


def compatible(stars, observed, mapping):
    return all(stars[mapping[label]] == cell for label, cell in observed.items())


def assignments(stars, observed):
    labels = tuple(observed)
    return [dict(zip(labels, s)) for s in permutations(stars, len(labels))
            if compatible(stars, observed, dict(zip(labels, s)))]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def run():
    fu = dict(zip(LABELS, ('liang', 'zi', 'fu', 'wu')))
    zuofu = dict(zip(LABELS, ('liang', 'zi', 'zuofu', 'wu')))
    got = assignments(P44_STARS, P44_LABELS)
    require(compatible(P44_STARS, P44_LABELS, fu), 'p44 Tianfu candidate')
    require(not compatible(P44_STARS, P44_LABELS, zuofu), 'p44 Zuofu rival')
    require(len(got) == 2 and {m['ke'] for m in got} == {'fu', 'wu'}, 'p44 same-cell ambiguity')
    # Counterfactuals: lost or misread glyph / equal-cell observation.
    no_ke = {k:v for k,v in P44_LABELS.items() if k != 'ke'}
    require(compatible(P44_STARS, no_ke, zuofu), 'without Ke observation left-auxiliary is not excluded')
    both = dict(P44_STARS, zuofu='T2')
    require(compatible(both, P44_LABELS, zuofu), 'equal-cell counterfactual cannot discriminate')
    wrong = dict(P44_LABELS, ke='B1')
    require(compatible(P44_STARS, wrong, zuofu) and not compatible(P44_STARS, wrong, fu), 'reversed Ke reading')
    # Geng p40: possible Ke/Ji marks read in different cells, both named stars share T2.
    geng = {'tong':'T2', 'yin':'T2'}
    require(len(assignments(geng, {'ke':'T2'})) == 2, 'Geng Ke only')
    require(len(assignments(geng, {'ke':'T2','ji':'T4'})) == 0, 'Geng tentative off-cell Ji')
    # Prior Xin control: p45 same cell; p59 separated.
    require(len(assignments({'sun':'B3','wenqu':'B3'}, {'quan':'B3','ke':'B3'})) == 2, 'p45')
    require(len(assignments({'sun':'T1','wenqu':'L2'}, {'quan':'T1','ke':'L2'})) == 1, 'p59')
    print('PASS p44: named Tianfu=4/4; Zuofu=3/4; unrestricted local maps=2')
    print('PASS counterfactuals: missing Ke, same cell, switched reading')
    print('PASS p40 conditional anomaly; p45/p59 prior controls')


if __name__ == '__main__':
    run()
