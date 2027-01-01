from pathlib import Path
import sys

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"


def palace(month, hour):
    at = 2+month-1
    return BRANCHES[(at-hour)%12]+BRANCHES[(at+hour)%12]


def run():
    # Conditions on the observed 午 palace, not a general natal calculator.
    years = [STEMS[i%10]+BRANCHES[i%12] for i in range(60)]
    lu = "寅卯巳午巳午申酉亥子"
    wu = "庚壬甲丙戊"  # 寅 stem + 4 at 午
    water = dict(zip("庚壬甲丙戊", "土木金水火"))
    assert all(STEMS[(STEMS.index(t)+4)%10]==w for t,w in zip("丙戊庚壬甲",wu))
    l = {y for y in years if lu[STEMS.index(y[0])]=='午'}
    w = {y for y in years if water[wu[STEMS.index(y[0])%5]]=='水'}
    dragon = {y for y in years if (4+BRANCHES.index(y[1]))%12==1}
    phoenix = {y for y in years if (10-BRANCHES.index(y[1]))%12==1}
    same = {b for i,b in enumerate(BRANCHES) if (4+i)%12==(10-i)%12}
    assert same==set('卯酉') and dragon==phoenix
    assert (len(l),len(w),len(l&w),len(dragon))==(12,12,6,5)
    assert {y[0] for y in l&w}=={'丁'} and l&w&dragon=={'丁酉'}
    assert l&w&{y for y in years if y[1] in same}=={'丁卯','丁酉'}
    print('stem tests',sorted(l&w),'branch tests',sorted(dragon),'joint',l&w&dragon)
    for y in range(1535,1541):
        name=years[(y-4)%60]
        i=STEMS.index(name[0])
        print(y,name,wu[i%5]+'午',water[wu[i%5]],lu[i],
              BRANCHES[(4+BRANCHES.index(name[1]))%12],BRANCHES[(10-BRANCHES.index(name[1]))%12])
    mh = {(m,h) for m in range(1,13) for h in range(12) if palace(m,h)=='午辰'}
    assert mh=={(4,11),(10,5)}
    assistants = {m for m in range(1,13) if (4+m-1)%12==(10-m+1)%12==7}
    literary = {h for h in range(12) if (10-h)%12==11 and (4+h)%12==3}
    assert assistants=={4} and literary=={11}
    assert palace(4,0)=='巳巳'
    # Water bureau p169: paired days 丑/寅, 寅/卯, 卯/辰, ... with wrap.
    days = [d for d in range(1,31) if (1+d//2)%12==3]
    assert days==[4,5,28,29]
    print('PASS: 午辰',sorted(mh),'left/right',assistants,'昌曲',literary,'water 卯',days)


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
