"""Keep stem, branch and whole-pillar readings separate."""
from collections import defaultdict
from pathlib import Path
import sys

G, B, E = '甲乙丙丁戊己庚辛壬癸','子丑寅卯辰巳午未申酉戌亥','木火土金水'
C = tuple(G[i%10]+B[i%12] for i in range(60))
N = {p:'金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水'[i//2]
     for i,p in enumerate(C)}
STEM = dict(zip(G,'木木火火土土金金水水'))
BRANCH = dict(zip(B,'水土木木土火火土金金土水'))
BIRTH = dict(zip(E,'亥寅申巳申'))
PHASES = '長生 沐浴 冠帶 臨官 帝旺 衰 病 死 墓 絕 胎 養'.split()


def phase(p):
    return PHASES[(B.index(p[1])-B.index(BIRTH[N[p]]))%12]


def run():
    same, parents, rows = [],[],defaultdict(list)
    for p in C:
        g,b,n = STEM[p[0]],BRANCH[p[1]],N[p]
        if g==b:
            same.append(p)
            k=(E.index(n)-E.index(g))%5
            rows[k].append(p)
            if k==1:
                parents.append(p)
        if p in ('壬子','甲寅','乙卯','庚申','辛酉','丁巳','丁亥','丙午'):
            print(p,g,b,n,phase(p))
    assert len(same)==12
    assert rows[0]==['癸亥']
    assert rows[1]==parents==['壬子','丁巳']
    assert set(rows[2])=={'庚申','辛酉'}
    assert set(rows[3])=={'戊辰','戊戌','丙午'}
    assert set(rows[4])=={'己丑','甲寅','乙卯','己未'}
    assert [p for p in C if STEM[p[0]]==BRANCH[p[1]]=='火']==['丙午','丁巳']
    assert [p for p in parents if phase(p)=='絕']==['丁巳']
    assert N['丁亥']==N['丁巳']=='土'
    assert phase('丁亥')=='臨官' and phase('壬子')=='沐浴'
    assert phase('甲寅')=='病' and phase('乙卯')=='死'
    assert sorted(p for p in same if STEM[p[0]]=='木')==sorted(['甲寅','乙卯'])
    assert all((E.index('土')-E.index(STEM[p[0]]))%5==2 for p in ('甲寅','乙卯'))
    print(dict(sorted(rows.items())))
    print('PASS')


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
