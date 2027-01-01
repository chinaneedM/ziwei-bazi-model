"""Constrained reading of two examples. No chart interpretation."""
import sys
from pathlib import Path

S,B = '甲乙丙丁戊己庚辛壬癸','子丑寅卯辰巳午未申酉戌亥'
C = [S[i%10]+B[i%12] for i in range(60)]


def hour(day, h):
    start = dict(zip(S, '甲丙戊庚壬'*2))[day[0]]
    return S[(S.index(start)+h)%10]+B[h]


def run():
    space = {(d,hour(d,h)) for d in C for h in range(12)}
    assert len(space)==720 and all(t in C for d,t in space)
    D = {(d,t) for d,t in space if d[0]=='甲'}
    H = {(d,t) for d,t in space if t[0]=='甲'}
    E = {(d,t) for d,t in space if d[1]=='辰' and t[0]=='乙'}
    P = {(d,t) for d,t in space if t[1] in '卯酉'}
    assert not any(x in C for x in ('甲卯','甲酉','乙辰'))
    assert {t for d,t in D&H} == {'甲子','甲戌'}
    assert list(map(len,(D,H,D-H,H-D,D&H,D|H,E,P)))==[72,72,60,60,12,132,6,120]
    assert (D-H)&P == {(d,t) for d in C if d[0]=='甲' for t in ('丁卯','癸酉')}
    assert not H&P
    assert E&P == {('戊辰','乙卯'),('庚辰','乙酉')}
    assert E&D == {('甲辰','乙丑'),('甲辰','乙亥')}
    assert len((D&H)|E)==18 and len((D|H)|E)==136
    assert len(((D&H)|E)&P)==2 and len(((D|H)|E)&P)==14
    assert ('甲子','丁卯') in (D-H)&P and ('乙丑','甲申') in H-D
    print('day-only 60, hour-only 60, both 12, either 132. With Chen/Yi: 18 or 136.')
    print('Chen/Yi',sorted(E),'at Mao/You',sorted(E&P))
    if '--engine' in sys.argv:
        from datetime import date, datetime, time, timedelta
        from fortune_training.calendar_foundation.sexagenary import (
            five_rats_hour_pillar, sexagenary_day_pillar)
        for i,d in enumerate(C):
            source = date(2000,1,7)+timedelta(days=i)
            assert sexagenary_day_pillar(source)==d
            for h in range(12):
                stamp = datetime.combine(source,time(2*h))
                assert five_rats_hour_pillar(stamp,source)==hour(d,h)
        print('read-only 720/720 hour pairs agree')


def verify_scans(folder):
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        if tag in ('c83', 'd83'):
            data = (folder / (tag+'.djvu')).read_bytes()
            assert len(data) == book['bytes']
            assert sha256(data).hexdigest() == book['source_sha256']
            assert data[12:20] == b'DJVMDIRM'
            assert int.from_bytes(data[25:27], 'big') == book['pages'] == {'c83':206,'d83':198}[tag]
            for r in book['forms']:
                idx = 27+4*(r['page']-1)
                pos = int.from_bytes(data[idx:idx+4], 'big')
                assert pos == r['offset'] and data[pos+8:pos+12] == b'DJVU'
                size = int.from_bytes(data[pos+4:pos+8], 'big')+8
                assert size == r['form_bytes']
                assert sha256(data[pos:pos+size]).hexdigest() == r['form_sha256']
            print(tag, [p['page'] for p in book['forms']], 'verified')
            continue
        assert tag in ('m84','h83','m83','jn5','jq3','jk4','jc5')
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
    for arg in sys.argv[1:]:
        if arg != '--engine':
            verify_scans(Path(arg))
