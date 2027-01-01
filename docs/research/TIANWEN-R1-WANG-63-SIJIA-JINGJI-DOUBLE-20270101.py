"""逐处人工校录。检验归并假设，不由算式改底本。"""
from pathlib import Path
import sys


def run():
    # 右栏约法接左栏约法。规范字形，不录标点。
    n = ("九月之大運也今人行運多用約法以一歲奇八月起運便以三歲九月之大運也"
         "今人行運多用約法以一歲奇八月起運便以三歲九月過矣")
    q = ("九月之大運也今人行運多用約法以一歲奇八月起運便以三歲九月之大運也"
         "今人行運多用約法以一歲奇八月起運便以三歲九月過矣")
    # 两种不同版面接缝
    r = "九月之大運也今人行運多用約法以一歲奇八月起運便以二歲九月過" + "矣"
    k = "九月之大" + "運也今人行運多用約法以一歲奇八月起運便以二歲九月過矣"
    j = "九月之大" + "運也今人行運多用約法以一歲奇八月起運便以二歲九月過矣"
    assert n == q and k == j == r
    common = "今人行運多用約法以一歲奇八月起運便以"
    assert (n.count(common), r.count(common)) == (2, 1)
    size = len(n) - len(r)
    assert (len(n), len(r), size) == (56, 30, 26)
    # 枚举全部单段等长删节。只试可否拼合，不评版本先后。
    short = [n[:i] + n[i+size:] for i in range(len(n)-size+1)]
    assert r not in short
    control = r.replace("二歲九月", "三歲九月")
    assert [i for i, s in enumerate(short) if s == control] == list(range(29))
    assert len([i for i, s in enumerate(short) if s.replace("三歲九月", "二歲九月") == r]) == 29
    # 63日若按字面作间隔，须同时通过时差与折算。十二时辰为一日。
    branches = "子丑寅卯辰巳午未申酉戌亥"
    elapsed = (29-24)*12 + branches.index("申") - branches.index("巳")
    assert elapsed == 63
    assert elapsed * 10 == 630 and divmod(elapsed*10, 360) == (1, 270)
    assert 63*12*10 == 7560 and 63*12 != elapsed
    assert [a for a in range(1, 361) if a*10 == 630] == [elapsed]
    print("normalized spans", len(n), len(r), "gap", size, "exact cuts", short.count(r),
          "with changed numeral", short.count(control))
    print("interval", elapsed, "double-hours, folded days", elapsed*10)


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
