"""《子平真诠》位置与配干校验。只检验所述输入能否成立。"""
from itertools import combinations, product
from pathlib import Path
import sys

G, B = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
C = [G[i % 10] + B[i % 12] for i in range(60)]


def month(y, step):
    return G[(2 * G.index(y[0]) + 2 + step) % 10] + B[(2 + step) % 12]


def hour(d, step):
    return G[(2 * G.index(d[0]) + step) % 10] + B[step]


def run():
    for p, s in product(C, range(12)):
        m, h = month(p, s), hour(p, s)
        assert m in C and h in C
        assert m[0] == G[(G.index("丙戊庚壬甲"[G.index(p[0]) % 5]) + s) % 10]
        assert h[0] == G[(G.index("甲丙戊庚壬"[G.index(p[0]) % 5]) + s) % 10]
    assert not any(p == "辛寅" for p in C)
    assert [month("丙子", s) for s in [0, 1]] == ["庚寅", "辛卯"]
    assert [hour("甲子", s) for s in range(12) if hour("甲子", s)[0] == "辛"] == ["辛未"]
    chart = ("庚午", "乙酉", "甲子", "乙亥")
    assert month(chart[0], 7) == chart[1] and hour(chart[2], 11) == chart[3]
    edges = [(i, j, j-i-1) for i, j in combinations(range(4), 2)
             if (G.index(chart[i][0])-G.index(chart[j][0])) % 10 == 5]
    assert edges == [(0, 1, 0), (0, 3, 2)]
    def between(seq, left, right):
        return seq[left+1:right]
    n, witness, limited = 0, {}, []
    cases = dict(ym=0, yh=0, ymd=0, mdh=0, both=0, yin=0, mao=0)
    for y, s, d, t in product(C, range(12), C, range(12)):
        m, h = month(y, s), hour(d, t)
        v = y[0]+m[0]+d[0]+h[0]
        n += 1
        for k, on in [('ym', v[:2]=='甲己'), ('yh', v[0]+v[3]=='甲己'),
                      ('ymd', v[:3]=='甲庚己'), ('mdh', v[1:]=='甲庚己'),
                      ('both', v[:2]=='甲己' and '庚' in between(v, 0, 1))]:
            if on:
                cases[k] += 1
                witness.setdefault(k,(y,m,d,h))
        if v == '丙辛甲辛' and m[1] in '寅卯':
            cases['yin' if m[1]=='寅' else 'mao'] += 1
            limited.append((y,m,d,h))
    assert n == 518400
    assert len(limited) == 36 and {(m,h) for y,m,d,h in limited} == {('辛卯','辛未')}
    assert cases == dict(ym=4320,yh=5184,ymd=432,mdh=432,both=0,yin=0,mao=36)
    print(n, cases, witness, edges)


def verify_scans(folder):
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        if tag in ('sk809', 'sk811'):
            data = (folder / (tag+'.djvu')).read_bytes()
            assert len(data) == book['bytes']
            assert sha256(data).hexdigest() == book['source_sha256']
            assert data[12:20] == b'DJVMDIRM'
            assert int.from_bytes(data[25:27], 'big') == book['pages'] == {'sk809':876,'sk811':1028}[tag]
            for r in book['forms']:
                idx = 27+4*(r['page']-1)
                pos = int.from_bytes(data[idx:idx+4], 'big')
                assert pos == r['offset'] and data[pos+8:pos+12] == b'DJVU'
                size = int.from_bytes(data[pos+4:pos+8], 'big')+8
                assert size == r['form_bytes']
                assert sha256(data[pos:pos+size]).hexdigest() == r['form_sha256']
            print(tag, [p['page'] for p in book['forms']], 'verified')
            continue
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
    if len(sys.argv)>1:
        verify_scans(Path(sys.argv[1]))
