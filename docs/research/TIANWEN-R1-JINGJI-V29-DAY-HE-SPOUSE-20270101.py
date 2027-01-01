from pathlib import Path
import sys
from itertools import product

S, B = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
g, h, l, t = [{frozenset(x) for x in words.split()} for words in (
    '寅申巳亥 子午卯酉 辰戌丑未', '甲己 乙庚 丙辛 丁壬 戊癸',
    '子丑 寅亥 卯戌 辰酉 巳申 午未', '申子辰 亥卯未 寅午戌 巳酉丑')]


def flags(a, b):
    p = frozenset((a[1], b[1]))
    return (any(p <= row for row in g), frozenset((a[0], b[0])) in h,
            p in l, len(p)==2 and any(p < row for row in t))


def run():
    cycle = [S[i%10]+B[i%12] for i in range(60)]
    assert len(set(cycle)) == 60
    pairs = {(a,b):flags(a,b) for a,b in product(cycle, repeat=2)}
    for (a,b), f in pairs.items():
        i,j = B.index(a[1]),B.index(b[1])
        assert f == ((i-j)%3==0, (S.index(a[0])-S.index(b[0]))%10==5,
                     (i+j)%12==1, (i-j)%4==0 and i!=j)
    A,H,L,T = [{k for k,v in pairs.items() if v[i]} for i in range(4)]
    assert list(map(len,(pairs,A,H,L,T))) == [3600,1200,360,300,600]
    assert not A&T and not H&T and not L&T
    assert list(map(len,(A&H,A&L,A&H&L,A&(H|L|T),A-(H|L|T)))) == [120,100,20,200,1000]
    assert {a[1]+b[1] for a,b in A&L} == {'寅亥','亥寅','巳申','申巳'}
    assert ('甲子','己卯') in (A&H)-L and ('甲寅','乙亥') in (A&L)-H
    assert ('甲寅','己亥') in A&H&L and ('甲子','丙午') in A-(H|L|T)
    print('3600 pairs, same class 1200, stem only 100, six only 80, both 20, trine overlap 0')
    if '--engine' in sys.argv:
        from fortune_training.bazi_chart import relations as rel
        assert h==set(rel._STEM_COMBINATIONS)
        assert l==set(rel._BRANCH_SIX_HARMONY)
        assert t==set(rel._BRANCH_TRINES)
        print('read-only 5/6/4 tables matched')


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
