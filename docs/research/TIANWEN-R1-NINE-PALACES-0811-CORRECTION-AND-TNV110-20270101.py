"""《协纪》卷35原表和《考原》卷2记录的两种分元口径。"""
from pathlib import Path
from collections import Counter
from itertools import permutations
import sys

# 0811:972上。每行从右至左取一纵栏，干支字形归一。
GROUPS = [
    '甲子癸酉壬午辛卯庚子己酉戊午',
    '乙丑甲戌癸未壬辰辛丑庚戌己未',
    '丙寅乙亥甲申癸巳壬寅辛亥庚申',
    '丁卯丙子乙酉甲午癸卯壬子辛酉',
    '戊辰丁丑丙戌乙未甲辰癸丑壬戌',
    '己巳戊寅丁亥丙申乙巳甲寅癸亥',
    '庚午己卯戊子丁酉丙午乙卯',
    '辛未庚辰己丑戊戌丁未丙辰',
    '壬申辛巳庚寅己亥戊申丁巳',
]
TABLE = [s.split() for s in (
    '15 96 87 78 69 51 42 33 24',
    '42 33 24 15 96 87 78 69 51',
    '78 69 51 42 33 24 15 96 87',
)]  # 上中下，男在前、女在后
OLD = ((7, 1, 4), (5, 2, 8))  # 0811:43下所述，非按语所赞成
NEW = ((1, 4, 7), (5, 2, 8))  # 0811:971下—972上


def value(starts, sex, era, index):
    return (starts[sex][era]-1 + (1 if sex else -1)*index) % 9 + 1


def host(sex, p):
    return (2, 8)[sex] if p == 5 else p


def run():
    cycle = ['甲乙丙丁戊己庚辛壬癸'[i%10] + '子丑寅卯辰巳午未申酉戌亥'[i%12]
             for i in range(60)]
    assert GROUPS == [''.join(cycle[j::9]) for j in range(9)]
    assert all(len(row)==9 for row in TABLE)
    for e, row in enumerate(TABLE):
        for j, pair in enumerate(row):
            assert pair == ''.join(str(value(NEW,s,e,j)) for s in range(2))
    counts = Counter()
    same = []
    for s in range(2):
        for e in range(3):
            for i, year in enumerate(cycle):
                a, b = (value(t,s,e,i) for t in (OLD, NEW))
                assert b == int(TABLE[e][i%9][s])
                assert a == value(OLD,s,0,e*60+i)
                assert b == value(NEW,s,0,e*60+i)
                counts[s,'raw'] += a == b
                counts[s,'host'] += host(s,a) == host(s,b)
                if s==0 and host(s,a)==host(s,b):
                    same.append((e,year,a,b))
    assert [counts[s,k] for s in (0,1) for k in ('raw','host')] == [0,20,180,180]
    assert set((a,b) for e,y,a,b in same) == {(2,5)}
    assert same[0] == (0,'己巳',2,5)
    assert Counter(e for e,y,a,b in same) == {0:7,1:6,2:7}
    solutions = [[p for p in permutations(range(3))
                  if tuple(OLD[s][i] for i in p)==NEW[s]] for s in range(2)]
    assert solutions == [[(1,2,0)], [(0,1,2)]]
    print('干支60，原表54个宫数，展开360项。相同数', dict(counts))
    print('若两表都照考原寄宫，男命重合',same)


def verify_scans(folder):
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        if tag == 'tnv110':
            for r in book['images']:
                path = folder / ('tnv110_%d.jpg' % r['page'])
                assert path.stat().st_size == r['bytes']
                assert sha256(path.read_bytes()).hexdigest() == r['sha256']
            print(tag, len(book['images']), 'verified')
            continue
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
