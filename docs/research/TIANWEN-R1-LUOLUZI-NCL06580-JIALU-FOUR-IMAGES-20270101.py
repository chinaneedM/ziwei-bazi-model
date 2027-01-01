"""夹禄异文对读。只检验条件，绝不由验算倒定残字。"""
from pathlib import Path
import sys
from itertools import product

S, B, LU = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥', '寅卯巳午巳午申酉亥子'
CYCLE = [S[n%10]+B[n%12] for n in range(60)]
# 巳、己按日时槽归一。方框记录需要试读的地方，不表示原件有空格。
FOUR = '戊寅日戊午時 丁巳日丁未時 己未日己巳時 壬□日壬子時 癸丑日癸亥時'.split()
XU = '戊辰日戊午時 丁巳日丁未時 己未日己巳時 壬戌日壬子時 癸丑日癸亥時'.split()


def flank(a,b):
    p = B.index(LU[S.index(a[0])])
    return a[0]==b[0] and {B.index(a[1]), B.index(b[1])} == {(p-1)%12, (p+1)%12}


def fits(a,b,mode):
    i,j = S.index(a[0]), B.index(b[1])
    if mode=='month':
        k = 2*i+2+(j-2)%12
    elif mode=='next' and j==0:
        k = 2*(i+1)
    else:
        k = 2*i+j
    return b[0] == S[k%10]


def run():
    for line in FOUR+XU:
        assert len(line)==6 and line[2]=='日' and line[5]=='時'
    assert '壬戊' not in CYCLE
    ren = [a for a in CYCLE if a[0]=='壬']
    assert len(ren)==6
    assert [a for a in ren if flank(a,'壬子')]==['壬戌']
    assert not any(fits(a,'壬子','day') for a in ren)
    assert all(fits(a,'壬子','next') for a in ren)
    wu = [(a,b) for a,b in product(CYCLE, repeat=2) if a[0]==b[0]=='戊'
          and flank(a,b) and fits(a,b,'day')]
    assert wu==[('戊辰','戊午')]
    assert not any(flank('戊寅',b) for b in CYCLE)
    # 原段内的第二个子时用作配干反证，不把夹贵混为夹禄。
    assert fits('甲寅','甲子','day') and not fits('甲寅','甲子','next')
    assert fits('庚午','丁亥','month') and fits('己未','己巳','day')
    for label,lines in [('四家条件读',FOUR), ('四库徐注',XU)]:
        pairs = [(x[:2].replace('□','戌'),x[3:5]) for x in lines]
        expected = [3,4,4] if label.startswith('四家') else [4,5,5]
        for mode,target in zip(('day','month','next'),expected):
            misses = [a+b for a,b in pairs if not (flank(a,b) and fits(a,b,mode))]
            assert 5-len(misses)==target
            assert sum(fits(a,b,mode) for a,b in pairs+[('甲寅','甲子')])==5
            print(label,mode,'同时合夹位和配干',target,'/5，未合',misses)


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
