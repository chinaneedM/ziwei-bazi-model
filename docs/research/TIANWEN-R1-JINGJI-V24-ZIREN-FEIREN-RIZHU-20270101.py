from pathlib import Path
import sys
from collections import Counter


def run():
    extra = '已上日主損妻時主損子飛刃丙子丁丑戊子己丑壬午癸未'
    tail = '已上多帶血疾其餘同自刃災福'
    assert len(extra) == 24 and (extra + tail)[24:] == tail
    stems, branches = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
    cycle = [stems[i%10]+branches[i%12] for i in range(60)]
    blade = [(l+1)%12 for l in (2,3,5,6,5,6,8,9,11,0)]
    pairs = set()
    for d in range(60):
        for h in range(12):
            pairs.add((cycle[d], stems[(2*d+h)%10]+branches[h]))
    assert len(pairs)==720
    for off, text, expected in [
        (0, '丙午 丁未 戊午 己未 壬子 癸丑', [588,60,60,12]),
        (6, '丙子 丁丑 戊子 己丑 壬午 癸未', [578,70,70,2])
    ]:
        table = [stems[g]+branches[(b+off)%12] for g,b in enumerate(blade)]
        assert [x for x in table if x in cycle]==text.split()
        counts = Counter(2*(d in table)+(t in table) for d,t in pairs)
        assert [counts[i] for i in range(4)]==expected
        print(off, text, expected)
    assert {('丙午','甲午'),('丁未','丁未'),('甲子','庚午')} <= pairs
    # Cross-reference operators, independently from the two same-pillar lists
    out = Counter()
    for day, hour in pairs:
        a = blade[stems.index(day[0])] == branches.index(hour[1])
        b = blade[stems.index(hour[0])] == branches.index(day[1])
        out[2*a+b] += 1
    assert [out[i] for i in range(4)] == [605,55,55,5]
    print('cross', sorted(out.items()))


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
