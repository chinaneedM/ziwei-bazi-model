"""TN208/213 research control. Run without arguments or with a JPEG directory."""
from collections import defaultdict
import ast
import hashlib
from itertools import product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
Z = '子丑寅卯辰巳午未申酉戌亥'
DATA = json.loads(Path(__file__).with_name(Path(__file__).stem+'-evidence.json').read_bytes())


def need(ok, cause):
    if not ok:
        raise ValueError(cause)


def pair(y):
    return ((4+y) % 12, (10-y) % 12)


def monthly(m):
    return (8+2*((m-1)//2)) % 12


def test_readings():
    prior = json.loads((HERE/'TIANWEN-R1-TN213-LIST-BIRTH-ENTRIES-AND-GUISI-DATE-20261228-evidence.json').read_bytes())
    inputs = {r[0]:(r[1][-1], r[2]) for r in prior['charts']}
    runtime = HERE.parents[1]/'src/fortune_training/ziwei_chart/minor_stars.py'
    table, = [ast.literal_eval(n.value) for n in ast.parse(runtime.read_bytes()).body
              if isinstance(n, ast.Assign) and any(isinstance(v, ast.Name) and
                  v.id == 'JIESHEN_BY_MONTH' for v in n.targets)]
    need(table == {m:Z[monthly(m)] for m in range(1,13)}, 'monthly reference changed')
    readings = defaultdict(set)
    for key, y, m, paper, page, box in DATA['jie_positions']:
        need(inputs[key] == (y,m), ('input changed',key))
        need(f'115-{page:03}.jpg' in DATA['images'] and len(box) == 4, page)
        annual = Z[pair(Z.index(y))[1]]
        readings[key].add((paper, annual, table[m]))
    need(len(readings) == 7 and all(len(v) == 1 for v in readings.values()), 'collapse')
    comparisons = [next(iter(v)) for v in readings.values()]
    need(all(obs == annual != month for obs,annual,month in comparisons), comparisons)
    # This is a count of symbolic combinations, not frequencies in a population.
    overlap = [(Z[y],m) for y,m in product(range(12),range(1,13)) if pair(y)[1] == monthly(m)]
    need(len(overlap) == 12 and all(Z.index(y)%2 == 0 for y,m in overlap), 'domain')
    need([Z[y] for y in range(12) if len(set(pair(y))) == 1] == ['卯','酉'], 'collision')
    print('grouped observed / year / month', comparisons, 'nominal overlap',len(overlap))


def test_orientation():
    # Fit one paper convention to all observations. Never refit to each drawing.
    universe = list(product((1,-1), range(12), (False, True)))

    def fits(y, left, right, candidate):
        direction, offset, swap = candidate
        obs = (Z.index(left), Z.index(right))
        if swap:
            obs = obs[::-1]
        return tuple((direction*x+offset)%12 for x in obs) == pair(y)

    def anchor(c, pos):
        return (c[0]*pos+c[1]) % 12 == pos

    first = [c for c in universe if fits(0,'辰','戌',c)]
    second = [c for c in first if fits(1,'巳','酉',c)]
    need(len(first) == 4 and set(second) == {(1,0,False),(-1,2,True)}, 'fit')
    need(all(anchor(c,1) for c in second), '丑 marker cannot discriminate')
    need([c for c in second if anchor(c,5)] == [(1,0,False)], '巳 marker')
    for y in range(12):
        d,f = pair(y)
        need(((2-f)%12,(2-d)%12) == (d,f), 'reflection')
        for sign,off,swap in universe:
            targets = {(sign*x+off)%12 for x in (4,10)}
            need(len(targets) == 2 and targets != {pair(y)[int(not swap)]}, 'double 鳳')
    # Formal comparator only. 劍/鋒 are indexed by six xun heads, not twelve years.
    pairs = dict(zip('子午寅申辰戌',('辰戌','戌辰','午申','子寅','申午','寅子')))
    need(all(''.join(Z[x] for x in pair(Z.index(h))) == p for h,p in pairs.items()), 'cross-check')
    print('orientation',len(universe),len(first),len(second),1,'double 鳳 incompatible')


if __name__ == '__main__':
    test_readings()
    test_orientation()
    if len(sys.argv) > 1:
        for file, identity in DATA['images'].items():
            data = (Path(sys.argv[1])/file).read_bytes()
            need(len(data) == identity['bytes'] and
                 hashlib.sha256(data).hexdigest() == identity['sha256'], file)
        print('JPEG identities',len(DATA['images']))
    print('PASS')
