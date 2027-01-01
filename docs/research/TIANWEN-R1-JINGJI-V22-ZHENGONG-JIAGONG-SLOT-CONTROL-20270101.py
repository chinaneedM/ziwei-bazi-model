"""Test column roles by nominal month/hour generation. No historical birth dates."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

G, B = '甲乙丙丁戊己庚辛壬癸','子丑寅卯辰巳午未申酉戌亥'
CYCLE = [G[i%10]+B[i%12] for i in range(60)]
SLOTS = '年月日时'


def pairs(month):
    result = []
    for anchor in CYCLE:
        start = ('丙戊庚壬甲' if month else '甲丙戊庚壬')[G.index(anchor[0])%5]
        i = CYCLE.index(start+('寅' if month else '子'))
        result.extend((anchor,CYCLE[(i+j)%60]) for j in range(12))
    return result


def run():
    ym, dh = pairs(True), pairs(False)
    assert len(set(ym))==len(set(dh))==720
    for pool in (ym,dh):
        assert [b for a,b in pool if a=='戊辰' and b[1]=='午']==['戊午']
        assert [b for a,b in pool if a=='壬午' and b[1]=='辰']==['甲辰']
        assert [b for a,b in pool if a=='丙辰' and b[1]=='午']==['甲午']
    lin = ('癸亥','癸亥','戊辰','戊午')
    assert lin[:2] in ym and lin[2:] in dh
    assert (B.index(lin[0][1])+6)%12==B.index('巳')
    assert {k[1] for k in lin[2:]}==set('辰午')
    assert '巳' not in [k[1] for k in lin]
    counts, clean, sample = Counter(), Counter(), {}
    gate = Counter()
    for a,b in product(ym,dh):
        v = a+b
        if '戊辰' not in v or '壬午' not in v:
            continue
        z = ''.join(k[1] for k in v)
        for i,x in enumerate(v):
            for j,y in enumerate(v):
                if (x,y)!=('戊辰','壬午'):
                    continue
                key = SLOTS[i]+SLOTS[j]
                counts[key] += 1
                if '巳' not in z and z.count('辰')==z.count('午')==1:
                    clean[key] += 1
                    sample.setdefault(key, v)
                    if z[0]=='亥':
                        gate[key] += 1
    wanted = {x+y for x in '年月' for y in '日时'} | {x+y for x in '日时' for y in '年月'}
    assert set(counts)==set(clean)==wanted
    assert gate==Counter({k:9 for k in ('月日','月时','日月','时月')})
    trial=('己亥','戊辰','壬午','庚子')
    assert trial[:2] in ym and trial[2:] in dh
    assert [B[(B.index(p[1])+6)%12] for p in lin]==list('巳巳戌子')
    print('gate', gate)
    assert set(counts.values())=={144} and set(clean.values())=={81}
    for k in sorted(wanted):
        print(k, counts[k], clean[k], *sample[k])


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
