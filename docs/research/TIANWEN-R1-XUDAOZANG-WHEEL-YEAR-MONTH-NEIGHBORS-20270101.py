"""Interval readings on the final wheels; no pixel angles as palace labels."""
from itertools import product
from pathlib import Path
import sys

S = '紫虛貴印壽空鸞庫貫昌福祿'
B = '子丑寅卯辰巳午未申酉戌亥'
K = '杖異毛刃姚刑哭'
# Each entry names the major star before a small mark in the direction
# 紫->虛->貴. The next star is also allowed. Never identify 刃 from a 刀-like mark alone.
GAPS = ['空鸞??空昌壽', '??昌?空昌鸞', '??祿??昌?',
        '祿紫虛貴空昌福', '虛貴印?空昌祿', '印壽空?空昌?', '空鸞庫?空昌印']
Z = range(12)


def chart(y, m):
    z = (7+y)%12
    branches = (-m,-m-1,-m-2,-m-3,1+m,9+m,1-y)
    return [(z-p)%12 for p in branches]


def compatible(i, c):
    return (i-S.index(c))%12 in (0,1)


def run():
    obs = [(g,k,c) for g,row in enumerate(GAPS) for k,c in enumerate(row) if c!='?']
    def tally(y0, dy, m0, dm, sample):
        return sum(compatible(chart(y0+dy*g,m0+dm*g)[k], c) for g,k,c in sample)
    models = list(product(Z,(1,-1),Z,(1,-1)))
    def search(sample):
        return sorted([(tally(*p, sample), p) for p in models], reverse=True)
    good = {(5,1,5,1),(5,1,6,1),(11,1,11,1),(11,1,0,1)}
    def perfect(sample):
        return {p for score,p in search(sample) if score==len(sample)}
    assert len(obs) == 35 and len(models) == 576 and perfect(obs) == good
    assert search(obs)[4][0] == 25
    for g in range(7):
        assert perfect([r for r in obs if r[0]!=g]) == good
        local = {(y,m) for y,m in product(Z, repeat=2)
                 if all(c=='?' or compatible(chart(y,m)[j],c) for j,c in enumerate(GAPS[g]))}
        assert local == {((a+g)%12,(b+g)%12) for a,_,b,_ in good}
    assert perfect([r for r in obs if K[r[1]] not in '刃哭']) == good
    assert [tally(*p, obs) for p in [(0,1,5,1),(5,1,0,1),(0,1,0,1)]] == [0,5,13]
    assert all(chart(y,m)==chart(y+6,m+6) for y,m in product(Z,repeat=2))
    # Additional hypotheses: free of crossing within the 5 -> 6 gap,
    # and a literal month 7 at wheel 1. Neither is assumed above.
    ordered = {p for p in good if all(
        chart(p[0]+g,p[2]+g)[j] == 5 and chart(p[0]+g,p[2]+g)[4] == 6
        for g,j in [(0,0),(5,2),(6,0)])}
    assert ordered == {(5,1,5,1),(11,1,11,1)}
    assert {p for p in good if (p[2]+1)%12+1 == 7} == {(5,1,5,1)}
    print(len(obs),len(models),sorted(good),'runner-up',search(obs)[4][0])
    for g in range(7):
        print('甲乙丙丁戊己庚'[g], B[g+5], g+6, ''.join(S[i] for i in chart(g+5,g+5)))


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
