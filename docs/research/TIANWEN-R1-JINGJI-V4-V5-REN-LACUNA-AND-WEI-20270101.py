"""卷四五选栏。手工分列，工作读法与字形分开。Python 3."""
from pathlib import Path
from itertools import product
from collections import Counter
import sys

STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
# 依次为人干、第一句现存干/缺干/拟代支、第二句同。巳为支名归一，非摹字。
ROWS = ('甲戊癸子癸戊巳', '乙丙辛酉辛丙巳', '丙甲己未己甲寅',
        '丁癸戊巳戊癸子', '戊丁壬亥壬丁未', '己乙庚申庚乙卯',
        '庚戊癸子癸戊巳', '辛丁壬亥壬丁未', '壬丙辛酉辛丙巳', '癸甲己未己甲寅')
# 现代对照表，非从上述影像中抄得
HIDDEN = dict(zip(BRANCHES, '癸 己癸辛 甲丙戊 乙 戊乙癸 丙戊庚 丁己 己丁乙 庚壬戊 辛 戊辛丁 壬甲'.split()))
LU = dict(zip(STEMS, '寅卯巳午巳午申酉亥子'))


def run():
    source = '有丙無辛以酉代之有辛無丙以巳代之'
    short = '有丙無辛以巳代之'
    width = len(source) - len(short)
    cuts = [i for i in range(len(short)+1) if source[:i]+source[i+width:] == short]
    assert width == 8 and cuts == [4, 5]
    print('one-block deletion, start 1-based', [(i+1,source[i:i+width]) for i in cuts])
    assert ''.join(r[0] for r in ROWS) == STEMS
    found, instances = {}, []
    for who, a, b, x, c, d, y in ROWS:
        assert (a,b) == (d,c) and abs(STEMS.index(a)-STEMS.index(b)) == 5
        for present, absent, branch in ((a,b,x), (c,d,y)):
            assert found.setdefault(absent,branch) == branch
            instances.append((who, present, absent, branch))
    answer = ''.join(found[s] for s in STEMS)
    assert answer == '寅卯巳未巳未申酉亥子'
    assert [w+m+z for w,p,m,z in instances if LU[m]!=z] == ['丙己未','戊丁未','辛丁未','癸己未']
    assert all(m in HIDDEN[z] for w,p,m,z in instances)
    cycle = {STEMS[i%10]+BRANCHES[i%12] for i in range(60)}
    assert len(cycle)==60
    ok = Counter(p+z for _,p,_,z in instances if p+z in cycle)
    assert ok == {'戊子':3, '癸巳':3, '辛巳':2, '丁亥':2}
    assert not cycle.intersection({'甲未','己寅','乙申','庚卯','壬未','丙酉'})
    candidates = [[z for z in BRANCHES if s in HIDDEN[z]] for s in STEMS]
    stats = Counter()
    for assignment in product(*candidates):
        t = dict(zip(STEMS,assignment))
        stats['membership'] += 1
        if t['丙']!=t['戊'] or t['丁']!=t['己']:
            continue
        stats['shared'] += 1
        if len(set(assignment))==8:
            stats['exact_groups'] += 1
        if any(t[s]!=LU[s] for s in '甲乙庚辛壬癸'):
            continue
        stats['six_fixed'] += 1
        print('after fixing six', ''.join(assignment), 'distinct', len(set(assignment)))
        if len(set(assignment))==8:
            stats['six_fixed_exact'] += 1
            assert ''.join(assignment) in (answer, ''.join(LU.values()))
    assert stats == dict(membership=19440, shared=864, exact_groups=68,
                         six_fixed=4, six_fixed_exact=2)
    print('legal in cycle', ok, 'model counts', dict(stats))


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
