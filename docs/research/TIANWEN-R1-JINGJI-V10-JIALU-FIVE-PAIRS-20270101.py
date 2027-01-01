"""Local collation, not a reconstruction of a complete traditional rule."""
from pathlib import Path
import sys

G, Z = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
LU = dict(zip(G,'寅卯巳午巳午申酉亥子'))
# Only rows selected by the two neighboring branches around the day's lu.
# Normalized hour labels, no annotations here. Keep both 寅 in 癸丑.
rows = {
    '丙辰':'庚寅 甲午 己亥', '丙午':'壬辰 癸巳 丙申 戊戌 己亥',
    '丁巳':'庚子 辛丑 壬寅 丙午 丁未', '丁未':'壬寅 丙午 庚戌',
    '戊辰':'丁巳 庚申 癸亥 乙卯', '戊午':'甲寅 丁巳 癸亥',
    '己巳':'甲子 庚午 甲戌 乙亥', '己未':'甲子 庚午 丙寅',
    '壬子':'辛丑 壬寅 丙午 辛亥', '壬戌':'壬寅 庚戌 辛亥',
    '癸丑':'甲寅 丙寅 戊午 庚申 癸亥', '癸亥':'壬子 甲寅 戊午 庚申 癸亥'
}
explicit = {'丁巳丁未'}
xu = set('戊辰戊午 丁巳丁未 己未己巳 癸丑癸亥 壬戌壬子'.split())


def pairs(zi_shift=0, ref_hour=False):
    for i in range(60):
        for h in range(12):
            g = (2*(i+(zi_shift if h==0 else 0))+h)%10
            c = Z.index(LU[G[g if ref_hour else i%10]])
            if {i%12,h} == {(c-1)%12,(c+1)%12}:
                yield G[i%10]+Z[i%12]+G[g]+Z[h]


def run():
    a = set(pairs())
    b = {x for x in a if x[0]==x[2]}
    c = {x for x in pairs(1) if x[0]==x[2]}
    assert b == (xu - {'壬戌壬子'}) | {'癸亥癸丑'}
    assert len(a)==12 and {x[:2] for x in a}==set(rows)
    assert c==b|{'壬戌壬子'}
    assert {x for x in pairs(ref_hour=True) if x[0]==x[2]}==b
    pool = {d+h for d,v in rows.items() for h in v.split()}
    discrep = [x for x in pool if (2*G.index(x[0])+Z.index(x[3]))%10!=G.index(x[2])]
    assert len(pool)==47
    assert discrep==['癸丑丙寅']
    assert a & pool == {'丙辰甲午','丙午壬辰','丁巳丁未','癸丑癸亥'}
    assert b & pool == {'丁巳丁未','癸丑癸亥'}
    assert explicit <= b & pool
    assert not any(x in pool for x in ('壬戌壬子','壬戌庚子'))
    print(len(pool),discrep,'branch-only',sorted(a),'same stem',sorted(b))
    print('present', sorted(a & pool),'annotated',sorted(explicit),'shift adds',c-b)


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
