"""卷二十二拱揖。仅首二例有书证，外推是形式试验。"""
from collections import Counter
from itertools import permutations
from pathlib import Path
import sys

G, B = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
C = [G[i%10]+B[i%12] for i in range(60)]
OBS = [('甲子','己巳','辛未'), ('乙丑','庚午','壬申')]


def time(day, branch):
    head = '甲丙戊庚壬'[G.index(day[0])%5]+'子'
    return C[(C.index(head)+B.index(branch))%60]


def roles(g):
    # 配偶干，异阴阳克我、异阴阳生我。木火土金水为0..4。
    def pick(index):
        return G[2*(index%5)+(1-g%2)]
    spouse = G[(g+5)%10]
    officer = pick(g//2-2)
    seal = pick(g//2-1)
    return (spouse,officer) if g%2==0 else (officer,seal)


def test(x,y):
    return time(x,y[1])==y


def run():
    assert [(C[i],C[i+5],C[i+7]) for i in (0,1)]==OBS
    assert time('庚午','申')=='甲申' and time('壬申','午')=='丙午'
    counts = Counter()
    for i,year in enumerate(C):
        x,y = C[(i+5)%60], C[(i+7)%60]
        assert (x[0],y[0])==roles(i%10)
        assert (x[1],y[1])==(B[(i+5)%12],B[(i+7)%12])
        assert B[(i+6)%12]==B[(B.index(year[1])+6)%12]
        options = [(a+c,b+d) for a,b in permutations(x[0]+y[0])
                   for c,d in permutations(x[1]+y[1])]
        assert all(u in C and v in C for u,v in options)
        free = [(u,v) for u,v in options if test(u,v)]
        counts['forward']+=test(x,y)
        counts['reverse']+=test(y,x)
        counts['either']+=test(x,y) or test(y,x)
        counts['free']+=bool(free)
        counts['solutions'+str(len(free))]+=1
        if i<2:
            assert free==[[('己巳','辛未')],[('庚申','壬午')]][i]
            print(year,x,y,test(x,y),test(y,x),free)
    assert counts==Counter(forward=12,reverse=12,either=24,free=44,
                           solutions1=40,solutions0=16,solutions2=4)
    print(counts)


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
