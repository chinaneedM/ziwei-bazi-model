"""Recheck the heading order separately from time units and repeated prose."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

B = '子丑寅卯辰巳午未申酉戌亥'
S = '紫虛貴印壽空鸞庫貫昌福祿'
HEAD = '庫鸞空壽印?印紫祿福昌貫'
MIDDLE = {'子': '貫', '未': '虛'}
# A literal 4, a bare 刻, or only an ordinal. The second 亥上 is extra.
UNITS = '444 444 444 444 44- 4k4 44k 4kk 4-k 4kk 4kk 4kk'.split()
ORDER = '母無父 無父母 父無母 父無母 無父母 ?母? 無父母 無父母 無父母 無父母 父母無 母無父'.split()


def run():
    assert len(B) == len(HEAD) == len(UNITS) == len(ORDER)
    keys = [(h,c) for h,c in enumerate(HEAD) if c != '?']
    def score(pairs):
        return sorted([(sum(S[a*(h-z)%12] == c for h,c in pairs), z, a)
                       for z,a in product(range(12),(-1,1))], reverse=True)
    result = score(keys)
    assert result[0] == (10,7,-1) and result[1][0] == 2
    assert all(score([(h,c) for h,c in keys if h != skip])[0][1:] == (7,-1)
               for skip,_ in keys)
    offset = [sum(S[(7-B.index(h)-k)%12] == c for h,c in MIDDLE.items()) for k in range(12)]
    assert offset == [0]*11+[2]
    assert [(h, c, S[(7-i)%12]) for i,(h,c) in enumerate(zip(B,HEAD))
            if c != S[(7-i)%12]] == [('巳','?', '貴'), ('午','印','虛')]
    assert all(sum(c == S[(z-h)%12] for h,c in keys) == 0 for z in (0,5))
    assert Counter(HEAD.replace('?','') + ''.join(MIDDLE.values()) + '貫') == (
        Counter(S.replace('貴','')) + Counter('印貫貫'))
    counts = Counter(''.join(UNITS))
    assert counts == {'4':23, 'k':11, '-':2}
    assert [B[h] for h,r in enumerate(ORDER) if set(r) != set('父母無')] == ['巳']
    assert ORDER[4] == ORDER[6] and ORDER.count(ORDER[4]) == 6
    assert len('祖業興家中末則吉子息不孤之命') == 14
    print(result[:2], 'offset', offset, counts, Counter(ORDER))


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
