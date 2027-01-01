from pathlib import Path
import sys
from itertools import permutations, product
from collections import Counter

G = '甲乙丙丁戊己庚辛壬癸'
Z = '子丑寅卯辰巳午未申酉戌亥'
B = '卯辰午未午未酉戌子丑'
wealth = '己卯 戊辰 庚午 辛未 壬午 癸亥 乙酉 甲戌 丙子 丁丑'.split()
ghost = '辛卯 庚辰 壬午 癸未 甲午 乙未 丁酉 丙戌 戊子 己丑'.split()
chain = '庚戌 辛酉 戊午 己未 丙午 丁未 甲辰 乙卯 壬子 癸丑'.split()


def run():
    cycle = [G[i%10]+Z[i%12] for i in range(60)]
    assert all(x in cycle for x in wealth+ghost+chain)
    for data,delta in [(wealth,2),(ghost,3)]:
        pred = []
        for i,z in enumerate(B):
            stems = [g for j,g in enumerate(G) if (j//2-i//2)%5==delta]
            assert len(stems)==2
            valid = [g+z for g in stems if g+z in cycle]
            assert len(valid)==1
            pred.extend(valid)
        diff = [(G[i],x,y) for i,(x,y) in enumerate(zip(data,pred)) if x!=y]
        assert diff == ([('己','癸亥','癸未')] if data==wealth else [])
        assert sum(i%2==G.index(x[0])%2 for i,x in enumerate(data))==6
        print('predicted',pred,'residual',diff)
    assert [x for x in cycle if x[0]=='癸']==['癸酉','癸未','癸巳','癸卯','癸丑','癸亥']
    obs = ''.join(dict(chain)[g] for g in G)
    assert sorted(obs)==sorted(B)
    opts = [set(permutations([b for b in B if Z.index(b)%2==k])) for k in (0,1)]
    scores = Counter()
    best = []
    for a,b in product(*opts):
        x = ''.join(i+j for i,j in zip(a,b))
        n = sum(u==v for u,v in zip(x,B))
        scores[n]+=1
        if n==6:
            best.append(x)
    within = [x for x in best if all(sorted(x[j:j+2])==sorted(B[j:j+2])
                                     for j in range(0,10,2))]
    assert (sum(scores.values()),max(scores),len(best),within)==(3600,6,4,[obs])
    assert ''.join(G[i] for i,z in enumerate(B) if obs[i]!=z)=='甲乙庚辛'
    dist = [(cycle.index(b)-cycle.index(a))%60 for a,b in zip(chain[::2],chain[1::2])]
    assert dist==[11,1,1,11,1]
    print('legal permutations',scores,'max',sorted(best),'within',within,'steps',dist)
    rows = [chain[i] for i in (0,1,6,7)]
    # Four whole-pillar nayin labels from the sexagenary pairs.
    nayin = {46:'金',56:'木',40:'火',50:'水'}
    candidates = [
        ''.join('木火土金水'[G.index(x[0])//2] for x in rows),
        ''.join('水土木木土火火土金金土水'[Z.index(x[1])] for x in rows),
        ''.join(nayin[cycle.index(x)//2*2] for x in rows),
        ''.join('木火金水'[((Z.index(x[1])-2)%12)//3] for x in rows)]
    assert candidates==['金金木木','土金土木','金木火水','金金木木']
    print(rows,candidates)


def verify_scans(folder):
    import fitz
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        if 'decoder' in book:
            from subprocess import check_output
            path = folder / (tag + '.djvu')
            assert path.stat().st_size == book['bytes']
            assert sha256(path.read_bytes()).hexdigest() == book['source_sha256']
            assert int(check_output(['djvused',str(path),'-e','n'])) == book['pages']
            for r in book['images']:
                raw = check_output(['ddjvu','-page='+str(r['page']),'-format=pgm',str(path),'-'])
                assert (len(raw),sha256(raw).hexdigest()) == (r['pgm_bytes'],r['pgm_sha256'])
            print(tag, len(book['images']), 'verified')
            continue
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
