"""独立枚举。用两首起例的首干顺推，另验移动十二支循环起点的非唯一性。"""
from pathlib import Path
import sys

G, B = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
LU = '寅卯巳午巳午申酉亥子'
CYCLE = [G[i%10]+B[i%12] for i in range(60)]
MO = '戊辰戊午 丁巳丁未 己未己巳 壬戌壬子 癸丑癸亥'.split()
SI = ['戊寅戊午'] + MO[1:]  # 壬后字条件试读
WANG = '甲寅甲子'


def sequence(g, month):
    start = ('丙戊庚壬甲' if month else '甲丙戊庚壬')[G.index(g)%5]
    first = CYCLE.index(start+('寅' if month else '子'))
    return [CYCLE[(first+i)%60] for i in range(12)]


def flank(pair):
    i = B.index(LU[G.index(pair[0])])
    return {pair[1],pair[3]} == {B[i-1],B[(i+1)%12]}


def shifted(pair,cut):
    b = B.index(pair[3])
    return G[(2*G.index(pair[0])+b+12*(b<cut))%10]==pair[2]


def run():
    universe = [x+y for x in CYCLE for y in CYCLE]
    base = {p for p in universe if p[0]==p[2] and flank(p)}
    assert len(base)==12
    dh,ym = [{p for p in universe if p[2:] in sequence(p[0],flag)} for flag in (False,True)]
    assert len(dh)==len(ym)==720 and len(dh&ym)==600
    assert {p[3] for p in dh^ym} == set('子丑')
    assert {p for p in universe if shifted(p,0)}==dh
    assert {p for p in universe if shifted(p,2)}==ym
    assert base & ym == set(MO)
    assert base & (ym-dh)=={'壬戌壬子'} and base & (dh-ym)=={'癸亥癸丑'}
    print('same stems on flanks', sorted(base))
    print('at 子 and 丑', [(p,p in dh,p in ym) for p in sorted(base) if p[3] in '子丑'])
    assert WANG in dh-ym and not flank(WANG)
    assert '戊寅戊午' in dh&ym and not flank('戊寅戊午')
    assert '庚午丁亥' in ym and '己未己巳' in dh
    for observations in (MO,SI,MO+[WANG]):
        print(observations, [(len(set(observations)&x),len(set(observations)&base&x)) for x in (dh,ym)])
    fits, covers = [], []
    for cut in range(12):
        found = {p for p in base if shifted(p,cut)}
        if set(MO)<=found:
            covers.append(B[cut])
        if found==set(MO):
            fits.append(B[cut])
        assert not (set(MO+[WANG]) <= {p for p in universe if shifted(p,cut)})
    assert ''.join(fits)=='寅卯辰'
    print('cuts',fits,covers)
    assert ''.join(covers)=='丑寅卯辰巳'
    # 任意逐支允许加二，仅作诊断。逐支同用一条相对偏移规则。
    masks = [m for m in range(4096) if {
        p for p in base if G[(2*G.index(p[0])+B.index(p[3])+2*((m>>B.index(p[3]))&1))%10]==p[2]
    }==set(MO)]
    fixed = {z:sorted({(m>>j)&1 for m in masks}) for j,z in enumerate(B)}
    print('mask count, bits',len(masks),fixed)
    assert len(masks)==16 and {z for z,a in fixed.items() if len(a)==2}==set('寅卯申酉')
    assert {z for z,a in fixed.items() if a==[1]}==set('子丑')
    assert len({p[3] for p in MO})==5
    print('positive-only possible masks', 2**(12-5))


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
