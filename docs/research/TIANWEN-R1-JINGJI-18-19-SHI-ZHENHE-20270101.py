"""五行精纪卷十八、十九，柱位可行性和取气口径。无历日与效验推断。"""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

G = '甲乙丙丁戊己庚辛壬癸'
Z = '子丑寅卯辰巳午未申酉戌亥'
CYCLE = tuple(G[n % 10] + Z[n % 12] for n in range(60))
PAIRS = [('己酉', '甲辰'), ('甲辰', '己酉'), ('乙酉', '庚辰'), ('庚辰', '乙酉')]
COLS = list(combinations(range(4), 2))
SHI = ('壬申', '己酉', '甲辰', '丙寅')


def frame(month):
    for i, a in enumerate(CYCLE):
        for j in range(12):
            start = 2 if month else 0
            k = (2 * i + start + j) % 10
            yield (a, G[k] + Z[(start + j) % 12])


def hits(day_hour):
    s = any(x[0] in '丙丁戊己' for x in day_hour)
    b = any(x[1] in '巳午辰戌丑未' for x in day_hour)
    q = any(x[1] in '寅巳午申酉' for x in day_hour)
    return s, b, q


def run():
    ym, dh = list(frame(True)), list(frame(False))
    for pairs in (ym, dh):
        assert len(set(pairs)) == len(pairs) == 720
        assert Counter(x for x, y in pairs) == Counter({x: 12 for x in CYCLE})
        assert Counter(y for x, y in pairs) == Counter({x: 12 for x in CYCLE})
    assert tuple(map(CYCLE.index, SHI)) == (8, 45, 40, 2)
    assert SHI[:2] in ym and SHI[2:] in dh
    assert SHI[1:3] == PAIRS[0]
    food = [(i, j) for i, j in COLS
            if (G.index(SHI[i][0]) + 2) % 10 == G.index(SHI[j][0])]
    print('food', food)
    assert food == [(0, 2), (2, 3)]
    tomb = {'壬': '辰', '甲': '未'}
    assert [(i, j) for i, j in food if tomb[SHI[i][0]] == SHI[j][1]] == [(0, 2)]

    counts = {p: [0] * len(COLS) for p in PAIRS}
    for left, right in product(ym, dh):
        row = left + right
        for t, (i, j) in enumerate(COLS):
            key = (row[i], row[j])
            if key in counts:
                counts[key][t] += 1
    for p, v in counts.items():
        print(p, v)
        assert v == [720 * (p in ym), 144, 144, 144, 144, 720 * (p in dh)]
    assert all(p not in ym and p not in dh for p in PAIRS[:2])
    assert all(p in ym and p in dh for p in PAIRS[2:])

    assert [i for i, x in enumerate(SHI) if x[1] in '辰戌丑未'] == [2]
    a = Counter(hits(row) for row in dh)
    print('S,B,Q', sorted(a.items()))
    assert sum(a.values()) == 720
    for label, test in [('S', lambda s,b: s), ('B', lambda s,b: b),
                        ('U', lambda s,b: s or b)]:
        cells = [sum(n for (s,b,q), n in a.items() if test(s,b) == h and q == r)
                 for h,r in [(True, True),(True, False),(False, True),(False, False)]]
        assert cells == {'S': [302,166,173,79], 'B': [340,200,135,45],
                         'U': [428,232,47,13]}[label]
        print(label, cells)
    for row in [('甲子','甲子'),('甲子','丙寅'),('甲子','己巳'),('甲子','戊辰'),
                ('甲子','庚午'),('甲子','壬申')]:
        assert row in dh
        print(row, hits(row))
    assert hits(('甲子','壬申')) == (False,False,True)
    assert hits(('甲子','戊辰')) == (True,True,False)
    assert all(any(x[1] in '寅巳午申酉' for x in PAIRS[2] + row) for row in dh)
    for pool in ('寅巳午申酉', '寅巳午申酉辰'):
        n = sum(any(x[1] in pool for x in row) for row in dh)
        assert n == 720 - 5 * (12 - len(pool)) ** 2
        print(pool, n)


def verify_scans(folder):
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        if tag in ('sk809', 'sk811'):
            data = (folder / (tag+'.djvu')).read_bytes()
            assert len(data) == book['bytes']
            assert sha256(data).hexdigest() == book['source_sha256']
            assert data[12:20] == b'DJVMDIRM'
            assert int.from_bytes(data[25:27], 'big') == book['pages'] == {'sk809':876,'sk811':1028}[tag]
            for r in book['forms']:
                idx = 27+4*(r['page']-1)
                pos = int.from_bytes(data[idx:idx+4], 'big')
                assert pos == r['offset'] and data[pos+8:pos+12] == b'DJVU'
                size = int.from_bytes(data[pos+4:pos+8], 'big')+8
                assert size == r['form_bytes']
                assert sha256(data[pos:pos+size]).hexdigest() == r['form_sha256']
            print(tag, [p['page'] for p in book['forms']], 'verified')
            continue
        import fitz
        path = folder / (tag + '.pdf')
        assert path.stat().st_size == book['bytes']
        assert sha256(path.read_bytes()).hexdigest() == book['source_sha256']
        with fitz.open(path) as pdf:
            assert len(pdf) == book['pages']
            for r in book['images']:
                image, = (im for im in pdf[r['page']-1].get_images() if im[0] == r['xref'])
                assert (image[0], image[2], image[3], image[8]) == (
                    r['xref'], r['width'], r['height'], r['encoding'])
                data = pdf.xref_stream_raw(image[0])
                assert (len(data), sha256(data).hexdigest()) == (
                    r['encoded_bytes'], r['stream_sha256'])
        print(tag, len(book['images']), 'verified')


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    run()
    if len(sys.argv)>1:
        verify_scans(Path(sys.argv[1]))
