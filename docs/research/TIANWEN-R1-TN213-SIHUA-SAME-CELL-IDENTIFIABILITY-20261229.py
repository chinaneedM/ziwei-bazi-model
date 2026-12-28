"""Candidate reading control; coordinates are paper slots, not branch names."""
from itertools import permutations

def compatible(stars, labels, observed):
    return [dict(zip(labels, p)) for p in permutations(stars)
            if all(stars[p[i]] == observed[label]
                   for i, label in enumerate(labels))]

# Xin, TN213 p45: Sun and Wenqu share the same bottom-row cell.
# Xin, TN213 p59: Sun and Wenqu occupy distinct cells.
labels = ('quan', 'ke')
a = compatible({'sun': 'B3', 'wenqu': 'B3'}, labels,
               {'quan': 'B3', 'ke': 'B3'})
b = compatible({'sun': 'T1', 'wenqu': 'L2'}, labels,
               {'quan': 'T1', 'ke': 'L2'})
if len(a) != 2 or b != [{'quan': 'sun', 'ke': 'wenqu'}] or [x for x in a if x in b] != b:
    raise ValueError('Xin controls')
# Geng p40: conditional on the doubtful ji glyph being in T4.
# Tong and Yin share T2; either order gives ji at T2, not T4.
if compatible({'tong': 'T2', 'yin': 'T2'}, ('ke', 'ji'),
              {'ke': 'T2', 'ji': 'T4'}):
    raise ValueError('Geng counterfactual')
print('p45 permutations=2; p59 permutations=1; intersection=1')
print('p40 conditional same-palace Tong/Yin swap cannot explain T4 ji')
