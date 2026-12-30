"""按图上紫微比较候选。无参仅需标准库。"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

P = Path(__file__)
D = json.loads(P.with_name(P.stem + '-evidence.json').read_bytes())
B, G = '子丑寅卯辰巳午未申酉戌亥', '甲乙丙丁戊己庚辛壬癸'
S = '紫机日武同廉府阴贪巨相梁杀破昌曲辅弼'


def check(ok, why):
    if not ok:
        raise ValueError(why)


def sources(folder):
    if not folder:
        return
    for name, d in D['sources'].items():
        raw = (folder / name).read_bytes()
        check(len(raw) == d['bytes'] and sha256(raw).hexdigest() == d['sha256'], name)
        if 'dct_sha256' in d:
            import fitz
            with fitz.open(folder / name) as pdf:
                for n, value in d['dct_sha256'].items():
                    im, = pdf[int(n)-1].get_images()
                    check(im[2:4] == (1500, 2356) and im[8] == 'DCTDecode', n)
                    check(sha256(pdf.xref_stream_raw(im[0])).hexdigest() == value, n)
    print(len(D['sources']), 'files + 4 DCT OK')


def palace(z, h=0, m=1):
    pos = [z+i for i in (0,-1,-3,-4,-5,-8)]
    pos += [4-z+i for i in (0,1,2,3,4,5,6,10)]
    pos += [10-h,4+h,m+3,11-m]
    return dict(zip(S, [B[p % 12] for p in pos]))


def score(seq, pos, markers):
    return Counter('空' if not marker else '单合' if pos[star] == marker else
                   '多含' if pos[star] in marker else '异'
                   for marker, star in zip(markers, seq, strict=True))


def diagrams():
    # Reorient all twelve labels together, never individual cells.
    a, f, x = [D['ji'][k].split() for k in 'AFX']
    check(len(a) == len(f) == len(x) == 12, '忌短语')
    check([B[i] for i in range(12) if a[i] != x[i]] == ['寅'], 'A X')
    for n, ff in enumerate((f, f[:8]+['不得地']+f[9:], f[:8]+['不得地']*2+f[10:])):
        for comp, target in [('A', a), ('X', x)]:
            scores = {(u, q):sum(label == target[(u*i+q)%12] for i, label in enumerate(ff))
                      for u in [1, -1] for q in range(12)}
            direct = scores.pop((1,0))
            check((direct, max(scores.values())) == (8+n-(comp == 'X'), 3), scores)
            print('忌句', comp, n, direct, '次高', max(scores.values()))


def compare():
    indices = {}
    for name, value in D['indices'].items():
        raw = P.with_name(name).read_bytes()
        check(sha256(raw).hexdigest() == value, name)
        data = json.loads(raw)
        indices.update({k:data[k] for k in ('years', 'rows', 'geng') if k in data})
    tr = str.maketrans('貞機陰月貪右左', '廉机阴阴贪弼辅')
    tabs = [D[key].translate(tr).split() for key in
            ('A_normalized', 'F10_abbreviations', 'X_normalized')]
    for name, t, goal in zip('AFX', tabs, [(444,1,0,11),(412,0,33,11),(430,1,14,11)]):
        check(len(t) == 10 and all(len(row) == 4 and set(row) <= set(S) for row in t), t)
        full = Counter()
        for k, (m,h,z,*marks,note) in indices['rows'].items():
            seq = t[G.index(indices['years'][k][0])]
            full += score(seq, palace(B.index(z), B.index(h), m), marks)
        check(tuple(full[key] for key in ['单合','多含','异','空']) == goal, full)
        print('南阳堂卷六', name, full)
    check([t[6] for t in tabs] == ['日武同相','日武阴同','日武同阴'], '庚')
    check([t[8] for t in tabs] == ['梁紫府武','梁紫辅武','梁紫府武'], '壬')
    check(len({k for k,*_ in D['X']}) == len(D['X']) == 15, '抽查')
    check({v[1] for v in D['X']} == set(indices['geng']), '配对范围')
    same, exclude = [], []
    for k, ref, y, z, *marks, unsure, note in D['X']:
        if y != indices['years'][ref]:
            exclude.append(k)
        else:
            check(z == indices['geng'][ref]['紫微'], k)
            same.append((k, palace(B.index(z)), marks))
    check(exclude == ['236R'], exclude)
    observed = [k for k,p,m in same if m[-1]]
    check(len(observed) == 10 and len({p["紫"] for k,p,m in same if m[-1]}) == 8, observed)
    check(all(m[-1] == p['相'] and m[-1] not in (p['阴'], p['同'])
              for k,p,m in same if m[-1]), '忌')
    print('X 单忌', observed)
    for name, t in zip('AFX', tabs):
        terms = [sum(m[i] == p[star] for k,p,m in same) for i,star in enumerate(t[6])]
        totals = [sum(bool(m[i]) for k,p,m in same) for i in range(4)]
        check(totals == [11,8,12,10] and terms ==
              {'A': [11,8,12,10], 'F': [11,8,2,0], 'X': [11,8,12,0]}[name], terms)
        print(name, terms, totals)
    check(all(palace(i)['相'] != palace(i)['阴'] for i in range(12)), '相陰')
    cycle = [G[i%10]+B[i%12] for i in range(60)]
    for year, month, age, result in [('庚申',10,43,('酉','壬寅')), ('壬申',5,43,('辰','甲寅'))]:
        got = B[(month+1-B.index('寅'))%12], cycle[(cycle.index(year)+age-1)%60]
        check(got == result, got)
        print(year, month, got)


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--dir', type=Path, help='同名原件目录，增验原件及抄本图流，需 PyMuPDF')
    sources(parser.parse_args().dir)
    compare()
    diagrams()
