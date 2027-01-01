"""Test the four lists without silently replacing 丁亥."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

ELEMENTS = "金水土木火"
BRANCH = "子丑寅卯辰巳午未申酉戌亥"
CYCLE = ["甲乙丙丁戊己庚辛壬癸"[i%10]+BRANCH[i%12] for i in range(60)]
NA = {p:"金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"[i//2]
      for i,p in enumerate(CYCLE)}
BY_PAIR = {(e,p[1]):p for p,e in NA.items()}
PHASE = {"死":7, "絕":9, "生":0, "墓":8}
GUANGXIN = {
    "死":"甲子 乙卯 己卯 壬午 丁酉",
    "絕":"壬寅 癸巳 丁亥 庚申 乙亥",
    "生":"丙寅 辛巳 甲申 戊申 己亥",
    "墓":"乙丑 壬辰 丙辰 癸未 甲戌",
}
PARALLEL = {
    "死":"乙卯 丁酉 壬午 甲子 己卯",
    "絕":"癸巳 乙亥 庚申 壬寅 丁巳",
    "生":"甲申 丙寅 己亥 辛巳 戊申",
    "墓":"壬辰 甲戌 癸未 乙丑 丙辰",
}


def index(rows):
    result = {}
    for stage,line in rows.items():
        pillars = line.split()
        assert len(pillars)==5 and set(NA[p] for p in pillars)==set(ELEMENTS)
        result[stage] = {NA[p]:p for p in pillars}
    return result


def generated(e,base,step):
    return {stage:BY_PAIR[e,BRANCH[(base+step*n)%12]] for stage,n in PHASE.items()}


def run():
    assert len(BY_PAIR)==60
    gx, other = index(GUANGXIN), index(PARALLEL)
    assert [''.join(row.keys()) for row in gx.values()] == [
        '金水土木火','金水土木火','火金水土木','金水土木火']
    mismatch = [(s,e,gx[s][e],other[s][e]) for s in PHASE for e in ELEMENTS
                if gx[s][e]!=other[s][e]]
    assert mismatch==[('絕','土','丁亥','丁巳')]
    # The full seal-store list occurs in two of the examined witnesses.
    assert len("壬辰水甲戌火癸未木乙丑金丙辰土此五行之印庫也") == 22
    print("parallel delta", mismatch)
    for e in ELEMENTS:
        rows = []
        for a,d in product(range(12),(1,-1)):
            sample = generated(e,a,d)
            score = sum(gx[s][e]==sample[s] for s in PHASE)
            rows.append((score,BRANCH[a],d))
        top=max(x[0] for x in rows)
        best=[x for x in rows if x[0]==top]
        print(e,best,sorted(Counter(x[0] for x in rows).items()))
        assert best==[(3 if e=='土' else 4,dict(zip(ELEMENTS,'巳申申亥寅'))[e],1)]
    water = generated('土',8,1)
    fire = generated('土',2,1)
    assert list(water.values())==['己卯','丁巳','戊申','丙辰']
    assert list(fire.values())==['己酉','丁亥','戊寅','丙戌']
    assert all((CYCLE.index(water[s])-CYCLE.index(fire[s]))%60==30 for s in PHASE)
    assert sum(gx[s]['土']==fire[s] for s in PHASE)==1
    assert all(gx[s]['土'][0]==water[s][0]==fire[s][0] for s in PHASE)
    print("earth if started at 申 / 寅",water,fire)
    # Withhold 絕 entirely, then infer a common rotation from 死、生、墓.
    models = [(a,d) for a,d in product(range(12),(1,-1))
              if all(generated('土',a,d)[s]==gx[s]['土'] for s in ('死','生','墓'))]
    assert models==[(8,1)]
    assert generated('土',*models[0])['絕']=='丁巳'
    assert (BRANCH.index('亥')-BRANCH.index('申'))%12 == 3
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
