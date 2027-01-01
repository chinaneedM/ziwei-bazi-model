"""Square diagram: isolate printed birth labels from inferred palace positions."""
from itertools import product
from pathlib import Path
import sys

S = '紫虛貴印壽空鸞庫貫昌福祿'
B = '子丑寅卯辰巳午未申酉戌亥'
# Beginning at 子生 in the top row, follow the printed branch order.
CELLS = ('紫','祿','刑福刃','台昌鳳毛','貫異','庫杖','鸞姚','空','壽','座印龍','貴','虛')
LABEL = {c:i for i,cell in enumerate(CELLS) for c in cell}
Z = range(12)


def positions(y, m, d, h, a=1, b=1):
    # d = 0 on 初一. No crying star identified on this page.
    raw = {s:7+y-i for i,s in enumerate(S)}
    raw.update(杖=-m, 異=-m-1, 毛=-m-2, 刃=-m-3, 姚=1+m, 刑=9+m,
               台=10+m+a*d, 座=4+m+b*d, 龍=4+h, 鳳=10-h)
    return {s:p%12 for s,p in raw.items()}


def run():
    ref = positions(0,0,0,0)
    assert len(LABEL)==sum(map(len,CELLS))==22 and LABEL.keys()==ref.keys()
    transforms = [(r,t) for r,t in product((1,-1),Z)]
    def fit(items,target=ref):
        return sorted([(sum((r*LABEL[c]+t)%12==target[c] for c in items),r,t)
                       for r,t in transforms], reverse=True)
    for part in [S, '杖異毛刃姚刑', '台座龍鳳', LABEL]:
        best = fit(part)
        assert best[0] == (len(part),1,7)
        print(len(part),best[:2])
    assert fit('台座龍鳳')[:2] == [(4,1,7),(4,-1,1)]
    assert fit(LABEL)[1][0]<22
    assert fit('杖異毛刃姚刑')[1][0]<6
    assert set(ref[c]-LABEL[c] for c in ref) <= {-5,7}
    assert all((LABEL[c]+7)%12 == ref[c] for c in LABEL)
    assert [ref[c] for c in '台座龍鳳']==[10,4,4,10]
    assert LABEL['台']==B.index('卯') and ref['台']==B.index('戌')
    assert {i for i,c in enumerate(S) if LABEL[c]==(-i)%12}==set(Z)
    # Remove reference-date assumptions. The main ring fixes t once y is given.
    for a,b in product((1,-1),repeat=2):
        solutions = set()
        for y,m,d,h in product(Z,Z,range(30),Z):
            t=(7+y)%12
            curr=positions(y,m,d,h,a,b)
            if all((LABEL[c]+t)%12==curr[c] for c in '杖姚台座龍鳳'):
                assert all((LABEL[c]+t)%12==curr[c] for c in LABEL)
                solutions.add((y,m,d+1,h,t))
        assert solutions == {(v,v,d,v,(7+v)%12) for v in (0,6) for d in (1,13,25)}
    print('All four day-direction pairs:', sorted(solutions))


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
