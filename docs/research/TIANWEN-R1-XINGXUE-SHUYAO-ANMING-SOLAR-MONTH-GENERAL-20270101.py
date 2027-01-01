"""Nominal inputs only. Image checks require the listed PDF."""
from pathlib import Path
from itertools import product
import sys


def count_to_mao(start, hour):
    while hour != 3:
        start = (start + 1) % 12
        hour = (hour + 1) % 12
    return start


def run():
    cases = [(4, 2, 10), (11, 2, 3)]
    rows = [(m, h, count_to_mao((1-m) % 12, h))
            for m, h in product(range(1, 13), range(12))]
    assert set(cases) <= set(rows)
    assert all(p == (4-m-h) % 12 for m, h, p in rows)
    assert sum(p == (1-m+h-3) % 12 for m, h, p in rows) == 24
    assert all(p != (1-m+h-3) % 12 for m, h, p in cases)
    for delta in range(12):
        assert all((count_to_mao((1-m+delta) % 12, h)-p) % 12 == delta
                   for m, h, p in rows)
    assert [count_to_mao(s, 2) for s in (9, 8, 2, 1)] == [10, 9, 3, 2]
    models = [t for t in product(range(12), repeat=3)
              if all((t[0]*m+t[1]*h+t[2]) % 12 == p for m, h, p in cases)]
    assert len(models) == 12 and {a for a, b, c in models} == {11}
    assert {b for a, b, c in models} == set(range(12))
    assert [(a,b,c) for a,b,c in models if (a+9*b+c) % 12 == 6] == [(11,11,4)]
    print('two cases', cases, 'models', len(models), 'nominal rows', len(rows),
          'start displacements checked', len(rows)*12)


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


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    run()
    if len(sys.argv)>1:
        verify_scans(Path(sys.argv[1]))
