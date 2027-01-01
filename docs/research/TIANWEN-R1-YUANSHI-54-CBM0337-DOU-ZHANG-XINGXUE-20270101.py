"""Integer reconstruction of mansion table coordinates in historical units.
No use as a modern or natal chart. Widths come from the two Yuan Shi scans.
"""
from itertools import accumulate
from pathlib import Path
import sys

NAMES = '角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫'
ARC = [128700,95600,164000,54800,62700,179500,95900,
       234700,69000,111200,90075,159500,183200,93400,
       178700,123600,158100,110800,165000,500,102800,
       310300,21100,130000,63100,177900,200900,187500]
PALACES = '亥戌酉申未午巳辰卯寅丑子'
MARKERS = '危奎胃畢井柳張軫氐尾斗女'
MING = [126491,17363,37456,68805,83494,38680,152606,100797,11452,30115,37685,20638]
QING = [126491,17363,37456,68805,83494,38680,153606,100797,11452,30115,27685,20638]
# The last entry is conditional: 女一度三十八秒, no fen label seen.
CHART = [126491,17363,37456,68805,93494,38680,143606,100797,11452,30115,37685,10038]


def spans(values):
    starts = dict(zip(NAMES, accumulate(ARC, initial=0)))
    x = [starts[s]+v for s,v in zip(MARKERS,values)]
    assert all(0 <= v < ARC[NAMES.index(s)] for s,v in zip(MARKERS,values))
    lengths = [(b-a)%sum(ARC) for a,b in zip(x,x[1:]+x[:1])]
    # Check by a second route, summing partial and intervening mansions.
    for j, total in enumerate(lengths):
        k = (j+1)%12
        i = NAMES.index(MARKERS[j])
        acc = -values[j]+values[k]
        while NAMES[i] != MARKERS[k]:
            acc += ARC[i]
            i = (i+1)%28
        assert acc == total > 0
    assert sum(lengths) == sum(ARC)
    return lengths


def delta(a,b,labels):
    return {p:y-x for p,x,y in zip(labels,a,b) if x != y}


def run():
    assert len(NAMES) == len(ARC) == 28
    assert [sum(ARC[i:i+7]) for i in range(0,28,7)] == [781200,941075,839500,1090800]
    assert sum(ARC) == 3652575
    assert delta(MING,QING,MARKERS) == {'張':1000, '斗':-10000}
    assert delta(MING,CHART,MARKERS) == {'井':10000, '張':-9000, '女':-10600}
    m,q,c = map(spans,(MING,QING,CHART))
    assert m == [326972,322393,300249,282989,286586,307026,
                 326991,322455,300163,282970,286653,307128]
    assert delta(m,q,PALACES) == {'午':1000,'巳':-1000,'寅':-10000,'丑':10000}
    assert delta(m,c,PALACES) == {'申':10000,'未':-10000,'午':-9000,
                                   '巳':9000,'丑':-10600,'子':10600}
    for row in zip(PALACES,MARKERS,m,q,c):
        print(*row)
    print('totals',sum(m),sum(q),sum(c))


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
