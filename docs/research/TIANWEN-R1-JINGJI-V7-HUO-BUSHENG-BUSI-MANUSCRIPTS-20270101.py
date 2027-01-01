"""Compare normalized pillar readings, marginal labels, and relation tests separately."""
from pathlib import Path
import sys
from collections import Counter

ORDER = "木火土金水"
COL = "水火木金土"
GAN, ZHI = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
CYCLE = tuple(GAN[i%10]+ZHI[i%12] for i in range(60))
NA = {p:"金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"[i//2]
      for i,p in enumerate(CYCLE)}
OFFSET = {"生":0,"旺":4,"臨官":3,"死":7,"絕":9}
SELF = ("甲申 丙寅 己亥 辛巳 戊申", "丙子 戊午 辛卯 癸酉 庚子",
        "癸亥 乙巳 庚寅 壬申 丁亥", "乙卯 丁酉 壬午 甲子 己卯",
        "癸巳 乙亥 庚申 壬寅 丁巳")
NEG = ("戊申 甲寅 辛亥 乙巳 庚申", "庚子 丙午 癸卯 丁酉 壬子",
       "丁亥 癸巳 壬寅 丙申 己亥", "癸卯 丁酉 丙午 庚子 丁卯",
       "辛巳 己亥 甲申 戊寅 乙巳")
# Each tuple records table heading end, two disputed pillars, and the separate glyph note.
READINGS = {
    "jj2621": ("絕死","甲寅","丁酉","乙卯水"),
    "jj6857": ("絕死","甲寅","丁酉","乙卯水"),
    "jjTW": ("絕死","甲寅","丁酉","乙卯水"),
    "jjkr": ("死絕","甲寅","辛酉","乙卯下字有墨迹，另有细笔水"),
    "jjK": ("□絕","甲寅","辛酉","乙卯下字疑木，题尾倒数第二字墨污"),
    "wiki": ("死絕","申寅","辛酉","乙卯水"),
}


def table(rows):
    assert len(rows)==5 and all(len(r.split())==5 for r in rows)
    return {(s,e):p for s,row in zip(OFFSET,rows) for e,p in zip(COL,row.split())}


def run():
    positive = table(SELF)
    reference = table(NEG)
    assert len(NA)==len({(x[1],v) for x,v in NA.items()})==60
    assert NA["丁酉"]=="火" and NA["辛酉"]=="木"
    # Learn relation within each row from the four non-fire cells alone.
    delta = {}
    for s in OFFSET:
        deltas = {(ORDER.index(NA[reference[s,e]])-ORDER.index(e))%5
                  for e in COL if e!="火"}
        assert len(deltas)==1
        delta[s], = deltas
    assert delta=={"生":3,"旺":3,"臨官":3,"死":4,"絕":4}
    prediction = {}
    for (s,e),p in positive.items():
        b = ZHI[(ZHI.index(positive["生",e][1])+OFFSET[s]) % 12]
        assert p[1]==b and NA[p]==e
        goal = ORDER[(ORDER.index(e)+delta[s])%5]
        prediction[s,e], = [x for x in CYCLE if x[1]==b and NA[x]==goal]
    assert [prediction[s,"火"] for s in OFFSET]==["甲寅","丙午","癸巳","辛酉","己亥"]
    print("fire held out", [prediction[s,"火"] for s in OFFSET])
    # Swapping entire terminal rows on the strength of the heading alone.
    assert all(positive["死",e][1]!=positive["絕",e][1] for e in COL)
    for tag,(heading,a,b,note) in READINGS.items():
        neg = dict(reference)
        neg["生","火"], neg["死","火"] = a,b
        invalid = {k:p for k,p in neg.items() if p not in NA}
        miss = {k:p for k,p in neg.items() if p != prediction[k]}
        same = {k:p for k,p in neg.items() if p==positive[k]}
        if tag=="wiki":
            assert miss==invalid=={("生","火"):"申寅"} and not same
        else:
            assert not invalid
            assert all(p[1]==positive[k][1] for k,p in neg.items())
            assert miss==same==({("死","火"):"丁酉"} if b=="丁酉" else {})
        print(tag,heading, note, "legal",25-len(invalid),"fit",25-len(miss),
              "same slot as self",same, "mismatch",miss)
    print("profiles",Counter((a,b) for k,(_,a,b,_) in READINGS.items() if k!="wiki"))
    print("PASS")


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
