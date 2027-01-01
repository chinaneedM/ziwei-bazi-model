"""夹禄乡与窠。干、支以零起数，月份由寅起，子丑不回绕作本岁最初两月。"""
from pathlib import Path
import sys

G, Z = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
LU = dict(zip(G, '寅卯巳午巳午申酉亥子'))
XIANG = dict(zip(G,'卯丑 寅辰 辰午 巳未 辰午 巳未 未酉 申戌 戌子 亥丑'.split()))
KE = {'未':'丁己庚','辰':'丙戊乙','戌':'辛壬','丑':'癸甲'}


def sides(center):
    i = Z.index(center)
    return Z[i-1], Z[(i+1)%12]


def derive(g, z, month):
    j = Z.index(z)
    step = j + (12 if month and j<2 else 0)
    first = (2*G.index(g)+step)%10
    return G[first]+z


def run():
    assert all(set(XIANG[g])==set(sides(LU[g])) for g in G)
    pockets = {k:{g for g in G if k in XIANG[g]} for k in Z}
    for k in Z:
        assert pockets[k]=={g for g in G if LU[g] in sides(k)}
        print(k, ''.join(g for g in G if g in pockets[k]))
    assert all(pockets[k]==set(v) for k,v in KE.items())
    assert [k for k in Z if len(pockets[k])>=2]==list('丑辰巳午未戌')
    assert [k for k in Z if {LU[g] for g in pockets[k]}==set(sides(k))]==list('丑辰未戌')
    assert set().union(*map(set,KE.values()))==set(G) and sum(map(len,KE.values()))==10
    pairs = {k:[a+b for a in G for b in G if (LU[a],LU[b])==sides(k)] for k in KE}
    print('opposite flanks, not a reading of required stem count',pairs)
    assert sum(map(len,pairs.values()))==6
    cycle = {G[i%10]+Z[i%12] for i in range(60)}
    ordered = [(g+a,g+b) for g,v in XIANG.items() for a,b in (v,v[::-1])
               if g+a in cycle and g+b in cycle]
    assert len(ordered)==12
    for month in (False,True):
        selected = {a+b for a,b in ordered if derive(a[0],b[1],month)==b}
        assert selected == set('丁巳丁未 戊辰戊午 己未己巳 癸丑癸亥'.split()) | {
            '壬戌壬子' if month else '癸亥癸丑'}
        print('YM' if month else 'DH', sorted(selected))
        assert derive('己','巳',month)=='己巳'
        assert derive('丁','未',month)=='丁未'
        assert derive('辛','丑',month)==('辛丑' if month else '己丑')
    assert set(sides('寅'))==set('丑卯') and XIANG['辛']=='申戌'
    assert set(sides('午'))==set('巳未') and LU['己']==LU['丁']=='午'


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
