"""Separate a printed head, interlinear characters, and three location hypotheses."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys


def run():
    lines = ('丑宮威猛更端嚴', '文武清貴有剛權', '須逢惡曜有高貴', '九流醫術是高強')
    assert list(map(len, lines)) == [7]*4 and len('哭臨'+lines[0]) == 9
    z = range(12)
    hits = Counter()
    samples = {}
    for y, m in product(z, repeat=2):
        yao, mao, ku = (1+m)%12, (10-m)%12, (1-y)%12
        assert (yao == ku) == ((y+m)%12 == 0)
        assert (mao == ku) == ((y-m)%12 == 3)
        assert (yao-mao)%2 == 1 and (yao+mao)%12 == 11
        assert mao not in {(yao+r)%12 for r in (0, 4, 6, 8)} | {(1-yao)%12}
        hits.update(k for k, ok in {
            'YK': yao == ku, 'MK': mao == ku, 'Y1': yao == 1,
            'K1': ku == 1, 'YK1': yao == ku == 1}.items() if ok)
        for d, h in product(range(1, 31), z):
            a, b = divmod(d-1, 5)
            k = 2*a + int(b > 2 or (b == 2 and h >= 7))
            life, body = (3-m-h)%12, (-m-k)%12
            hits['slots'] += 1
            if {yao, mao, ku} <= {life, body}:
                assert (yao == ku) != (mao == ku)
                hits[('Y' if life == yao else 'M') + ('+Y' if ku == yao else '+M')] += 1
                if m == 0 and d == 6 and h == 2:
                    samples[y] = yao, mao, ku, life, body
    assert samples == {0: (1, 10, 1, 1, 10), 3: (1, 10, 10, 1, 10)}
    assert {(y+10)%12 for y in z if (y+10)%12 == (1-y)%12} == set()
    assert hits == {'slots': 51840, 'YK': 12, 'MK': 12, 'Y1': 12, 'K1': 12,
                    'YK1': 1, 'Y+Y': 32, 'Y+M': 32, 'M+Y': 24, 'M+M': 24}
    print(dict(hits), samples)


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
