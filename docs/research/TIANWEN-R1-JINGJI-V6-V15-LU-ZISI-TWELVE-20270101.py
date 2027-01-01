"""卷六与卷十五的交叉检验。录入文本与计算规则分开。"""
from pathlib import Path
from itertools import product, combinations
import sys

Z = '子丑寅卯辰巳午未申酉戌亥'
G = '甲乙丙丁戊己庚辛壬癸'
CYCLE = {G[i%10]+Z[i%12] for i in range(60)}
ROWS = ('寅午甲己土','子巳戊癸火','巳酉丙辛水','卯申乙庚金','亥午丁壬木')
LU15 = dict(zip(G, '寅卯巳午巳午申酉亥子'))
HE15 = '己亥 庚戌 辛巳 壬午 癸巳 甲午 乙巳 丙辰 丁亥 戊子'.split()
LEFT = '甲寅 乙卯 戊辰 丁巳 丙午 己未 庚申 辛酉 戊戌 癸亥 壬子 己丑'.split()
RIGHT = '己亥 庚戌 癸酉 壬申 辛未 甲午 乙巳 丙辰 癸卯 戊寅 丁丑 甲子'.split()
SPECIAL = {'KC': '甲寅 乙卯 丙辰 丁巳 丙午 己未 庚申 辛酉 戊戌 癸亥 壬子 癸丑'.split(),
           'NQT': '甲寅 乙卯 丙辰 丁巳 丙午 乙未 庚申 辛酉 戊戌 癸亥 壬子 癸丑'.split()}


def he(g):
    return G[(G.index(g)+5)%10]


def six(z):
    return Z[(1-Z.index(z))%12]


def unordered(s):
    return ''.join(sorted(s,key=Z.index))


def pair_at(g,z):
    return he(g)+six(z)


def run():
    assert len(LEFT) == len(RIGHT) == 12
    assert len(LU15) == len(HE15) == 10
    directions = []
    for a,b,x,y,qi in ROWS:
        assert he(x) == y and '土金水木火'[G.index(x)%5] == qi
        assigned = LU15[x]+LU15[y]
        assert sorted(assigned) == sorted(a+b)
        directions.append(assigned == a+b)
    assert directions == [True,False,True,True,False]
    print('支序与干序同向',directions)

    # 卷六只看两集合。十干恰各出现一次，每行保持或交换。
    answers = []
    for switches in product((0,1), repeat=5):
        lu = {}
        for (a,b,x,y,_),k in zip(ROWS,switches):
            lu[x],lu[y] = (b,a) if k else (a,b)
        answers.append(lu)
    assert len(answers)==32 and answers.count(LU15)==1
    # 只用卷六题后的四长生支旁注，可固定四行，余戊癸。
    check = dict(zip('甲壬丙庚','寅亥巳申'))
    narrowed = [m for m in answers if all(m[g]==z for g,z in check.items())]
    assert len(narrowed)==2 and {m['戊'] for m in narrowed}=={'子','巳'}
    print('四处禄注后',[(m['戊'],m['癸']) for m in narrowed])
    for a,b in ('子巳','午亥'):
        assert Z.index(b)-Z.index(a)==5 and six(a)!=b

    # 独立读入卷十五的双柱表，按地支还原同体对应。
    table = {b:g for g,b in LEFT}
    assert set(table)==set(Z)
    signs = ''.join(table[b] for b in Z)
    for z,e in zip(Z,'水土木木土火火土金金土水'):
        options = [g for i,g in enumerate(G) if '木火土金水'[i//2] == e and g+z in CYCLE]
        assert options == [table[z]]
    assert signs == '壬己甲乙戊丁丙己庚辛戊癸'
    assert all(g+b in CYCLE and pair_at(g,b)==out and out in CYCLE
               for (g,b),out in zip(LEFT,RIGHT))
    assert len({frozenset((i,j)) for i,j in zip(LEFT,RIGHT)})==12
    from_stems = {a+b for a,b in combinations(Z,2) if he(table[a])==table[b]}
    from_lu = {unordered(s[:2]) for s in ROWS}
    assert len(from_stems)==7 and len(from_lu)==5
    assert from_lu & from_stems=={'子巳','卯申'}
    assert {unordered(x) for x in ('申卯','子巳','亥午')} < from_lu
    assert from_lu-{unordered(x) for x in ('申卯','子巳','亥午')}=={'寅午','巳酉'}
    print('两表同支异干',[(p,table[p[0]]+table[p[1]]) for p in sorted(from_lu & from_stems)])
    assert table['子']+table['巳']=='壬丁' and LU15['癸']+LU15['戊']=='子巳'
    for tag,columns in SPECIAL.items():
        diff=[a+'→'+b for a,b in zip(columns,LEFT) if a!=b]
        assert all(p in CYCLE for p in columns)
        assert len(set(p[0] for p in columns))=={'KC':10,'NQT':9}[tag]
        assert len(diff)=={'KC':2,'NQT':3}[tag]
        print(tag,diff)
    simple = [he(g)+LU15[g] for g in G]
    both = [pair_at(g,LU15[g]) for g in G]
    assert sum(p in CYCLE for p in simple)==6
    assert sum(p in CYCLE for p in both)==4
    assert [b if b in CYCLE else a for a,b in zip(simple,both)] == HE15
    assert '己巳' in CYCLE and '乙巳' in CYCLE and HE15[6]=='乙巳'
    assert '己未' in CYCLE and '乙未' in CYCLE
    print('相合禄',HE15)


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
