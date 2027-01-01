"""Explicit lists and conditional reconstructions in Lantai, upper part."""
from itertools import product
from pathlib import Path
import sys

GAN, ZHI = '甲乙丙丁戊己庚辛壬癸','子丑寅卯辰巳午未申酉戌亥'
CYCLE = tuple(GAN[i%10]+ZHI[i%12] for i in range(60))
LISTS = {
    '金': ('甲子乙丑壬寅癸卯庚辰辛巳甲午乙未','壬申癸酉庚戌辛亥'),
    '木': ('壬子癸丑壬午癸未庚申辛酉戊戌己亥','庚寅辛卯戊辰己巳'),
    '土': ('庚子辛丑丙辰丁巳庚午辛未戊申己酉','丙戌丁亥戊寅己卯'),
    '火': ('丙寅丁卯甲辰乙巳丙申丁酉甲戌乙亥','戊子己丑戊午己未'),
    '水': ('丙子丁丑甲寅乙卯壬辰癸巳壬戌癸亥','丙午丁未'),
}
SELF = {'金':('辛巳','癸酉'),'木':('己亥','辛卯'),'水':('甲申','丙子'),
        '火':('丙寅','戊午'),'土':('戊申','庚子')}
ORDER = '木火土金水'


def tokens(s):
    assert len(s)%2 == 0
    return [s[i:i+2] for i in range(0,len(s),2)]


def run():
    listed = {}
    for elem,(left,right) in LISTS.items():
        assert len(tokens(left)) == 8 and len(tokens(right)) == (2 if elem=='水' else 4)
        for row in (tokens(left),tokens(right)):
            for a,b in zip(row[::2],row[1::2]):
                k = CYCLE.index(a)
                assert k%2 == 0 and CYCLE[k+1] == b
            for p in row:
                assert p not in listed
                listed[p] = elem
    missing = [p for p in CYCLE if p not in listed]
    print('listed',len(listed),'missing',missing)
    assert len(listed)==58 and missing==['甲申','乙酉']
    # Two within-text contexts, independent of assumptions about the column of 得.
    allowed = list(product(ORDER,repeat=2))
    assert len([t for t in allowed if t[0]=='水'])==5
    assert len([t for t in allowed if t[1]=='水'])==5
    assert [t for t in allowed if t[0]==t[1]=='水']==[('水','水')]
    assigned = dict(listed, 甲申='水', 乙酉='水')
    # Independent 30-pair check, cycle order from 甲子.
    values = '金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水'
    assert len(values)==30
    assert all(assigned[p]==values[i//2] for i,p in enumerate(CYCLE))
    index={(p[1],elem):p for p,elem in assigned.items()}
    assert len(index)==60
    assert all(index[b,e] in CYCLE for b,e in product(ZHI,ORDER))
    for side in (0,1):
        print('birth' if side==0 else 'peak',
              {e:next((i for i,s in enumerate(LISTS[e]) if row[side] in tokens(s)),None)
               for e,row in SELF.items()})
    for e,(birth,peak) in SELF.items():
        assert assigned[birth]==assigned[peak]==e
        assert (ZHI.index(peak[1])-ZHI.index(birth[1]))%12==4

    def cases(e,start):
        parent = ORDER[(ORDER.index(e)-1)%5]
        enemy = ORDER[(ORDER.index(e)-2)%5]
        return tuple(index[ZHI[(ZHI.index(start)+k)%12],relation]
                     for relation in (parent,enemy) for k in (-2,0))

    model = {e:cases(e,SELF[e][0][1]) for e in SELF}
    assert model['金']==('己卯','丁巳','丁卯','乙巳')
    assert model['木']==('乙酉','癸亥','癸酉','辛亥')
    assert model['水']==('甲午','壬申','庚午','戊申')
    assert model['火']==('壬子','庚寅','丙子','甲寅')
    assert model['土']==('戊午','丙申','壬午','庚申')
    print('supports then controls, fetal then birth',model)
    observed = {'金':('己卯',None,'丁卯','乙巳'),'木':('乙酉','癸亥','癸酉','辛亥')}
    for e,row in observed.items():
        assert all(a is None or a==b for a,b in zip(row,model[e]))
    assert sum(p is not None for row in observed.values() for p in row)==7
    possible = [k for k in range(12) if all(
        ZHI[(ZHI.index(SELF[e][0][1])+k)%12] == row[0][1] for e,row in observed.items())]
    assert possible==[10]
    print('alternative earth if born at 寅',cases('土','寅'))
    assert cases('土','寅') == ('戊子','丙寅','壬子','庚寅')
    print('PASS')


def verify_scans(folder):
    import fitz
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        path = folder / (tag + ('.djvu' if tag=='gj469' else '.pdf'))
        assert path.stat().st_size == book['bytes']
        assert sha256(path.read_bytes()).hexdigest() == book['source_sha256']
        if tag == "gj469":
            from subprocess import check_output
            assert int(check_output(["djvused",str(path),"-e","n"])) == book["pages"]
            for r in book["images"]:
                data = check_output(["ddjvu","-page="+str(r["page"]),"-format=pgm",str(path),"-"])
                assert (len(data), sha256(data).hexdigest()) == (r["pgm_bytes"],r["pgm_sha256"])
            print(tag, len(book["images"]), "verified")
            continue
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


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    run()
    if len(sys.argv)>1:
        verify_scans(Path(sys.argv[1]))
