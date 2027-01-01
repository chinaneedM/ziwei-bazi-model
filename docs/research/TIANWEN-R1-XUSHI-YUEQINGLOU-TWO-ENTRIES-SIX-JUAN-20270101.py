"""逐栏录入后检查卷数、邻注归属与误并。图像核验只校字节，不代替读字。"""
from pathlib import Path
import sys
import re

# PDF page, right-hand block, first main column counted from the right.
WINDOWS = (
    ("xu2", 43, 6, "玉帳元樞一卷 肘後經 紫微斗數 火珠林一卷 奇門遁甲經三卷"),
    ("xu2", 47, 2, "大統歷法二卷 紫微斗數六卷 金精鰲極擇日書六卷 六壬直指節要二卷"),
    ("yue", 66, 1, "鬼谷子黃金策 大寶赤課 紫薇斗數六卷 中天數 玉洞數 紫薇數 梅花數 皇極經世數 六壬課二卷 神課金口訣七卷"),
)
NOTES = {("xu2",43,9):"見四同", ("xu2",47,2):"抄", ("xu2",47,4):"熊宗立"}


def run():
    start, following = (2, 3), (68, 4)  # 卷题所在图次及卷次，图68左起卷四
    assert all(start[0] < p < following[0] for t,p,_,_ in WINDOWS if t=='xu2')
    assert start[1] == 3 and following[1] == start[1]+1
    rows = {}
    for tag, page, start, items in WINDOWS:
        for i, text in enumerate(items.split(), start):
            key = tag, page, i
            assert key not in rows and 1 <= i <= 10
            m = re.search(r'([一二三四五六七八九十]+)卷$', text)
            rows[key] = (text[:m.start()],m[1]) if m else (text,None)
    assert len(rows) == 19
    target = {k:v for k,v in rows.items() if v[0].endswith("斗數")}
    assert list(target.items()) == [
        (("xu2",43,8),("紫微斗數",None)),
        (("xu2",47,3),("紫微斗數","六")),
        (("yue",66,3),("紫薇斗數","六")),
    ]
    assert set(NOTES) <= rows.keys() and not set(NOTES) & target.keys()
    assert rows["xu2",47,4] == ("金精鰲極擇日書","六")
    assert rows["yue",66,6] == ("紫薇數", None)
    assert [k for k,v in rows.items() if v[1]=="六" and k not in target] == [("xu2",47,4)]
    normal = lambda s: s.replace("薇","微")
    titles = {normal(v[0]) for v in target.values()}
    assert len(titles) == 1 and len(set(target.values())) == 3
    assert normal(rows["yue",66,6][0]) not in titles
    assert sum(v[1]=="六" for v in target.values()) == 2
    print("19 columns / 3 target positions / 2 explicit six / 1 unspecified")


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
