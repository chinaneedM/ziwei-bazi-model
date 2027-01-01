from pathlib import Path
from itertools import combinations, product
import sys

Z = '子丑寅卯辰巳午未申酉戌亥'
song = '子未 丑午 寅酉 申卯 辰亥 巳戌'.split()
harm = '子未 丑午 寅巳 卯辰 申亥 酉戌'.split()
join = '子丑 寅亥 卯戌 辰酉 巳申 午未'.split()
wu, teng = '卯申巳戌','丑午丑午'


def pairs(items):
    return {''.join(sorted(x,key=Z.index)) for x in items}


def step(x, female=False):
    return (x + (5 if x%2 != female else 7))%12


def mapset(female):
    return pairs([Z[i]+Z[step(i,female)] for i in range(12)])


def hits(chart, allowed):
    return {i+j for (i,a),(j,b) in combinations(zip('年月日時',chart),2)
            if pairs([a+b]) <= allowed}


def run():
    male, female, harms, joins = mapset(False),mapset(True),pairs(harm),pairs(join)
    assert male==pairs(song) and not male&female
    assert male&harms=={'子未','丑午'} and not female&harms
    assert not male&joins and female&joins=={'辰酉','卯戌'}
    assert male|female==pairs([Z[i]+Z[(i+5)%12] for i in range(12)])
    for sex in [False,True]:
        assert all(step(step(i,sex),sex)==i for i in range(12))
    for k in [5,7]:
        assert all((i+2*k)%12 != i for i in range(12))
    for c in [wu,teng]:
        print(c,[sorted(hits(c,x)) for x in (male,female,harms,joins)])
    assert hits(wu,male)=={'年月','日時'} and not hits(wu,harms)
    assert hits(wu,joins)=={'年時','月日'} and hits(wu,female)=={'年時'}
    assert hits(teng,male)==hits(teng,harms)=={'年月','年時','月日','日時'}
    # Fixed positions, compare two proposed explanations of both pairs.
    n=[0]*4
    for c in product(Z,repeat=4):
        a,b = ({'年月','日時'} <= hits(c,t) for t in (male,harms))
        n[2*a+b]+=1
    print(n)
    assert n==[20464,128,128,16]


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
