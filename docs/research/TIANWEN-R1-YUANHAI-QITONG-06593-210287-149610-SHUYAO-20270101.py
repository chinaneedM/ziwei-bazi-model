"""Test distinguishing examples, not historical dates or a production chart."""
from itertools import product
from pathlib import Path
import sys

STEMS, BRANCHES = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
PAIRS = ("寅卯", "辰巳", "午未", "申酉", "戌亥", "子丑")
mate = {BRANCHES.index(p[i]): BRANCHES.index(p[1-i])
        for p in PAIRS for i in (0, 1)}


def stem(s, b):
    return (2*(s % 5)+2+((b-2) % 12)) % 10


def forecasts(y, m, h):
    month = stem(y, (m+1) % 12)
    return [STEMS[stem(s,b)] + BRANCHES[b]
            for b in ((4-m-h) % 12, mate[h]) for s in (y, month)]


def run():
    matches = [(m, h) for m, h in product(range(1, 13), range(12))
               if (4-m-h) % 12 == mate[h]]
    assert len(matches) == 12
    assert {m for m,h in matches} == {3,7,11}
    assert [m for m,h in matches if h == 2] == [11]
    assert [y for y in range(10) if stem(y,0) == 0] == [4,9]
    for y in (4, 9):
        assert forecasts(y,11,2) == ['乙卯','丁卯','乙卯','丁卯']
        assert stem(y,5) == 3
        assert forecasts(y,4,2) == ['壬戌','庚戌','乙卯','癸卯']
    assert stem(0,0) == 2 and stem(0,3) == 3
    assert [m for m in range(1,13) if (4-m-2) % 12 == 3] == [11]
    # Cross-check formula against separately transcribed five-tiger starting stems.
    for y,first in enumerate("丙戊庚壬甲" * 2):
        index = STEMS.index(first)
        for branch in "寅卯辰巳午未申酉戌亥子丑":
            assert stem(y, BRANCHES.index(branch)) == index
            index = (index+1) % 10
    counts = {n:0 for n in (1,2,4)}
    for y,m,h in product(range(10), range(1,13), range(12)):
        values = forecasts(y,m,h)
        assert all((STEMS.index(g)-BRANCHES.index(z)) % 2 == 0 for g,z in values)
        counts[len(set(values))] += 1
    assert counts == {1:24,2:360,4:1056}
    print('same branch', len(matches), 'distinct pillars', counts,
          'contrast', forecasts(4,4,2))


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
