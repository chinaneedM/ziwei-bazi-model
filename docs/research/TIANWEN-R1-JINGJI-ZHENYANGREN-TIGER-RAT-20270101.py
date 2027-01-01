from pathlib import Path
import sys
from itertools import product
from math import prod

G = '甲乙丙丁戊己庚辛壬癸'
Z = '子丑寅卯辰巳午未申酉戌亥'
lu = [Z.index(b) for b in '寅卯巳午巳午申酉亥子']
blade = [(x+1)%12 for x in lu]
L = '丙己癸丙丁庚甲丁辛甲'
R = '丁庚甲丁戊辛乙戊壬乙'
alt = '丁庚甲戊戊辛乙戊壬乙'


def table(pos, start, direction, seeds):
    return ''.join(G[(seeds[g%5]+direction*((direction*(b-start))%12))%10]
                   for g,b in enumerate(pos))


def test(pos, actual, start, direction, seeds):
    return sum(a==b for a,b in zip(actual, table(pos,start,direction,seeds)))


def families(observed):
    # Each of the five stem pairs has an independent parity-compatible seed.
    winners = []
    for s, direct in product(range(12),(1,-1)):
        choices = []
        for j in range(5):
            ok = [a for a in range(s%2,10,2)
                  if all(G[(a+direct*((direct*(pos[g]-s))%12))%10]==txt[g]
                         for pos,txt in observed for g in (j,j+5))]
            choices.append(ok)
        if all(choices):
            winners.append((Z[s],direct,prod(map(len,choices)),
                            ''.join(G[x[0]] for x in choices)))
    return winners


def run():
    tiger = [G.index(i) for i in '丙戊庚壬甲']
    rat = [G.index(i) for i in '甲丙戊庚壬']
    assert table(lu,2,1,tiger)==L and table(blade,2,1,tiger)==R
    assert table(blade,0,1,rat)=='丁庚甲丁戊辛乙戊庚癸'
    assert ''.join(G[(G.index(a)+1)%10] for a in L)==R
    assert ''.join(Z[lu[G.index(a)]] for a in L)=='巳午子巳午申寅午酉寅'
    assert [g for g in range(10) if G[g]==R[g]]==[3,4,8]
    for target in (R,alt):
        bad=[G[g] for g,a in enumerate(target) if (G.index(a)-blade[g])%2]
        print(target,'impossible',bad)
        assert bad==([] if target==R else ['丁'])
    scores = [[test(pos,txt,s,1,[(s+2*j)%10 for j in range(5)]) for s in range(12)]
              for pos,txt in [(blade,R),(lu,L)]]
    print('standard cuts',scores)
    assert scores[0]==[8,9,10,10,9,8,8,6,4,4,3,2]
    assert [i for i in range(12) if scores[0][i]==scores[1][i]==10]==[2]
    for cases in ([(blade,R)],[(lu,L)],[(lu,L),(blade,R)],[(blade,alt)]):
        wins=families(cases)
        print([x[1] for x in cases],wins)
    results = [families(cases) for cases in
               ([(blade,R)],[(lu,L)],[(lu,L),(blade,R)],[(blade,alt)])]
    assert list(map(len,results))==[4,4,2,0]
    for win, expected in zip(results,(2,2,1,0)):
        maps={tuple(table([b]*10,Z.index(s),d,[G.index(a) for a in letters])
                    for b in range(12)) for s,d,n,letters in win}
        assert len(maps)==expected and all(n==1 for s,d,n,letters in win)
    assert all(table([b]*10,2,1,tiger)==table([b]*10,1,-1,[3,5,7,9,1])
               for b in range(12))
    assert all(table([2]*10,2,1,tiger)[i]=='丙' for i in (0,5))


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
