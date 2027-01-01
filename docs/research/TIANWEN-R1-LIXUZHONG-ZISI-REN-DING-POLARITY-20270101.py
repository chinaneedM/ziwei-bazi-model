"""《李虚中命书》卷中，支的阴阳、禄与五合。纯文字结构，不算效验。"""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

B = '子丑寅卯辰巳午未申酉戌亥'
G = '甲乙丙丁戊己庚辛壬癸'
ELEMENTS = '木火土金水'
BRANCH = '水土木木土火火土金金土水'
LU = dict(zip(G, '寅卯巳午巳午申酉亥子'))
MAIN = '癸己甲乙戊丙丁己庚辛戊壬'
COLUMNS = {b: G[2*ELEMENTS.index(e):2*ELEMENTS.index(e)+2] for b,e in zip(B,BRANCH)}
PAIRS = list(combinations(range(12),2))
TARGET = '壬己甲乙戊丁丙己庚辛戊癸'


def pair(s):
    return ''.join(sorted(s, key=B.index))


def edges(stems):
    return {B[i]+B[j] for i,j in PAIRS if abs(G.index(stems[i])-G.index(stems[j]))==5}


def run():
    same = ''.join(COLUMNS[b][i%2] for i,b in enumerate(B))
    assert same == TARGET
    assert all(LU[x] == b for x,b in zip('庚乙癸壬丁丙','申卯子亥午巳'))
    assert ''.join(B[i] for i in range(12) if same[i]!=MAIN[i]) == '子巳午亥'
    six = {B[i]+B[j] for i,j in PAIRS if (i+j)%12==1}
    positions = {pair(LU[G[k]]+LU[G[k+5]]) for k in range(5)}
    core = {pair(p) for p in ('寅丑','寅未','子巳','卯申')}
    expected = core | {pair(p) for p in ('午酉','辰亥','戌亥')}
    assert edges(same) == expected and not expected & six
    assert len(PAIRS) == 66 and len(six) == 6
    yujing = {pair(p) for p in ('子巳','申卯','亥午')}
    for label,e in [('同阴阳', expected), ('本气', edges(MAIN)), ('取禄',positions), ('六合',six)]:
        print(label, sorted(e,key=lambda p:tuple(map(B.index,p))),len(e & core),len(e & yujing))
    assert positions & expected == {pair('子巳'),pair('卯申')}
    assert len(edges(MAIN) & expected) == 3
    assert pair('亥午') not in expected
    assert ''.join(same[B.index(x)] for x in '辰亥子巳') == '戊癸壬丁'
    # 每支只限本五行，放开阴阳。用同一五合式检验给定边与未列边。
    counts = Counter()
    for stems in product(*(COLUMNS[b] for b in B)):
        e = edges(stems)
        counts['总'] += 1
        if core <= e:
            counts['四对'] += 1
        for k,extra in enumerate(({'辰亥'}, {'辰亥','戌亥'}, {'午酉'})):
            if (core | extra) <= e:
                counts['扩展'+str(k)] += 1
        if expected <= e:
            counts['七对'] += 1
        if expected == e:
            counts['恰七对'] += 1
            assert ''.join(stems) == same
        if all(stems[B.index(b)] == TARGET[B.index(b)] for b in '寅丑未子巳卯申'):
            counts['四对具名'] += 1
            if expected == e:
                counts['具名恰七'] += 1
    print(counts)
    reverse = ''.join(COLUMNS[b][1-i%2] for i,b in enumerate(B))
    assert reverse[0] == '癸' and reverse[5] == '丙' and not edges(reverse) & expected
    print(same, reverse)
    for i,j in PAIRS:
        if B[i]+B[j] in expected:
            sols = [x+y for x,y in product(COLUMNS[B[i]],COLUMNS[B[j]]) if abs(G.index(x)-G.index(y))==5]
            assert sols == [same[i]+same[j]]
    assert counts == {'总':4096, '四对':32, '四对具名':32, '七对':1,
                      '恰七对':1, '具名恰七':1, '扩展0':8, '扩展1':4, '扩展2':8}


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
