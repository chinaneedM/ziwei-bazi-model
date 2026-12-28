"""TN213. Track year labels, paper cells and quoted stars independently.
Usage: python FILE.py [--images directory-with-raw-renderings]
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve()
Z = '子丑寅卯辰巳午未申酉戌亥'
GRID = '巳午未申酉戌亥子丑寅卯辰'
ZID = Z.index
START = {ZID(y): ZID(p) for group, p in
         [('申子辰', '戌'), ('巳酉丑', '未'), ('寅午戌', '辰'), ('亥卯未', '丑')]
         for y in group}


def require(cond, why):
    if not cond:
        raise ValueError(why)


def inverse(year, d, label):
    return (START[year]+d*(label-year)) % 12


def ring(y, d, cells=GRID):
    return ''.join(Z[(y+d*(ZID(p)-START[y])) % 12] for p in cells)


def verify_rings(data):
    require(data['printed_ring_grid'] == GRID, 'grid')
    signatures = {}
    for d, multiplicity in [(1, 4), (-1, 2)]:
        sig = Counter(ring(y, d) for y in range(12))
        require(set(sig.values()) == {multiplicity}, 'ring ambiguity')
        signatures[d] = sig
        for y in range(12):
            for p, t in zip(GRID, ring(y, d)):
                require(inverse(y, d, ZID(t)) == ZID(p), 'round trip')
    require(not set(signatures[1]).intersection(signatures[-1]), 'orientation')
    ids = []
    for label, birth, sex, cells, seen in data['rings']:
        ids.append(label)
        expected = 1 if sex == '男' else -1
        require(sex in ('男', '女') and len(set(cells)) == len(cells) == len(seen), label)
        directions = [d for d in [-1, 1] if ring(ZID(birth), d, cells) == seen]
        require(directions == ([1] if label == '60' else [expected]), label)
    require(ids == ['Vt22–23','Vt23','51+52','55+56','37','16','22','10','60'], 'rings')
    require(ring(0, 1) == ring(6, 1) and ring(4, -1) == ring(10, -1), 'same ring')
    require([Z[inverse(7, d, 0)] for d in [1, -1]] == ['午','申'], '己未男')
    require(''.join(Z[inverse(8, 1, t)] for t in [8,9,10,11]) == '戌亥子丑', '申男')
    require(''.join(Z[inverse(8, -1, t)] for t in [8,9,10]) == '戌酉申', '申女')


def verify_years(data):
    notes = data['year_notes']
    results = {}
    for t, age, _, p in notes:
        require((6+age-1) % 12 == ZID(t), 'heading '+t)
        pos = inverse(6, 1, ZID(t))
        require(pos == (4+age-1) % 12, 'age')
        results[age] = Z[pos] + '子' + Z[((age-6)//10) % 12] + t + Z[inverse(6,-1,ZID(t))]
        require((age == 49 and p is None) or
                (p is not None and (Z[pos] == p) == (age != 20)), 'conditional anchor')
    require(results == {33:'子子寅寅申',49:'辰子辰午辰',28:'未子寅酉丑',27:'午子寅申寅',
                        30:'酉子寅亥亥',43:'戌子卯子戌',20:'亥子丑丑酉'}, results)
    # These words are candidate readings. No claim of statistical independence.
    anchors = [(ZID(t),ZID(p)) for t, age, _, p in notes if age in (27,28,30)]
    for i in range(3):
        sample = anchors[:i]+anchors[i+1:]
        fits = [(d,b) for d in [-1,1] for b in range(12)
                if all((d*t+b) % 12 == p for t,p in sample)]
        require(fits == [(1,10)], 'conditional two-point fit')
    possible = [y for y in range(12) if all(
        {Z[(y+a-1)%12], Z[(y+b-1)%12]} == set(label)
        for label,a,b in data['opposed_headings'])]
    require(possible == [4,10], 'opposed headings')
    print('S M D T reverse:', results)


def scores(observations, modulus):
    return {(d,b): sum((d*t+b-p) % modulus == 0 for t,p in observations)
            for d in [-1,1] for b in range(6)}


def verify_stars(data):
    address = {}
    for cell, stars in data['stars_by_cell'].items():
        for star in stars:
            require(star not in address, 'multiple positions for '+star)
            address[star] = ZID(cell)
    rows = [(ZID(t[0]),address[star]) for t,names in data['tokens_by_heading'].items()
            for star in names]
    require(len(rows) == 16 and len(address) == 15, 'tokens')
    require(Counter(s for stars in data['tokens_by_heading'].values() for s in stars)
            == Counter(address.keys())+Counter(['巨门']), 'repeated term')
    score = scores(rows, 6)
    require([score[1,b] for b in range(6)] == [9,0,4,0,3,0], 'forward')
    require([score[-1,b] for b in range(6)] == [1,0,14,0,1,0], 'reverse')
    require([(Z[t],Z[p]) for t,p in rows if (2-t-p)%6] == [('子','辰'),('子','子')],
            'two exceptions')
    for t in [0,1,2,4]:
        s = scores([r for r in rows if r[0] != t], 6)
        require([k for k,v in s.items() if v == max(s.values())] == [(-1,2)], 'drop heading')
    # Remove both occurrences, including one of three 辰 entries in the 辰戌 column.
    no_repeats = [(ZID(t[0]),address[s]) for t,names in data['tokens_by_heading'].items()
                  for s in names if s != '巨门']
    require([scores(no_repeats,6)[k] for k in [(-1,2),(1,0)]] == [13,8], 'drop repeated')
    for base in range(12):
        require({(base+i)%12 for i in (0,4,8,6,10,14)} ==
                {p for p in range(12) if (p-base)%2 == 0}, 'union')
    wide = scores(rows, 2)
    require(all(n == (0 if b%2 else 16) for (d,b),n in wide.items()), 'ties')
    require(scores(rows+[(3,11)],6)[-1,2] == 15, 'weak 破军')
    require(max(scores(rows+[(0,7)],2).values()) == 16, 'weak 天桃')
    print('Direct, strict per token:', score, '| maximum with triads:', max(wide.values()))


def verify(data, images=None):
    require(data['authority'] == 'SCOPED_READING_ONLY', 'scope')
    q = data['dedup']
    require((q['status'],q['files'],q['records'],q['truncated'],len(q['hits']),q['commit']) ==
            ('PASS',409,2040,False,8,data['parent']), 'receipt')
    require(q['request_blob_sha'] == 'd9f9c42b5faa5016f8ad590adcf30be7c6d2c6a4','q5')
    rows = data['facsimiles']
    require(len({f['key'] for f in rows}) == len({f['sha256'] for f in rows}) == len(rows) == 22,
            'renderings')
    require(sum('already_in' in f for f in rows) == 15, 'reuse count')
    for f in rows:
        k = f['key']
        n = int(k[2:])
        require(len(bytes.fromhex(f['sha256'])) == 32 and f['bytes'] > 0, k)
        if k[1] in 'ab':
            path = HERE.with_name(f['already_in'])
            require(f['sha256'] in path.read_text(encoding='utf8'), 'prior '+k)
            vol, code = (1510,110) if k[1] == 'a' else (1515,115)
            require(f['source'].endswith(f'/{vol}/page/{n}') and
                    f['url'].endswith(f'-{code}-{n:03}.jpg'), 'locator '+k)
        elif k[1] == 'k':
            require(f'/page{n}-' in f['url'] and f'page={n}&' in f['source'], 'page '+k)
        else:
            require(f['source'] == f['url']+f'#page={n}', 'PDF '+k)
        if images:
            content = (images/k).read_bytes()
            require(len(content) == f['bytes'] and hashlib.sha256(content).hexdigest() ==
                    f['sha256'], 'bytes '+k)
    verify_rings(data)
    verify_years(data)
    verify_stars(data)
    values = [data[k] for k in ('rings','year_notes','opposed_headings','stars_by_cell','tokens_by_heading')]
    frozen = json.dumps(values, ensure_ascii=False, separators=(',',':')).encode()
    require(hashlib.sha256(frozen).hexdigest() == '562062bc9d8854a108c82126ad15d12c818be00f7c12f302094d62a57641f34e', 'transcription')
    root = ElementTree.parse(HERE.with_suffix('.svg'))
    for pos,t in zip(GRID,ring(6,1)):
        node = root.find(".//*[@id='cell"+str(ZID(pos))+"']")
        require(node.find(".//*[@class='fixed']").text == pos and
                node.find(".//*[@class='year']").text == t, 'figure '+pos)
    print('PASS. 15 prior matches.', '22 files checked.' if images else 'Image bytes not rechecked.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--images', type=Path)
    evidence = HERE.with_name(HERE.stem+'-evidence.json')
    verify(json.loads(evidence.read_text(encoding='utf-8')), parser.parse_args().images)
