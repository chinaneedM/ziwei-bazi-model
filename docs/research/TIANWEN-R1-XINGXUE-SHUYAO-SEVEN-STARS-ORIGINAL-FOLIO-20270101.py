"""Two input labels in B27. Test a contextual reading separately from explicit wording."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

B = '子丑寅卯辰巳午未申酉戌亥'
N = '天解 地解 紫微 龍池 鳳沼 三台 八座'.split()


def place(y, f, phoenix):
    return dict(zip(N, [B[i%12] for i in (10-f,7+f,7+y,4+f,10-phoenix,4+f,10-f)]))


def run():
    stars = ['天解','龍池','鳳沼','三台','八座']
    merged, six = [], []
    dist = Counter()
    for y,f in product(range(12),repeat=2):
        d = place(y,f,f)
        assert d['龍池']==d['三台'] and d['天解']==d['八座']==d['鳳沼']
        assert d['地解'] not in {d[k] for k in stars}
        if len({d[k] for k in stars})==1:
            merged.append((y,f))
            if d['紫微']==d['天解']:
                six.append((B[y],B[f],d['紫微']))
        dist[len(set(d.values()))]+=1
    assert len(merged)==24 and {f for y,f in merged}=={3,9}
    assert six==[('子','卯','未'),('午','酉','丑')]
    assert place(0,3,0)['鳳沼']=='戌' and place(0,3,3)['鳳沼']=='未'
    assert (B[(4+5)%12], B[(10-5)%12])==('酉','巳')
    assert dist==Counter({4:90,3:50,2:4})
    print('distinct cells',dist,'six names',six)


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
