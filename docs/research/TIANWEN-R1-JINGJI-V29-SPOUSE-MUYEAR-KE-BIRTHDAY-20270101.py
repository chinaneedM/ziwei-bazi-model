from pathlib import Path
import sys
from itertools import product

S, B = '甲乙丙丁戊己庚辛壬癸','子丑寅卯辰巳午未申酉戌亥'
C = [S[i%10]+B[i%12] for i in range(60)]
N = dict(zip(C, (x for x in '金火木土金 火水土金木 水土火木水 金火木土金 火水土金木 水土火木水'.replace(' ','') for _ in range(2)),strict=True))
G = {x:'木木火火土土金金水水'[S.index(x[0])] for x in C}
Z = {x:'水土木木土火火土金金土水'[B.index(x[1])] for x in C}
K = dict(zip('木火土金水','土金水木火'))
I = {v:k for k,v in K.items()}


def run():
    assert len(N)==60 and all(list(N.values()).count(x)==12 for x in K)
    assert {x:N[x] for x in C if x.endswith('巳')} == dict(己巳='木',辛巳='金',癸巳='水',乙巳='火',丁巳='土')
    assert {x for x in C if x[1]=='巳' and I[N[x]]=='金'} == {'己巳'}
    assert {x for x in C if x[1]=='巳' and I[G[x]]=='金'} == {'乙巳'}
    assert (K[N['甲子']], K[N['甲戌']], I[N['甲子']]) == ('木','金','火')
    assert (K[G['甲子']], K[G['甲戌']], I[G['甲子']]) == ('土','土','金')
    assert K[K['木']]=='水' and K['木']=='土'
    assert (I[N['乙巳']], I[G['己巳']]) == ('水','木')
    # Forward life stages as a conditional control, month 1 = 寅.
    birth = dict(金='巳',水='申',木='亥')
    tomb = {k:B[(B.index(v)+8)%12] for k,v in birth.items()}
    assert tomb == dict(金='丑',水='辰',木='未')
    assert tomb['金']==B[(12+1)%12]
    labels = set(product(C,repeat=2))
    def edges(table):
        return {(y,d) for y,d in labels if K[table[y]]==table[d]}
    a,b,c = map(edges,(N,G,Z))
    assert not any((d,y) in a for y,d in a)
    assert not a & {(y,d) for y,d in labels if N[y]==N[d]}
    assert list(map(len,(a,b,c,a&b,a&c,b&c,a&b&c,a|b|c))) == [720,720,700,128,140,140,24,1756]
    assert ('甲子','癸未') in a-(b|c)
    assert ('甲子','戊寅') in b-(a|c)
    assert ('甲子','庚午') in c-(a|b)
    print('N G Z NG NZ GZ NGZ union',list(map(len,(a,b,c,a&b,a&c,b&c,a&b&c,a|b|c))))
    for one, other in ((a,b|c),(b,a|c),(c,a|b)):
        y,d = min(one-other,key=lambda q:(C.index(q[0]),C.index(q[1])))
        print(y,d,*(t[y]+t[d] for t in (N,G,Z)))
    if '--engine' in sys.argv:
        from fortune_training.ziwei_chart.registries import NAYIN_PAIRS
        assert [v for _,v in NAYIN_PAIRS] == [N[x] for x in C[::2]]
        print('read-only 30 pairs matched')


def verify_scans(folder):
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        assert tag in ('jq4','jjTW','jn6','jc5','jk5')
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
    for arg in sys.argv[1:]:
        if arg != '--engine':
            verify_scans(Path(arg))
