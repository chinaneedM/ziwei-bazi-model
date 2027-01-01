"""田宅同段的候选解释。按年支与中心计数，不估计人群频率。"""
from itertools import product
from pathlib import Path
import sys

Z = '子丑寅卯辰巳午未申酉戌亥'
R = range(12)
W = (0,4,6,8)
H = {Z.index(a):Z.index(b) for a,b in
     ('子丑','寅亥','卯戌','辰酉','巳申','午未') for a,b in ((a,b),(b,a))}


def stars(y):
    p = dict(zip('紫虛貴印壽空鸞庫貫文福祿', [(7+y-i)%12 for i in R]))
    p['哭'] = H[y]
    assert (p['庫'],p['貫'],p['哭']) == (y,(y-1)%12,(1-y)%12)
    return p


def match(offsets, k=None):
    groups = [set() for _ in range(8)]
    for y,c in product(R, repeat=2):
        p = stars(y)
        zone = {(c+i)%12 for i in offsets}
        if k is not None:
            zone.add((k-c)%12)
        pair = {p['庫'],p['貫']} <= zone
        fixed = p['哭']==c
        lu = {p['祿'],p['貫']} <= zone
        conditions = (pair, pair and p['哭'] in zone, fixed and pair,
                      fixed and p['庫'] in zone, fixed and p['貫'] in zone,
                      fixed and bool({p['庫'],p['貫']} & zone),
                      lu, lu and c==p['福'])
        for group,flag in zip(groups,conditions):
            if flag:
                group.add((y,c))
    return groups


def bodies(m,d,h):
    a,b = divmod(d-1,5)
    return (-m-2*a-int(b>2 or (b==2 and h>=7)))%12


def run():
    assert len(H)==12 and all(H[H[y]]==y and H[y]!=y for y in R)
    models = [((0,),None), (W,None), ((0,),1), ((0,4,8),1), (W,1), (W+(1,11),None)]
    expected = [(0,0,0,0,2,2),(0,0,0,0,8,8),(4,4,2,12,2,12),
                (12,8,6,12,6,12),(16,10,8,12,8,12),(24,12,2,4,8,10)]
    for (offsets,k),result in zip(models,expected):
        counts = tuple(map(len,match(offsets,k)[:6]))
        print(offsets, k, counts)
        assert counts==result
    pair,triple,fixed,_,_,_,loose,anchored = match(W,1)
    assert ''.join(Z[y] for y,c in sorted(fixed)) == '丑卯辰巳未酉戌亥'
    assert triple-fixed == {(1,1),(7,7)}
    assert len(loose)==16 and len(anchored)==0
    assert {y for y,c in match(W+(1,11))[2]}=={1,7}
    # 六个无固定点的支位反射。保留原本安哭，替换的只是观察范围。
    test = [tuple(map(len,match(W,k)[:3])) for k in range(1,12,2)]
    assert test==[(16,10,8),(16,0,0),(16,10,0),(16,10,0),(16,10,0),(16,0,0)]
    print('odd k',test)
    assert {bodies(0,d,h) for d,h in product(range(1,31),R)}==set(R)
    assert set(bodies(0,6,h) for h in R)=={10}
    assert (3,10) in fixed and (3,10) not in match(W+(1,11))[2]
    assert (0,1) not in fixed and (1,0) in match((0,),1)[2]
    assert (4,9) in fixed and (4,9) not in match((0,4,8),1)[2]
    for y,c in sorted(fixed):
        print(Z[y], '哭',Z[c], '庫',Z[y], '貫',Z[(y-1)%12], '貫距',(y-1-c)%12)


def verify_scans(folder):
    import fitz
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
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
