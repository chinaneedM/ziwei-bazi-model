"""三宫元吉。九宫读数为条件编码，图版判读由人承担。"""
from pathlib import Path
import sys
from itertools import product


def wrap(n):
    return (n - 1) % 9 + 1


def positions(p, a, d, e):
    return wrap(p + d * (a - 1 + e))


def fits(rows):
    return [(d, e) for d, e in product((-1, 1), range(-2, 3))
            if all(positions(p, a, d, e) == result for p, a, result in rows)]


def affine(rows):
    # Delta = d * age + b, all residue classes including non-units.
    return [(d, b) for d, b in product(range(9), repeat=2)
            if all(wrap(p + d * a + b) == result for p, a, result in rows)]


def run():
    fixed = [(1, 34, 5), (9, 34, 4)]
    new = fixed + [(5, 30, 5)]
    old = fixed + [(5, 2, 5)]
    assert {k * 33 % 9 for k in range(9)} == {0, 3, 6}
    candidates = fits(fixed)
    assert candidates == [(-1, -1), (1, -2)]
    assert fits(old) == [(-1, -1)] and fits(new) == [(1, -2)]
    assert len(affine(fixed)) == 9
    assert affine(new) == [(1, 6)] and affine(old) == [(8, 2)]
    for rows in (new, old):
        assert affine(rows[1:]) == affine(rows)
    assert [[positions(5, a, d, e) for a in (2, 30)] for d, e in candidates] == [[5, 4], [4, 5]]
    required = [(p, d, e) for p in range(1, 10) for d, e in fits(fixed+[(p, 30, 5)])]
    assert required == [(5, 1, -2), (6, -1, -1)]
    # Whether a different birth palace, including a substituted 2, would fit.
    assert affine(fixed + [(2, 30, 5)]) == [(7, 0)]
    assert [wrap(1 - i) for i in (0, 1, 5)] == [1, 9, 5]
    assert [wrap(7 - i) for i in (0, 1, 5)] == [7, 6, 2]
    # If annual labels and birth numbers differ by a constant,
    # a normal one-year count plus an offset is indistinguishable.
    assert all(positions(p, a, 1, -2) == wrap(positions(p, a, 1, 0) - 2)
               for p, a in product(range(1, 10), range(1, 181)))
    print('fixed/old/image', candidates, fits(old), fits(new))
    print('affine (d,b)', affine(new), 'conditional (start,d,e)', required)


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
