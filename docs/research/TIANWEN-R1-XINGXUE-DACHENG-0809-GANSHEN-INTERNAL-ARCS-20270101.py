"""Read both endpoints for all twelve houses. Mixed tables are tests only."""
from pathlib import Path
import sys
from itertools import accumulate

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



# 子 first. Order within a palace follows the printed list, later longitude first.
HOUSES = '子丑寅卯辰巳午未申酉戌亥'
QUARTERS = [126,111,114,118,123,120,120,110,112,110,128,130]
LABELS = '壬癸艮甲乙巽丙丁坤庚辛乾'
MARKS = ['危女','牛斗','箕尾','心氐','亢軫','軫翼',
         '張柳','鬼井','井畢','畢胃','婁奎','壁室']
DEGREES = [(6,8),(2,10),(6,9),(0,7),(3,16),(1,4),
           (1,11),(1,15),(2,13),(0,11),(7,9),(2,4)]


def distances(values, shift=0):
    zero = dict(zip(NAMES, accumulate(ARC,initial=0)))
    bounds = {h:zero[n]+v for h,n,v in zip(PALACES,MARKERS,values)}
    positions = {}
    for i,h in enumerate(HOUSES):
        lo,hi = bounds[h],bounds[HOUSES[i-1]]
        width = (hi-lo)%sum(ARC)
        a,b = [zero[m]+(max(0,d+shift))*10000 for m,d in zip(MARKS[i],DEGREES[i])]
        left,right = (hi-a)%sum(ARC),(b-lo)%sum(ARC)
        assert left+right < width
        assert left+right+(a-b)%sum(ARC) == width
        positions[h] = left,right
    return positions


def inside(widths, h, shift):
    # From the second named mark to the first in the forward mansion order.
    j = HOUSES.index(h)
    later,earlier = MARKS[j]
    x,y = DEGREES[j]
    i = NAMES.index(earlier)
    dist = -(y+shift)*10000
    while NAMES[i] != later:
        dist += widths[NAMES[i]]
        i = (i+1)%28
    return dist+(x+shift)*10000


def run():
    assert sum(QUARTERS) == 1422
    assert len(set(LABELS)) == 12 and len(set(LABELS) & set('甲乙丙丁戊己庚辛壬癸')) == 8
    for i in (0,1):
        assert sum(QUARTERS)-6+8*i < 1461
    for name,table in [('M',MING),('Q',QING),('diagram',CHART)]:
        for shift in (0,-1):
            data = distances(table,shift)
            assert len(data)*2 == 24
            print(name,shift,'24 inside',min(min(v) for v in data.values()))
    exact = dict(zip(NAMES,ARC))
    song = {'翼':190000,'柳':140000,'星':70000,'奎':175000}
    for h,edge,expected in [('巳',80000,(170900,160000)),
                             ('午',75000,(93100,110000)),
                             ('戌',80000,(158700,155000))]:
        middle = QUARTERS[HOUSES.index(h)]*2500-2*edge
        for shift in (0,-1):
            assert tuple(inside(t,h,shift) for t in (exact,song)) == expected
        print(h, 'target',middle,'computed',expected,'residuals',
              [v-middle for v in expected])
        assert middle not in expected
    # Extending an edge by no more than a degree at BOTH ends is still
    # insufficient for 午. This is a sensitivity test, not a correction.
    assert max(93100,110000)+2*10000 < 150000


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
