from pathlib import Path
import sys


CYCLE = ['甲乙丙丁戊己庚辛壬癸'[i%10]+'子丑寅卯辰巳午未申酉戌亥'[i%12] for i in range(60)]
Z = '子丑寅卯辰巳午未申酉戌亥'


def major(age, first=1, start=2):
    return Z[(7+first+(age-start)//10)%12]


def minor(age):
    return Z[(10+age-1)%12]


def run():
    birth, death = (CYCLE.index(k) for k in ('壬辰','己酉'))
    assert (death-birth)%60==17==(78-1)%60
    assert Z[(2+5-1-11)%12]+Z[(2+5-1+11)%12]=='未巳'
    assert Z[(7-5)%12]=='寅' and minor(78)=='卯'
    assert all(major(a)=='卯' for a in range(72,82))
    assert [major(78,0),major(78,1)]==['寅','卯']
    assert [s for s in range(1,11) if major(78,1,s)=='寅']==[9,10]
    # Joint period of year (60), ten-year palaces (120), annual palaces (12).
    ages=[a for a in range(2,122) if (birth+a-1)%60==death]
    assert ages==[18,78]
    assert [(major(a),minor(a)) for a in ages]==[('酉','卯'),('卯','卯')]
    assert [a for a in range(2,122) if major(a)=='寅' and minor(a)=='卯']==[66]
    assert CYCLE[(birth+66-1)%60]=='丁酉'
    print('age,major,minor',[(a,major(a),minor(a)) for a in [18,66,71,78]])
    assert CYCLE[(992-4)%60]=='壬辰' and 992-71+1==922
    assert CYCLE[(922-4)%60]=='壬午'
    new_moon = CYCLE.index("壬辰")
    assert [(CYCLE.index(k)-new_moon)%60+1 for k in ('乙巳','己酉')]==[14,18]
    print('PASS: 列传岁数 71, 长编卒/闻讣 14/18, chart year pair excludes the observed limits under this model')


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
