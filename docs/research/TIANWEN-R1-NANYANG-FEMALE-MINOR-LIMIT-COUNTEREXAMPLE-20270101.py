from pathlib import Path
import sys

Z = '子丑寅卯辰巳午未申酉戌亥'
C = ['甲乙丙丁戊己庚辛壬癸'[i%10]+Z[i%12] for i in range(60)]
STARTS = {'寅午戌':'辰','申子辰':'戌','巳酉丑':'未','亥卯未':'丑'}
# printed page, birth, last year, age, observed minor, life, bureau, observed major
ROWS = [
    (491,'甲寅','辛酉',68,'酉','寅',6,'未'),
    (492,'壬戌','己丑',28,'丑','未',2,'辰'),
    (493,'甲子','癸卯',40,'午','未',5,'卯'),
    (494,'辛酉','辛巳',21,'亥','戌',3,None),
]


def locate(birth,steps,d):
    start, = (v for k,v in STARTS.items() if birth[1] in k)
    return Z[(Z.index(start)+d*steps)%12]


def run():
    assert set(''.join(STARTS))==set(Z)
    observed, rev, fwd, borrow = [], [], [], []
    for page,b,e,a,r,life,j,major in ROWS:
        delta=(C.index(e)-C.index(b))%60
        assert delta==(a-1)%60
        direction = 1 if C.index(b)%2 else -1
        observed.append(r)
        rev.append(locate(b,a-1,-1))
        fwd.append(locate(b,a-1,1))
        borrow.append(locate(b,a-1,direction))
        assert locate(b,delta,-1)==rev[-1]
        if major is not None:
            assert Z[(Z.index(life)+direction*(1+(a-j)//10))%12]==major
        print(page, 'seen/reverse/forward/major-direction',r,rev[-1],fwd[-1],borrow[-1])
    assert [''.join(l) for l in (observed,rev,fwd,borrow)]==['酉丑午亥','酉丑未亥','亥未丑卯','酉丑未卯']
    assert [sum(x==y for x,y in zip(observed,v)) for v in (rev,fwd,borrow)]==[3,0,2]
    scores = {(d,k):sum(locate(b,a-1+k,d)==r for _,b,_,a,r,*_ in ROWS)
              for d in (-1,1) for k in range(12)}
    assert max(scores.values())==3 and scores[-1,1]==1
    assert locate('甲子',40,-1)=='午' and C[(C.index('甲子')+40)%60]=='甲辰'
    assert {locate('甲子',39+60*t,-1) for t in (0,1,2)}=={'未'}
    print('PASS: best common direction and shift', [k for k,v in scores.items() if v==3])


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
