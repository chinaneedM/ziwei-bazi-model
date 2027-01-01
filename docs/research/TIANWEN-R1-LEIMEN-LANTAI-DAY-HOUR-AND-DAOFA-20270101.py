"""Compare explicit and supplied water lists. Structural products, not birthdays."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

GAN, ZHI = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
CYCLE = tuple(GAN[i % 10]+ZHI[i % 12] for i in range(60))
W10 = set("丙子 丁丑 甲寅 乙卯 壬辰 癸巳 壬戌 癸亥 丙午 丁未".split())
W12 = W10 | {"甲申", "乙酉"}
STEM = {p for p in CYCLE if p[0] in "壬癸"}
BRANCH = {p for p in CYCLE if p[1] in "亥子"}


def generate(month):
    start = "丙戊庚壬甲" if month else "甲丙戊庚壬"
    for i, p in enumerate(CYCLE):
        first = GAN.index(start[GAN.index(p[0]) % 5])
        for offset in range(12):
            b = offset + (2 if month else 0)
            q = GAN[(first+offset) % 10] + ZHI[b % 12]
            assert q == CYCLE[(12*i+b) % 60]
            yield p, q


def histogram(year_month, day_hour, water):
    freq = Counter(sum(x in water for x in a+b)
                   for a, b in product(year_month, day_hour))
    return tuple(freq[k] for k in range(5))


def run():
    ym, dh = list(generate(True)), list(generate(False))
    assert len(set(ym)) == len(set(dh)) == 720
    assert len(W10) == 10 and len(W12) == 12 and W12 <= set(CYCLE)
    assert all((CYCLE[i] in W12) == (CYCLE[i+1] in W12) for i in range(0,60,2))
    flank = [(p,q) for p,q in dh if {p[1],q[1]} == {"寅","辰"}]
    strict = [a for a in ym if "卯" not in "".join(a)]
    assert len(flank) == 10 and len(strict) == 605
    assert {(p,q) for p,q in flank if p in W12 or q in W12} == {
        ("丙寅","壬辰"), ("戊辰","甲寅"), ("甲寅","戊辰"), ("壬辰","壬寅")}
    print("flanks",flank)
    for tag, water, wide, narrow in (
        ("p123",W10,(3012,3184,916,88,0),(2562,2656,752,80,0)),
        ("nayin",W12,(2760,3232,1096,112,0),(2322,2712,920,96,0)),
        ("stem",STEM,(3276,2448,1152,288,36),(2737,2084,959,242,28)),
        ("branch",BRANCH,(5000,2000,200,0,0),(4050,1800,200,0,0))):
        assert histogram(ym, flank, water) == wide
        assert histogram(strict, flank, water) == narrow
        print(tag,wide,narrow)
    for rows, target in ((ym,28),(strict,24)):
        pairs = [(a,b) for a,b in rows if {a,b} <= W12]
        assert len(pairs)==target
        print("double water",target, [t for t in pairs if not set(t)<=W10])
    naive = [(p,q) for p,q in product(CYCLE,repeat=2) if {p[1],q[1]} == {"寅","辰"}]
    assert len(naive)==50
    assert histogram(strict,naive,W12)[4] == 48
    assert {t for t in naive if set(t)<=W12} == {("甲寅","壬辰"),("壬辰","甲寅")}
    assert [p for p in flank if set(p)<=STEM] == [("壬辰","壬寅")]
    assert ("丙子","壬辰") in strict and ("壬申","壬寅") in strict
    same = [t for t in flank if t[0][0]==t[1][0]]
    assert set(same) == {("庚寅","庚辰"),("壬辰","壬寅")}
    assert histogram(strict,same,W12)[3:] == (24,0)
    other = [(p,q) for p,q in dh if {p[1],q[1]}=={"亥","未"}]
    assert len(other) == 10 and histogram(strict,other,W12) == histogram(strict,flank,W12)
    print("alternative", other, histogram(strict,other,W12))
    print("PASS")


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
