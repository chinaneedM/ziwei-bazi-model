"""Test the age readings without assigning a historical birth year. Python 3.10+."""
import json
import sys
from itertools import product
from pathlib import Path


def symbolic(n):
    years, rest = divmod(n * 10, 360)
    return (years, *divmod(rest, 30))


def calendar(leap):
    # Synthetic labels only. Birth in ordinary month 12 of year 1.
    result = [(1, 12, False)]
    for year, month in product((2, 3), range(1, 13)):
        result.append((year, month, False))
        if leap == (year, month):
            result.append((year, month, True))
    return result


def endpoints():
    # Reachable pairs of month indices and days at +600 and +630.
    # Keep the first answer in the state so both days use one calendar.
    live = {(23, None)}  # day 24, zero-based
    done = set()
    for month in range(23):
        nxt = set()
        for offset, early in live:
            for size in (29, 30):
                if early is None and offset + 600 < size:
                    early_day = (month, offset + 601)
                else:
                    early_day = early
                if offset + 630 < size:
                    assert early_day and 0 <= offset + 630
                    done.add((early_day, (month, offset + 631)))
                else:
                    nxt.add((offset - size, early_day))
        live = nxt
    assert not live and done
    return done


def locate(lengths, elapsed):
    day = 24 + elapsed
    for month, size in enumerate(lengths):
        if day <= size:
            return month, day
        day -= size
    raise ValueError("short calendar")


def main():
    branches = '子丑寅卯辰巳午未申酉戌亥'
    n = (29 - 24) * 12 + branches.index('申') - branches.index('巳')
    assert n == 63 and symbolic(n) == (1, 9, 0)
    assert symbolic(60) == (1, 8, 0) and n * 10 == 30 * 21
    # A constant shift of the starting convention cannot absorb both differences.
    assert 21 - 20 == 1
    assert {(3 - age) * 12 + (9 - 9) for age in (2, 3)} == {0, 12}
    pairs = endpoints()
    assert {(a, b) for (a, _), (b, _) in pairs} == {(20, 21), (20, 22), (21, 22)}
    assert all(1 <= day <= 30 for pair in pairs for _, day in pair)
    # A direct month-by-month check at the small-month threshold.
    for small in range(22):
        lengths = [29] * small + [30] * (23 - small)
        early, late = (locate(lengths, d) for d in (600, 630))
        assert (early, late) in pairs
        assert early[0] == 20 + int(small >= 7)
        assert late[0] == 21 + int(small >= 7)
    leaps = [None, (1, 12), *product((2, 3), range(1, 13))]
    joint = set()
    for leap in leaps:
        labels = calendar(leap)
        assert labels[20][1] != 9
        assert all(labels[i][0] == 3 for i in (20, 21, 22))
        for (a, _), (b, _) in pairs:
            if labels[a][1] == labels[b][1] == 9:
                joint.add((leap, labels[a], labels[b]))
    assert joint == {((3, 9), (3, 9, False), (3, 9, True))}
    sample = [29, 30] * 10 + [30, 30, 30]
    assert [locate(sample, d) for d in (600, 630)] == [(21, 4), (22, 4)]
    if '--engine' in sys.argv:
        from fortune_training.bazi_temporal.engine import BaziTemporalEngine
        for count in (60, n):
            x = BaziTemporalEngine._symbolic_age(count * 7200 * 10**6)
            assert (x.years_360, x.months_30, x.days) == symbolic(count)
            assert x.residual_microseconds == 0
    print(json.dumps(dict(shi=n, scaled_days=n*10, pairs=len(pairs),
                          calendars=len(leaps), both_ninth=list(joint),
                          engine='--engine' in sys.argv)))


if __name__ == '__main__':
    main()
