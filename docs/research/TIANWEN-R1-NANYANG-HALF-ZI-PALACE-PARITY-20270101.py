"""南阳堂卷三、五的条件检验。仅用普通月序与支名，不产生时钟映射。"""
from pathlib import Path
from itertools import product
from collections import defaultdict
import sys

Z = '子丑寅卯辰巳午未申酉戌亥'
GROUPS = ('寅午戌申子辰', '巳酉丑亥卯未')


def walk(month, hour):
    # “寅上起正月”，本月宫起子，含起点。
    base = '寅卯辰巳午未申酉戌亥子丑'[month-1]
    life = body = base
    for _ in range(Z.index(hour)):
        life = Z[Z.index(life)-1]
        body = Z[(Z.index(body)+1)%12]
    return life, body


def matches(hour, life):
    return any(hour in g and life in g for g in GROUPS)


def run():
    assert set(''.join(GROUPS))==set(Z) and all(len(g)==6 for g in GROUPS)
    assert [walk(1,h) for h in '子丑寅']==[('寅','寅'),('丑','卯'),('子','辰')]
    hits, inverse = [], defaultdict(list)
    for month, hour in product(range(1,13), Z):
        life, body = walk(month,hour)
        pair = tuple(Z[(month+1+s*Z.index(hour))%12] for s in (-1,1))
        assert (life,body)==pair
        assert matches(hour,life) == bool(month%2)
        assert matches(life,body)
        inverse[pair].append((month,Z.index(hour)))
        hits.append(matches(hour,life))
    assert len(hits)==144 and sum(hits)==72 and len(inverse)==72
    for options in inverse.values():
        (m,h),(n,k) = options
        assert n-m==6 and (k-h)%12==6
    for change,expected in [(-1,(0,10)),(0,(1,11)),(1,(2,0))]:
        for m in range(1,13):
            n = (m-1+change)%12+1
            a,b = walk(m,'子'),walk(n,'亥')
            delta = tuple((Z.index(y)-Z.index(x))%12 for x,y in zip(a,b))
            assert delta==expected
            assert (matches('子',a[0])==matches('亥',b[0]))==(change==0)
            assert a[0]==a[1] and b[0]!=b[1]
            assert (Z.index(b[1])-Z.index(b[0]))%12==10
        print('nominal month shift',change,'delta mod 12',expected)
    assert walk(1,'亥') == ('卯','丑')
    assert walk(12,'亥') == ('寅','子')
    print('same group',sum(hits),'of',len(hits),'pairs',len(inverse))
    print('子', [(m,''.join(walk(m,'子'))) for m in range(1,13)])
    print('亥', [(m,''.join(walk(m,'亥'))) for m in range(1,13)])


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
        assert tag=='nyp'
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
