"""卷一星名连书。默认仅需标准库，--pdf 甲 乙 另需 PyMuPDF。"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

U = range(12)
Z = "子丑寅卯辰巳午未申酉戌亥"
OFFSETS = ((0,), (0, 4, 8), (0, 4, 6, 8))
VIEWS = tuple(tuple(frozenset((p + j) % 12 for j in js) for p in U)
              for js in OFFSETS)
PAGES = (29, 30, 31, 32, 45, 47, 48, 52, 57, 64, 65, 68, 69)


def images(path, numbers):
    import fitz
    result = []
    with fitz.open(path) as doc:
        for p in numbers:
            obj, = doc[p-1].get_images()
            ref, _, w, h, *_, encoding = obj
            raw = doc.xref_stream_raw(ref)
            result.append(dict(page=p, xref=ref, width=w, height=h, encoding=encoding,
                               encoded_bytes=len(raw), stream_sha256=sha256(raw).hexdigest()))
        return dict(bytes=path.stat().st_size, source_sha256=sha256(path.read_bytes()).hexdigest(),
                    pages=len(doc), images=result)


def verify_pdf(paths):
    evidence = json.loads(Path(__file__).with_name(Path(__file__).stem + '-evidence.json').read_text('utf8'))
    for shift, key, path in zip((0, 2), ('nlc', 'cadal'), paths):
        got = images(path, [p-shift for p in PAGES])
        for field, value in got.items():
            if value != evidence[key][field]:
                raise ValueError(f"{key}: {field}")
        print(key, len(got['images']), 'verified')


def stars(m, y):
    # m=0 正月。刑、异、哭、刃、姚、毛头依次返回。
    return tuple(n % 12 for n in (9+m, -m-1, 1-y, -m-3, 1+m, -m-2))


def centers(m, d, h, defer=True):
    k = (12*(d-1)+h-int(defer and h == 6)) // 30
    if defer:
        # 另按每五日分两段复算，第三日未时换宫。
        block, day = divmod(d-1, 5)
        assert k == block*2 + int(day > 2 or (day == 2 and h >= 7))
    return (3-m-h) % 12, (-m-k) % 12


def pairs():
    matches = [[] for _ in range(4)]
    by_view = [Counter() for _ in VIEWS]
    for m in U:
        x, i, _, b, j, r = stars(m, 0)
        for out, (left, right) in zip(matches, ((x, i), (j, i), (x, b), (j, b))):
            if left == right:
                out.append((m+1, Z[left]))
        assert [y for y in U if stars(m, y)[2] == r] == [(m+3) % 12]
        assert len({x, i, b, j}) >= 3
        assert [p for p, v in enumerate(VIEWS[2]) if {x, i, b, j} <= v] == [
            (-m-7-2*(m % 2)) % 12]
        for n, views in enumerate(VIEWS):
            for v in views:
                by_view[n][{x, i} <= v, {j, i} <= v] += 1
                assert not ({r, x, b} <= v or {j, r, x, i} <= v)
    assert matches == [[(2, '戌'), (8, '辰')], [(6, '午'), (12, '子')],
                       [(1, '酉'), (7, '卯')], [(5, '巳'), (11, '亥')]]
    rows = [[c[key] for key in [(1, 0), (0, 1), (1, 1), (0, 0)]] for c in by_view]
    assert rows == [[2, 2, 0, 140], [0, 0, 18, 126], [8, 8, 24, 104]]
    print('刑異 姚異 刑刃 姚刃', matches, '兩對分辨', rows)


def counts(days, defer):
    dist, cover, hits = Counter(), Counter(), Counter()
    for m, y in product(U, repeat=2):
        five = stars(m, y)[:5]
        x, i = five[:2]
        positions = set(five)
        for d, h in product(range(1, days+1), U):
            p, s = centers(m, d, h, defer)
            dist[sum(t in (p, s) for t in five)] += 1
            hits['命'] += x == i == p
            hits['身'] += x == i == s
            hits['俱'] += x == i == p == s
            for n, views in enumerate(VIEWS):
                vp, vs = views[p], views[s]
                cover[n, 0] += positions <= vp or positions <= vs
                cover[n, 1] += positions <= vp | vs
    row = ([hits[t] for t in '命身俱'], [dist[t] for t in range(6)],
           [[cover[n, k] for k in range(2)] for n in range(3)])
    assert sum(dist.values()) == 12**3 * days
    print(days, defer, '刑異命身俱、五名落入數、單中心與聯集', row)
    return row


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('请关闭 Python 优化以运行断言')
    parser = ArgumentParser()
    parser.add_argument('--pdf', nargs=2, type=Path)
    args = parser.parse_args()
    pairs()
    assert centers(1, 4, 4) == (10, 10)
    assert [centers(1, 3, h) for h in (6, 7)] == [(8, 11), (7, 10)]
    assert centers(0, 4, 6) == (9, 11) and stars(0, 2)[:5] == (9, 11, 11, 9, 1)
    assert counts(30, True) == ([720, 696, 48], [22860, 18932, 8184, 1728, 136, 0],
                                [[0, 0], [0, 3024], [2712, 6784]])
    assert counts(29, True) == ([696, 696, 48], [22152, 18216, 7932, 1680, 132, 0],
                                [[0, 0], [0, 2808], [2664, 6528]])
    assert counts(30, False) == ([720, 720, 48], [22860, 18740, 8220, 1860, 160, 0],
                                 [[0, 0], [0, 3240], [2760, 7040]])
    if args.pdf:
        verify_pdf(args.pdf)
