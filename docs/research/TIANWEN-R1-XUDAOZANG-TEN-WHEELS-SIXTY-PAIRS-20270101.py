"""Read six radial labels per diagram, bottom toward the reader's right.
? is withheld, including characters imperfectly legible in both reproductions.
"""
from itertools import product
from pathlib import Path
import sys

G = '甲乙丙丁戊己庚辛壬癸'
B = '子丑寅卯辰巳午未申酉戌亥'
S = '紫虛貴印壽空鸞庫貫昌福祿'
ROWS = """
紫巳 紫甲子 貴甲戌 ?甲申 鸞甲午 貫甲辰 福甲寅
祿午 虛乙亥 ?乙酉 空乙未 庫乙? 昌乙卯 祿乙丑
福未 貴丙? 壽丙申 鸞丙午 貫丙辰 福丙寅 紫丙子
昌申 印丁酉 空丁未 庫丁巳 昌丁卯 祿丁丑 虛丁亥
貫酉 壽戊申 ?戊午 貫戊辰 福戊寅 ?戊? 貴戊戌
庫戌 空己未 庫己巳 昌己卯 祿己丑 虛己亥 印己酉
鸞亥 鸞庚午 貫庚辰 福庚寅 紫庚子 貴庚戌 壽庚申
空子 庫辛巳 昌辛卯 祿辛丑 虛辛亥 印辛酉 空辛未
壽丑 貫壬辰 福壬? 紫壬子 貴壬戌 壽壬申 鸞壬午
印寅 昌癸卯 祿癸丑 虛癸亥 印癸酉 空癸未 庫癸巳
""".strip().splitlines()


def fits(pairs):
    return sorted((sum(S[(a*(b-z))%12] == s for b, s in pairs), z, a)
                  for z, a in product(range(12), (-1, 1)))[::-1]


def run():
    centers, legs, direct, stars = [], [], set(), []
    cycle = [G[i%10]+B[i%12] for i in range(60)]
    for g, line in enumerate(ROWS):
        center, *row = line.split()
        centers.append((B.index(center[1]), center[0]))
        assert len(row) == 6
        for j, (star, stem, branch) in enumerate(row):
            assert stem == G[g]
            if branch != '?':
                b = B.index(branch)
                legs.append((g, j, b))
                direct.add(stem+branch)
                if star != '?':
                    stars.append((b, star))
    assert len(direct) == len(legs) == 56 and len(stars) == 53
    # Allow an arbitrary offset & arbitrary linear steps, not only forward/reverse.
    def solve(points):
        return [(a,b,c) for a,b,c in product(range(12), repeat=3)
                if all((a+b*g+c*j)%12 == k for g,j,k in points)]
    assert solve(legs) == [(0,11,10)]
    for skip in range(10):
        assert solve([p for p in legs if p[0] != skip]) == [(0,11,10)]
    model = {}
    for g,j in product(range(10), range(6)):
        pair = G[g]+B[(-g-2*j)%12]
        assert cycle[(11*g+10*j)%60] == pair
        model[g,j] = pair
    assert set(model.values()) == set(cycle)
    assert set(cycle)-direct == {'乙巳','丙戌','戊子','壬寅'}
    assert fits(centers)[0] == (10,5,-1) and fits(centers)[1][0] < 10
    assert fits(stars)[0] == (53,0,-1) and fits(stars)[1][0] < 53
    for g in range(10):
        # Same star as center reappears at the leg marked by branch g.
        assert model[g,(-g)%6] == G[g]+B[g]
        assert centers[g] == ((5+g)%12, S[-g])
        assert ROWS[g].split()[1+(-g)%6] == centers[g][1] + cycle[g]
        assert sum(item[0] == centers[g][1] for item in ROWS[g].split()[1:]) == 1
    age_order = '戌子寅辰午申'
    assert [10*(age_order.index(model[0,j][1])+1) for j in range(6)] == [20,10,60,50,40,30]
    print(len(direct), sorted(set(cycle)-direct), 'models', fits(centers)[:2], fits(stars)[:2])
    print('age order by j', [cycle.index('甲'+b)//10 for b in age_order])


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
