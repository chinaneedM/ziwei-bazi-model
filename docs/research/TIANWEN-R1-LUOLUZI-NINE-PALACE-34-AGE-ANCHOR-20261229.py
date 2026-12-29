# -*- coding: utf-8 -*-
"""Finite candidate controls on received passages, not historical or predictive validation."""
from itertools import product


def need(value, message):
    if not value:
        raise ValueError(message)


def wrap(n):
    return (n - 1) % 9 + 1


def age_palace(start, age, stride, offset=0):
    return wrap(start + stride * (age - 1 + offset))


def birth_palace(era, year_index, sex):
    """Later Xieji bianfang shu model only; do not attribute to Li Tong."""
    if sex == 'M':
        return wrap((1, 4, 7)[era] - year_index)
    if sex == 'F':
        return wrap((5, 2, 8)[era] + year_index)
    raise ValueError('sex')


def main():
    # Explicit received examples; same age, same modular displacement.
    cases = [('V5 Jiazi', 1, 34, 5), ('V6 Yichou', 9, 34, 4)]
    for name, p, age, target in cases:
        print(name, p, age, target, 'ordinary forward/reverse:',
              age_palace(p, age, 1), age_palace(p, age, -1),
              'modular displacement:', (target - p) % 9)
    need({(target - p) % 9 for _, p, age, target in cases} == {4}, 'equal displacement')
    need(not any(all(age_palace(p, a, k) == t for _, p, a, t in cases)
                 for k in range(9)), 'no ordinary constant modular stride')
    fits = [(d, e) for d, e in product((-1, 1), range(-2, 3))
            if all(age_palace(p, a, d, e) == t for _, p, a, t in cases)]
    need(fits == [(-1, -1), (1, -2)], 'bounded offset family')
    print('unit stride, offset -2..2:', fits)
    # Conditional held-out reading: the garbled initial pillar is NOT adjudicated.
    # Only if the passage means natal five and age two in middle palace.
    holdout = [x for x in fits if age_palace(5, 2, *x) == 5]
    need(holdout == [(-1, -1)], 'conditional third example')
    print('conditional natal 5 / age 2 / target 5:', holdout)
    # Later text explicitly states starting palace and year direction for both sexes.
    need([birth_palace(0, i, 'M') for i in (0, 1, 5)] == [1, 9, 5], 'later natal anchors')
    for sex in ('M', 'F'):
        d = -1 if sex == 'M' else 1
        for y in range(180):
            era, j = divmod(y, 60)
            need(birth_palace(era, j, sex) == wrap((1 if sex == 'M' else 5) + d * y), '180-year equivalence')
        need(wrap((1 if sex == 'M' else 5) + 180 * d) == birth_palace(0, 0, sex), 'cycle')
    print('later birth-year table: 360/360 continuous-year checks (2 sexes x 180)')
    # Distinguish life-year labels from the civil-year increment applied to birth-palace rule.
    for name, p, age, target in cases:
        j = 0 if p == 1 else 1
        ordinary = birth_palace(0, j + age - 1, 'M')
        shifted = birth_palace(0, j + age - 2, 'M')
        need(ordinary != target and shifted == target, 'conditional year-label comparison')
        print(name, 'year+33:', ordinary, 'year+32:', shifted)
    # The other two 9-palace methods do not use these natal anchors.
    for name, s, d in [('Xuansou male', 3, 1), ('Yaolue prose male', 2, -1), ('Yaolue table candidate male', 8, 1)]:
        result = age_palace(s, 34, d)
        need(not all(result == t for _, p, a, t in cases), 'fixed sex/age cannot distinguish equal age')
        print(name, 'age 34:', result)
    print('PASS; hypotheses and third-example reading remain conditional.')


if __name__ == '__main__':
    main()
