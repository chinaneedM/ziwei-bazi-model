from pathlib import Path
import sys


def ganzhi(y):
    return '甲乙丙丁戊己庚辛壬癸'[(y-4)%10]+'子丑寅卯辰巳午未申酉戌亥'[(y-4)%12]


def candidates(year, age):
    return {'nominal': year-age+1, 'before': year-age-1, 'after_or_on': year-age}


def run():
    # Subsequent name headings on each spread, starting with p101 left.
    later = [2,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,2]
    assert len(later)==119-101+1 and 323-sum(later)==251
    record = candidates(1568,29)
    report = candidates(1609,73)
    assert set(record.values()).isdisjoint(report.values())
    assert min(record.values()) > max(report.values()) == 1537
    assert 73-29-(1609-1568)==3
    assert 1568-1537-1==30 and 1568-1537+1==32
    assert 1540+73-1==1612
    assert [y for y in range(1565,1569) if candidates(y,29)['nominal']==1537]==[1565]
    assert [ganzhi(y) for y in range(1535,1541)]==['乙未','丙申','丁酉','戊戌','己亥','庚子']
    print('rank',323-sum(later),'1568',record,'1609 conditional',report)
    print('PASS: ordinary birthday/age conventions alone do not reconcile the records')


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
        assert tag in ('nyp','mz73','cx73','pei73')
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
