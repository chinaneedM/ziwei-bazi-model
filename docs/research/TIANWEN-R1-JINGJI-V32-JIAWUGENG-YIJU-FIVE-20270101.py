"""只计三干与时支位置。没有推定月分、吉凶或顺序是原法。"""
from itertools import combinations, product
from pathlib import Path
import sys

G, B = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
C = [G[i % 10] + B[i % 12] for i in range(60)]
MASKS = list(combinations(range(4), 3))


def count(pattern, hb):
    pos = [0]*4
    total = ordered = first = include_hour = 0
    samples = {}
    for y, step, d in product(C, range(12), C):
        m = G[(2*G.index(y[0])+2+step) % 10] + B[(2+step) % 12]
        h = G[(2*G.index(d[0])+B.index(hb)) % 10] + hb
        assert m[0] == G[(G.index(dict(zip(G,'丙戊庚壬甲'*2))[y[0]])+step)%10]
        assert h[0] == G[(G.index(dict(zip(G,'甲丙戊庚壬'*2))[d[0]])+B.index(hb))%10]
        line = [y, m, d, h]
        seq = ''.join(p[0] for p in line)
        if not set(pattern) <= set(seq):
            continue
        total += 1
        first += set(pattern) == set(seq[:3])
        hits = [i for i, mask in enumerate(MASKS)
                if ''.join(seq[j] for j in mask) == pattern]
        for i in hits:
            pos[i] += 1
        ordered += bool(hits)
        include_hour += bool(hits) and 0 not in hits
        if hits and 0 not in hits:
            samples.setdefault(tuple(hits), ' '.join(line))
    assert ordered == pos[0] + include_hour
    return (total, first, ordered, pos, include_hour), samples


def run():
    assert MASKS == [(0,1,2),(0,1,3),(0,2,3),(1,2,3)]
    expected = {
        '子': (756, 288, 108, [36, 72, 0, 0], 72),
        '午': (1404, 288, 108, [36, 72, 0, 0], 72),
        '寅': (360, 216, 36, [36, 0, 0, 0], 0),
        '卯': (504, 216, 108, [36, 72, 0, 0], 72)
    }
    for group, branches in [('甲戊庚','子午'), ('乙丙丁','寅卯')]:
        for b in branches:
            v, examples = count(group, b)
            assert v == expected[b]
            assert bool(examples) == (b != '寅')
            print(group, b, v, examples)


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
