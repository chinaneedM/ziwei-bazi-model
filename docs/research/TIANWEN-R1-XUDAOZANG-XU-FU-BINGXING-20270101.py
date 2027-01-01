"""只检验《续道藏》起例的静态位置。--scans DIR 可另验 PDF。"""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path

U = range(12)
Z = '子丑寅卯辰巳午未申酉戌亥'
GOOD = '紫文鸞貴福祿印壽庫'
MASKS = ({0}, {0, 4, 8}, {0, 4, 6, 8})


def chart(y, m):
    a = {s: (y+7-k) % 12 for k, s in enumerate('紫虛貴印壽空鸞庫貫文福祿')}
    a.update({s: (-m-k) % 12 for k, s in enumerate('杖異毛刃')})
    a.update(刑=(m+9) % 12, 姚=(m+1) % 12)
    return a


def both(a, pair, center, mask):
    return all((a[s]-center) % 12 in mask for s in pair)


def replay():
    rows = {(y, m): chart(y, m) for y, m in product(U, repeat=2)}
    assert [Z[rows[2, 0][s]] for s in '紫虛貴印'] == list('酉申未午')
    assert [Z[rows[0, 0][s]] for s in '杖異毛刃'] == list('子亥戌酉')
    for y in U:
        a = rows[y, 0]
        assert len({a[s] for s in GOOD + '虛'}) == 10
        assert [''.join(s for s in GOOD if (a[s]-a['虛']) % 12 in t)
                for t in MASKS] == ['', '文', '文庫']
        assert all(a[s] != a['虛'] for s in GOOD)
        # 假设另排一组吉曜，仅试相对移位，不宣称古书这样起。
        possible = [k for k in U if any((a[s]+k) % 12 == a['虛'] for s in GOOD)]
        assert possible == [1, 2, 3, 5, 6, 8, 9, 10, 11]

    pairs = {'異虛': lambda y, m: (y+m) % 12 == 5,
             '貴刑': lambda y, m: (y-m) % 12 == 4,
             '杖印': lambda y, m: (y+m) % 12 == 8,
             '異姚': lambda y, m: m in (5, 11)}
    for pair, expected in pairs.items():
        left, right = pair
        hits = [(y, m) for (y, m), a in rows.items() if a[left] == a[right]]
        assert hits == [(y, m) for y, m in rows if expected(y, m)]
        print(pair, len(hits), '首例', Z[hits[0][0]], hits[0][1]+1)
    assert [(y, m) for (y, m), a in rows.items() if a['虛'] == a['異'] == 8] == [(2, 3)]
    for pair, branch, y, direct, result in [
            ('刑異', '酉', 0, [[1], [3]], [[], [], [7, 9]]),
            ('杖刃', '寅', 5, [[11], [8]], [[], [], []])]:
        center = Z.index(branch)
        assert [b for b in U if chart(b, 0)['福'] == center] == [y]
        assert [[m+1 for m in U if rows[y, m][s] == center] for s in pair] == direct
        got = [[m+1 for m in U if both(rows[y, m], pair, center, t)] for t in MASKS]
        assert got == result
        print('福', branch, pair, direct, got)
    for (_, m), a in rows.items():
        assert [h for h in U if (3-m-h) % 12 in (a['杖'], a['異'])] == [3, 4]
        assert not any(both(a, '杖異', p, MASKS[-1]) for p in U)


def verify_scans(folder):
    import fitz
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        path = folder / (tag + '.pdf')
        assert path.stat().st_size == book['bytes']
        assert sha256(path.read_bytes()).hexdigest() == book['source_sha256']
        with fitz.open(path) as pdf:
            assert len(pdf) == book['pages']
            for r in book['images']:
                image, = pdf[r['page']-1].get_images()
                assert (image[0], image[2], image[3], image[8]) == (
                    r['xref'], r['width'], r['height'], r['encoding'])
                data = pdf.xref_stream_raw(image[0])
                assert (len(data), sha256(data).hexdigest()) == (
                    r['encoded_bytes'], r['stream_sha256'])
        print(tag, len(book['images']), 'verified')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("请启用断言")
    parser = ArgumentParser()
    parser.add_argument('--scans', type=Path)
    options = parser.parse_args()
    replay()
    if options.scans:
        verify_scans(options.scans)
