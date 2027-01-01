"""Separate the inferred pillar from the additional home-seal comparison."""
from pathlib import Path
import sys

G, B = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
C = [G[i%10]+B[i%12] for i in range(60)]
NA = {p:'金火木土金火水土金木水土火木水'[i//2%15] for i,p in enumerate(C)}
SEALS = {'乙丑':'金','癸未':'木','壬辰':'水','甲戌':'火','丙辰':'土'}
V6 = set('甲戌 乙丑 壬辰 癸未'.split())


def generated(anchor,branch,month):
    g = G.index(anchor[0])%5
    first = ('丙戊庚壬甲' if month else '甲丙戊庚壬')[g]+('寅' if month else '子')
    return C[(C.index(first)+(B.index(branch)-(2 if month else 0))%12)%60]


def run():
    assert set(SEALS)-V6=={'丙辰'} and V6<set(SEALS)
    assert all(NA[k]==v for k,v in SEALS.items())
    required = {
        '乙丑': ('甲子 甲午', '癸卯 癸酉'), '癸未': ('庚寅 庚申',)*2,
        '壬辰': ('丙子 丙午',)*2, '甲戌': ('甲戌 己丑 甲辰 己未',)*2,
        '丙辰': ('戊寅 戊申',)*2}
    for k,v in SEALS.items():
        for m in (False,True):
            candidates = [a for a in C if generated(a,k[1],m)==k]
            home = [a for a in candidates if NA[a]==v]
            assert len(candidates)==12 and len([a for a in C if NA[a]==v])==12
            assert set(home)==set(required[k][m].split())
            print(k,v,'YM' if m else 'DH',''.join(dict.fromkeys(a[0] for a in candidates)),home)
    bing = [a for a in C if a[0]=='丙']
    assert all([generated(a,z,m) for z in '卯辰巳']==['辛卯','壬辰','癸巳']
               for a in bing for m in (False,True))
    assert {a for a in bing if NA[a]=='水'}=={'丙子','丙午'}
    for m in (False,True):
        assert generated('戊寅','辰',m)=='丙辰'
        assert generated('丙寅','辰',m)=='壬辰' and NA['丙寅']=='火'
        assert NA['甲申']=='水' and generated('甲申','辰',m)=='戊辰'
    assert generated('甲子','丑',True)=='丁丑' and generated('癸酉','丑',False)=='癸丑'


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
