"""Do not mix the printed total, an allocation, and the chart legend."""
from fractions import Fraction as F
from pathlib import Path
import sys

BOUNDARIES = [
    ('子','女',1,None,38), ('亥','危',12,64,91), ('戌','奎',1,73,63),
    ('酉','胃',3,74,56), ('申','畢',6,88,5), ('未','井',9,34,94),
    ('午','柳',3,86,80), ('巳','張',14,36,6), ('辰','軫',10,7,97),
    ('卯','氐',1,14,52), ('寅','尾',3,1,15), ('丑','斗',3,76,85)]
SONG = dict(zip('子亥戌酉申未午巳辰卯寅丑', [1,12,1,3,6,8,3,14,9,1,3,3]))


def units(d,f,s):
    assert 0 <= f < 100 and 0 <= s < 100
    return d*10000 + f*100 + s


def run():
    total = units(365,20,50)
    ziwu = units(30,43,80)
    rest = units(30,43,79)
    chart = units(365,25,0)
    group = 2*ziwu + 10*rest
    assert (total, group, chart) == (3652050,3652550,3652500)
    assert (group-total, group-chart, chart-total) == (500,50,450)
    assert group-2 == 12*rest and group+10 == 12*ziwu
    assert [divmod(n,12) for n in (total,group,chart)] == [
        (304337,6),(304379,2),(304375,0)]
    assert F(365)+F(3,12) == F(chart,10000)
    for ke, expected in ((100,F(36524,100)), (96,F(36525,100))):
        assert 12*(30+F(5,12)+F(2,ke)) == expected
    assert len(set(b for b,*_ in BOUNDARIES)) == len(BOUNDARIES) == 12
    assert len(set(s for _,s,*_ in BOUNDARIES)) == 12
    # Only compare the explicit degree. No imputation of a missing fen column.
    mismatch = [(b,m,d,SONG[b]) for b,m,d,f,s in BOUNDARIES if d != SONG[b]]
    assert mismatch == [('未','井',9,8),('辰','軫',10,9)]
    print('printed total / allocation / chart in 1e-4 du', total,group,chart)
    print('whole-degree mismatch',mismatch)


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
