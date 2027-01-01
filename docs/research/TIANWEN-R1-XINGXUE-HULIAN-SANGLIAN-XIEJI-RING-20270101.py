"""星学大成岁表与两部历书。各列分别摘录，不靠同栏词生成实测曜。"""
import sys
from pathlib import Path
from itertools import product

Z = '子丑寅卯辰巳午未申酉戌亥'
R = '土土木火金水陽陰水金火木'
KAO = '申酉戌巳午未寅卯辰亥子丑'  # 0811:41正文
XIE = '申酉戌巳午未寅卯辰亥子丑'  # 0811:231正文
RING = '子申 丑酉 寅戌 卯巳 辰午 巳未 午寅 未卯 申辰 酉亥 戌子 亥丑'.split()
# 0809:346下至348下。摘录廉所在栏的邻字、栏首曜。
NEAR = '虎虎虎喪喪喪虎虎虎喪喪喪'
STAR = '水金火水陽陰木火金木土土'


def run():
    direct = dict(RING)
    inverse = {b:a for a, b in RING}
    assert len(direct) == len(inverse) == 12
    assert ''.join(direct[z] for z in Z) == KAO == XIE
    backwards = ''.join(inverse[z] for z in Z)
    to_star = lambda s: ''.join(R[Z.index(z)] for z in s)
    score = lambda a,b: sum(x == y for x,y in zip(a,b))
    assert score(backwards, KAO) == score(to_star(backwards), STAR) == 0
    print('反读', backwards, '合支', score(backwards, KAO),
          '合曜', score(to_star(backwards), STAR))
    assert to_star(KAO) == STAR
    # 0811:232按语另列六年一组。0811:41白虎岁后四辰、丧门岁前二辰。
    assert set('子丑寅午未申') == set(Z) - set('卯辰巳酉戌亥')
    for y, z in enumerate(Z):
        assert NEAR[y] == ('虎' if z in '子丑寅午未申' else '喪')
        assert Z[(y + (8 if NEAR[y] == '虎' else 2)) % 12] == KAO[y]
        assert R[(y+8) % 12] != R[(y+2) % 12]
    # 只给曜名，穷举全部支位解。再分别约束为置换、二选一。
    choices = [[z for z,r in zip(Z,R) if r==star] for star in STAR]
    candidates = [''.join(row) for row in product(*choices)]
    perm = [s for s in candidates if len(set(s))==12]
    constrained = [s for s in candidates if all(
        (Z.index(z)-y)%12 in (2,8) for y,z in enumerate(s))]
    assert (len(candidates), len(perm), constrained) == (1024,32,[KAO])
    scores = [score(STAR, R[k:]+R[:k]) for k in range(12)]
    assert max(scores) == 6 and [k for k,x in enumerate(scores) if x == 6] == [2,8]
    print('固定偏移', scores, '无约束、置换、二择一', len(candidates), len(perm), constrained)


def verify_scans(folder):
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        if tag in ('sk809', 'sk811'):
            data = (folder / (tag+'.djvu')).read_bytes()
            assert len(data) == book['bytes']
            assert sha256(data).hexdigest() == book['source_sha256']
            assert data[12:20] == b'DJVMDIRM'
            assert int.from_bytes(data[25:27], 'big') == book['pages'] == {'sk809':876,'sk811':1028}[tag]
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
