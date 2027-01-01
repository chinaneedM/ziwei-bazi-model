"""Manual readings of the Mawei sequence. No modern civil-day conversion."""
from pathlib import Path
import sys

C = ["甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12] for i in range(60)]


def run():
    def year(n):
        return C[(n-4)%60]
    def date(gz):
        return 1+(C.index(gz)-C.index("癸未"))%60
    order = "甲午 乙未 丙申 丁酉 戊戌 丙辰".split()
    assert [date(x) for x in order]==[12,13,14,15,16,34]
    assert [C[(C.index("乙未")+n)%60] for n in [1,2]]==['丙申','丁酉']
    assert [z for z in C if z[0]=='丙' and date('乙未')<date(z)<date('戊戌')]==['丙申']
    assert year(756)=='丙申'
    births = {756-38+1,756-38,756-38-1}
    assert {year(y) for y in births}=={'己未','戊午','丁巳'}
    assert year(724)=='甲子' and year(763)=='癸卯'
    assert 763-724+1==40 and 756-724+1==33
    assert year(756-40+1)=='丁巳'
    assert [y for y in range(700,781) if year(y)=='甲子' and year(y+39)=='癸卯']==[724]
    assert all(year(y+39)!='丙申' for y in range(4,64) if year(y)=='甲子')
    print(dict(zip(order,map(date,order))))
    print('PASS: month disallows 丙辰. No move by sixty years reconciles the chart with 756.')


def verify_scans(folder):
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        if tag.endswith(('.jpg','.webp','.json')):
            data = (folder/tag).read_bytes()
            assert len(data)==book['bytes'] and sha256(data).hexdigest()==book['sha256']
            if tag.endswith('.json'):
                canvases = json.loads(data)['sequences'][0]['canvases']
                assert len(canvases)==book['count']
                for row in book['canvases']:
                    c = canvases[row['canvas']-1]
                    assert c['@id']==row['id']
                    assert c['images'][0]['resource']['@id']==row['url']
            else:
                from PIL import Image
                with Image.open(folder/tag) as im:
                    assert list(im.size)==book['wh']
                    im.verify()
            print(tag, 'verified')
            continue
        if tag in ('jt80', 'jx80'):
            data = (folder / (tag+'.djvu')).read_bytes()
            assert len(data) == book['bytes']
            assert sha256(data).hexdigest() == book['source_sha256']
            assert data[12:20] == b'DJVMDIRM'
            assert int.from_bytes(data[25:27], 'big') == book['pages'] == {'jt80':126,'jx80':173}[tag]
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
