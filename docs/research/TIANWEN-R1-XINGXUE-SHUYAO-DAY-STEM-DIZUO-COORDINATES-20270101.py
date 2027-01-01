"""Separate the hour label from a position derived from the hour's nayin."""
from pathlib import Path
import sys
G, B = '甲乙丙丁戊己庚辛壬癸','子丑寅卯辰巳午未申酉戌亥'
C = [G[i%10]+B[i%12] for i in range(60)]
NA = {x:'金火木土金火水土金木水土火木水'[i//2%15] for i,x in enumerate(C)}
BIRTH = dict(zip(G,'亥午寅酉寅酉巳子申卯'))
PEAK = dict(zip(G,'卯寅午巳午巳酉申子亥'))


def run():
    for i,g in enumerate(G):
        assert PEAK[g]==B[(B.index(BIRTH[g])+(-4 if i%2 else 4))%12]
    direct = {x:x[1] for x in C}
    stem = {x:PEAK[x[0]] for x in C}
    assert BIRTH['甲']=='亥' and BIRTH['乙']=='午'
    assert len({BIRTH[x[0]] for x in C if x[1]=='子'})==4
    for earth in '子午':
        peak = dict(zip('金木水火土','酉卯子午'+earth))
        pos = {x:peak[NA[x]] for x in C}
        assert pos['甲子']=='酉' and direct['甲子']=='子' and stem['甲子']=='卯'
        assert pos['乙酉']=='子' and direct['乙酉']=='酉'
        assert {pos[x] for x in C if x[1]=='子'}==set('子午卯酉')
        assert {x for x in C if direct[x]==pos[x]}=={'癸酉','丙子','辛卯','戊午', '庚'+earth}
        assert sum(stem[x]==pos[x] for x in C)==(8 if earth=='子' else 12)
        print('earth',earth, 'branch', [x for x in C if direct[x]==pos[x]],
              'stem',[x for x in C if stem[x]==pos[x]])
    assert B[(B.index('酉')+6)%12]=='卯'
    assert B[(B.index('子')+6)%12]=='午'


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
