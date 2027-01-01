"""两种文昌的同干和异干判别。数字件页位验证用可选的本地原文件。"""
import sys
from pathlib import Path

G = '甲乙丙丁戊己庚辛壬癸'
Z = '子丑寅卯辰巳午未申酉戌亥'
LU = '寅卯巳午巳午申酉亥子'
YEAR = '巳午巳午申酉亥子寅卯'  # 协纪卷35
DAY = '巳午申酉申酉亥子寅卯'   # 74216/59235 卷一，印54


def run():
    assert YEAR == ''.join(LU[(i+2)%10] for i in range(10))
    assert DAY == ''.join(Z[(Z.index(z)+3)%12] for z in LU)
    different = [g for g,a,b in zip(G,YEAR,DAY) if a!=b]
    matches = [(a,b) for a,x in zip(G,YEAR) for b,y in zip(G,DAY) if x==y]
    off = [a+b for a,b in matches if a!=b]
    assert different==['丙','丁'] and len(matches)==12
    assert off==['丙甲','丁乙','戊丙','己丁']
    print('同干异位', different, '异干同位（岁、日）', off)
    assert 1911+20==1931 and 1911+21==1932


def check_images(root):
    from hashlib import sha256
    import fitz

    def streams(tag):
        with fitz.open(root/(tag+'.pdf')) as doc:
            data = []
            for page in doc:
                im, = page.get_images()
                data.append(sha256(doc.xref_stream_raw(im[0])).digest())
            return data

    a,b,c = map(streams, ('ml59','ml42','ml74'))
    assert (len(a),len(b),len(c)) == (350,107,457)
    assert len(a+b)==len(c) and not set(a+b).intersection(c)
    assert [350+i for i in (1,2,54,106,107)]==[351,352,404,456,457]
    print('页数相加吻合，内嵌图像压缩流无相同摘要。不能据此判定印次。')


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
        check_images(Path(sys.argv[1]))
