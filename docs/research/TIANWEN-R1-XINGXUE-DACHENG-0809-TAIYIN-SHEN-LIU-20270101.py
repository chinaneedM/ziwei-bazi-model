"""Two text-specific arc tables. Integer units here are half historical du."""
from bisect import bisect_right
from itertools import accumulate
from pathlib import Path
import sys

NAMES = '危室壁奎婁胃昴畢觜參'
WIDTHS = {'樞': [36,34,20,35,26,29,22,32,2,18],
          '成': [32,36,30,35,26,29,22,32,1,18]}


def january(widths):
    limits = list(accumulate(widths))
    # Day 10 at same time of day, not ten completed days.
    at = 2*13*9
    matches = [q for q in range(widths[0]//2)
               if limits[-2] <= at + 2*q < limits[-1]]
    mansion = NAMES[bisect_right(limits, at)]
    assert limits[6]+12 <= at < limits[9]  # after six du in 畢, through 參
    return mansion, matches, limits[-2:]


def june(start):
    # Candidate readings: 鬼 three du and 柳 fourteen. Compare before and after
    # three completed du of 柳. This is a distance, not an ancient clock time.
    x = {'鬼':0, '柳':3}[start]
    return [('鬼' if x+i < 3 else '柳', '未' if x+i < 6 else '午')
            for i in range(14)]


def run():
    b, w = (january(WIDTHS[t]) for t in '樞成')
    assert b == ('觜', list(range(1,10)), [236,254])
    assert w == ('畢', list(range(5,14)), [243,261])
    assert sorted(set(b[1]) & set(w[1])) == list(range(5,10))
    print('January', b, w)
    a,c = june('鬼'),june('柳')
    assert a[0] == ('鬼','未') and c[0] == ('柳','未')
    assert a[13] == c[13] == ('柳','午')
    assert [i for i in range(14) if a[i][1] != c[i][1]] == [3,4,5]
    print('June', a[0], c[0], a[13], c[13])
    # One counter-reading: take the start of the third degree as the threshold.
    assert [i for i in range(14) if (i < 3+3) != (i < 2)] == [2,3,4,5]
    for width in (2,3):
        for cut in (2,3):
            differing = [i for i in range(14) if (i < width+cut) != (i < cut)]
            assert differing == list(range(cut, cut+width))
            print('Gui width, Liu threshold, disagreement',width,cut,differing)


def verify_scans(folder):
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        if tag == 'sk809':
            data = (folder / 'sk809.djvu').read_bytes()
            assert len(data) == book['bytes']
            assert sha256(data).hexdigest() == book['source_sha256']
            assert data[12:20] == b'DJVMDIRM'
            assert int.from_bytes(data[25:27], 'big') == book['pages'] == 876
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
