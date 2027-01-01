"""检验富门、雷门两处候选读法，不将篇题次序当作安宫法。"""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path

Z = '子丑寅卯辰巳午未申酉戌亥'
U = range(12)


def walk(start, steps, sign):
    for _ in range(steps):
        start = (start + sign) % 12
    return start


def placements(y, m):
    blade = walk(walk(0, m, -1), 3, -1)
    penalty = walk(9, m, 1)
    void = walk(walk(7, y, 1), 1, -1)
    assert (blade, penalty, void) == ((9-m) % 12, (9+m) % 12, (y+6) % 12)
    return blade, penalty, void


def compare():
    all_pairs = {p: placements(*p) for p in product(U, repeat=2)}
    same = []
    for t in U:
        a = {p for p, (b, x, v) in all_pairs.items() if b == v == t}
        c = {p for p, (b, x, v) in all_pairs.items() if x == v == t}
        both = {p for p, (b, x, v) in all_pairs.items() if b == x == v == t}
        assert len(a) == len(c) == 1
        assert both == a & c
        assert a == {((t-6) % 12, (9-t) % 12)}
        assert c == {((t-6) % 12, (t-9) % 12)}
        if a == c:
            same.append((Z[t], *[(Z[y], m+1) for y, m in a]))
    assert same == [('卯', ('酉', 7)), ('酉', ('卯', 1))]
    print('同支不能区分两组读法', same)
    assert placements(4, 11) == (10, 8, 10)
    assert placements(4, 1) == (8, 10, 10)
    # 若“同虚”与“居卯”为两项且只检验刑，两集合各12，交1。
    joined = {(y, m) for (y, m), (b, x, v) in all_pairs.items() if x == v or x == 3}
    assert len(joined) == 23
    # 若承前要求刑刃同在，两者均到卯或两者同虚。
    attached = {p for p, (b, x, v) in all_pairs.items() if b == x and (x == v or x == 3)}
    assert len(attached) == 13
    print('分项读并集', len(joined), len(attached))


def extra_conditions():
    pos = {}
    for h in U:
        p = walk(6, (3-h) % 12, 1)  # 七月天杖在午
        assert p == (9-h) % 12
        pos[h] = p
    assert [Z[h] for h in U if pos[h] == 3] == ['午']
    assert Z[pos[3]] == '午'
    for shift, expected in ((2, '申'), (-2, '辰')):
        hits = [Z[h] for h in U if (pos[h]+shift) % 12 == 3]
        assert hits == [expected]
    body = []
    for d, h in product(range(1, 31), U):
        k = (12*(d-1)+h-int(h == 6))//30
        if (6-k) % 12 == 3:
            body.append((d, h))
    assert len(body) == 29 and body[0] == (8, 7) and body[-1] == (10, 11)
    assert [(d, h) for d, h in body if pos[h] == 3] == [(9, 6), (10, 6)]
    print('年月固定后，时日槽中命、身、兼居卯', 30, len(body), 2)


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
                image, = (im for im in pdf[r['page']-1].get_images() if im[0] == r['xref'])
                assert (image[0], image[2], image[3], image[8]) == (
                    r['xref'], r['width'], r['height'], r['encoding'])
                data = pdf.xref_stream_raw(image[0])
                assert (len(data), sha256(data).hexdigest()) == (
                    r['encoded_bytes'], r['stream_sha256'])
        print(tag, len(book['images']), 'verified')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('请启用断言')
    p = ArgumentParser()
    p.add_argument('--scans', type=Path)
    args = p.parse_args()
    compare()
    extra_conditions()
    if args.scans:
        verify_scans(args.scans)
