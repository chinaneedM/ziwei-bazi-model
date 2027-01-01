"""官、印、合的角色检验及同类解释的可区分性。"""
from pathlib import Path
import sys
from itertools import product

G, B = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
C = [G[i%10]+B[i%12] for i in range(60)]


def role(g):
    i = G.index(g)
    def other(step):
        return G[2*((i//2+step)%5)+1-i%2]
    return G[(i+5)%10],other(-2),other(-1)


def run():
    for g in G:
        for j in range(3):
            assert sum(role(x)[j]==g for x in G)==1
    assert role('甲')[:2]==('己','辛')
    assert role('乙')[1:]==('庚','壬')
    assert role('辛')==('丙','丙','戊')
    assert [x for x in G if role(x)[2]=='壬']==['乙']
    assert [x for x in G if role(x)[1:] == ('丙','壬')]==[]
    for g in '甲乙辛':
        print(g,*role(g))
    long = '甲以己為天合辛為天官乙以庚為天官壬為印綬'
    short = '甲以己為天合辛以庚為天官壬為印綬'
    tonghui = '甲以己為天合辛以丙為天官壬為印綬'
    # For alignment only. Normalized 己 at the first disputed position.
    assert long.replace('辛為天官乙以','辛以') == short
    assert short.replace('以庚','以丙') == tonghui
    def gap(x,y):
        return (B.index(x[1])-B.index(y[1]))%12 in (2,10)
    def props(x,y):
        i,j = G.index(x[0]),G.index(y[0])
        return (i%2==j%2,i//2==j//2,i==j)
    rows = [props(x,y) for x,y in product(C,repeat=2) if gap(x,y)]
    assert len(rows)==600
    counts = [sum(col) for col in zip(*rows)]
    assert counts==[600,120,120]
    assert all(e==s for p,e,s in rows)
    for x,y in [('己巳','辛未'),('庚午','壬申'),('戊辰','壬午')]:
        assert gap(x,y) and props(x,y)==(True,False,False)
    assert props('戊辰','戊午')==(True,True,True)
    print('gap, same polarity, same phase, same stem',len(rows),*counts)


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
