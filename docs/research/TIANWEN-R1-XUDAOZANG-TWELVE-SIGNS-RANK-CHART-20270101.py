"""Compare printed rank columns with unambiguous star-entry clauses only."""
from itertools import product, permutations
from pathlib import Path
import sys

B = '子丑寅卯辰巳午未申酉戌亥'
R = '廟樂旺'
# strings in the printed column order; ? is not identified, empty = no visible label.
GRID = [
    ('印杖毛','','紫'), ('紅異哭','','虛'), ('文刑異毛刃','紅','福貴'),
    ('福毛姚','紅庫貫','印哭'), ('貴','紅庫貫','印姚'), ('紫庫刃','祿','貫'),
    ('庫虛哭','貫刑','文刃'), ('貫異','庫','杖毛'), ('祿哭刃杖','紫','貴福'),
    ('紫','刑','毛'), ('文姚刑','','毛福'), ('壽?杖','紫印姚','貴庫貫')]
# Only explicit lists. Star-entry order varies. Do not turn missing clauses into negations.
TEXT = {
    '紫':('巳酉','申亥','子'), '貴':('辰','寅','亥'), '印':('子','卯','辰'),
    '壽':('亥','寅','酉'), '紅':('丑','',''), '庫':('午','卯未','亥巳'),
    '貫':('未','亥卯午','巳'), '福':('卯','巳','寅申'), '祿':('申','卯','巳'),
    '杖':('子申亥','','未'), '異':('丑未','辰',''), '毛':('子卯','寅','未戌'),
    '刃':('巳申','寅','午'), '刑':('寅戌','午','酉'), '姚':('卯戌','亥','辰')}
DUBIOUS = set('刃祿')
WITNESSES = {(s,b,r) for s,groups in TEXT.items() for r,bs in zip(R,groups) for b in bs}
CHART = {(s,b,r) for b,row in zip(B,GRID) for r,names in zip(R,row) for s in names if s!='?'}


def evaluate(data):
    hits = []
    for t,a,order in product(range(12),(1,-1),permutations(R)):
        n = sum((s,B[(t+a*B.index(b))%12],order[R.index(r)]) in CHART for s,b,r in data)
        hits.append((n,t,a,''.join(order)))
    return sorted(hits,reverse=True)


def run():
    assert len(GRID)==12 and all(len(row)==3 for row in GRID)
    assert len(CHART)==sum(len(c.replace('?','')) for row in GRID for c in row)
    assert len({(s,b) for s,b,r in CHART})==len(CHART)
    assert [sum(r==c for s,b,r in CHART) for c in R]==[33,16,21]
    for test in [WITNESSES, {(s,b,r) for s,b,r in WITNESSES if s not in DUBIOUS and b!='巳'}]:
        other = {(s,b,r) for s,b,r in test-CHART if any((s,b,u) in CHART for u in R)}
        missing = test-CHART-other
        print('table, text, exact, rank, absent',len(CHART),len(test),len(test & CHART),len(other),len(missing))
        print('rank:',sorted(''.join(x) for x in other),'absent:',sorted(''.join(x) for x in missing))
        results = evaluate(test)
        assert len(results)==144 and results[0]==(len(test & CHART),0,1,R)
        expected=(56,43,8,5,28) if test==WITNESSES else (45,37,5,3,23)
        assert (len(test),len(test & CHART),len(other),len(missing),results[1][0])==expected
        # t moves text labels into the chart. Moving chart labels by +7 means t=5.
        for t0,score in [(5,2),(7,3)]:
            assert (score,t0,1,R) in results
        print(results[:3],'chart +7: 2; text +7: 3')
    for base in (WITNESSES,CHART):
        for j,levels in enumerate(['廟','廟旺','廟樂旺']):
            ks = {b for s,b,r in base if s=='庫' and r in levels}
            gs = {b for s,b,r in base if s=='貫' and r in levels}
            years = ''.join(b for i,b in enumerate(B) if b in ks and B[i-1] in gs)
            assert years == ('','午','午未' if base==WITNESSES else '辰巳午未')[j]
            print(levels, years)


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
