"""Approximate historical coordinates, no astronomical ephemeris."""
from pathlib import Path
from itertools import accumulate
from bisect import bisect_right
import sys

# Lengths in half-du, no rounding at the two half-integral endpoints.
ARC = '危室壁奎婁胃昴畢觜參'
END = list(accumulate([36,34,20,35,26,29,22,32,2,18]))
BRANCH = '子丑寅卯辰巳午未申酉戌亥'
FIRST = dict(zip('危奎胃畢井鬼張翼角房箕牛', '子亥戌酉申未午巳辰卯寅丑'))


def locate(x):
    # 0-based continuous coordinate in du from start of 危.
    assert 0 <= 2*x < END[-1]
    i = bisect_right(END, 2*x)
    offset = 2*x - (END[i-1] if i else 0)
    palace = '子亥亥亥戌戌酉酉申申'[i]
    for star, threshold, next_palace in (
            ('危',12,'亥'), ('奎',1,'戌'), ('胃',3,'酉'), ('畢',6,'申')):
        if ARC[i] == star and offset >= 2*threshold:
            palace = next_palace
    return ARC[i], palace


def body(month, day, hour):
    block, r = divmod(day-1,5)
    k = 2*block + int(r > 2 or (r == 2 and hour >= 7))
    return BRANCH[(1-month-k) % 12]


def run():
    assert END[-4:] == [202,234,236,254]
    assert list(FIRST.values()) == [body(m,1,0) for m in range(1,13)]
    assert ARC[9] == '參' and body(1,10,0) == '酉'
    assert {body(1,10,h) for h in range(12)} == {'酉'}
    assert body(1,3,6) == '子' and body(1,3,7) == '亥'
    assert locate(9*13) == ('觜','申') and locate(9*12) == ('畢','申')
    for step, expected in [(13,range(1,10)),(12,range(10,18))]:
        ok = [q for q in range(18) if 2*(q+9*step) < END[-1]
              and locate(q+9*step) == ('參','申')]
        assert ok == list(expected)
        print(step, 'offsets reaching 參', ok)
    for d in range(1,11):
        print(d, ARC[d-1], *(''.join(locate((d-1)*v)) for v in (13,12)),
              body(1,d,0), body(1,d,7))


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
