"""卷一分表复算。未判原书是否有一套统一吉凶规则。"""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path

Z = '子丑寅卯辰巳午未申酉戌亥'
ALL = range(12)
YEAR = '紫虛貴印壽空鸞庫貫文福祿'
MONTH = '杖異毛刃刑姚'
EARLY = ('紫文鸞貴福祿印壽庫', '刑異刃杖虛哭毛姚')
LATE = ('紫貴印壽鸞庫貫文福祿', '杖異毛刃姚哭刑')
ELEM = ('哭刃鸞', '刑', '紫文杖祿', '毛姚虛', '貴福印壽庫貫異')
# 取卷一有星名的大字行。天刑不借上行“此星”，天异小注另试。
VERSE = dict(杖='子申亥未', 異='丑寅辰未', 毛='子卯未寅戌',
             刃='申巳午寅', 刑='寅酉戌', 姚='卯辰戌亥', 哭='丑申卯午')


def lists():
    names = set(YEAR + MONTH + '哭')
    polarity = set('紫文福祿印壽杖庫姚貴鸞異毛虛貫刑刃哭')
    for good, bad in (EARLY, LATE):
        assert not set(good) & set(bad)
        assert len(set(good + bad)) == len(good + bad) == 17
        assert set(good) <= set(YEAR) - {'虛'}
    a, b = map(set, map(''.join, (EARLY, LATE)))
    assert a-b == {'虛'} and b-a == {'貫'} and len(a & b) == 16
    assert a | b == names - {'空'} == polarity == set(''.join(ELEM))
    assert list(map(len, ELEM)) == [3, 1, 4, 3, 7]
    assert LATE[0] == ''.join(s for s in YEAR if s not in '虛空')
    assert set(LATE[1]) == set(MONTH + '哭') == set(VERSE)
    for y in ALL:
        p = {s: (y+7-i) % 12 for i, s in enumerate(YEAR)}
        for good, _ in EARLY, LATE:
            assert {s for s in good if (p[s]-p['虛']) % 12 in (0, 4, 6, 8)} == {'文', '庫'}
    print('前后表交集、并集', len(a & b), len(a | b), '金火木水土', list(map(len, ELEM)))


def locations(y, m):
    return dict(zip('杖異毛刃刑姚哭', (k % 12 for k in
                (-m, -m-1, -m-2, -m-3, 9+m, 1+m, 1-y))))


def test_verse(v):
    pairs = []
    for y, m in product(ALL, repeat=2):
        center = (y+6) % 12
        for star, place in locations(y, m).items():
            if center == place and Z[place] in v[star]:
                pairs.append((y, m, star))
    assert all(s != '哭' for _, _, s in pairs)
    return pairs


def body(k, h):
    return [d for d in range(1, 31) if
            ((d-1)//5*2 + int(((d-1) % 5, h) >= (2, 7))) == k]


def cases():
    items = test_verse(VERSE)
    assert len(items) == sum(len(VERSE[s]) for s in MONTH)
    base = {(y, m) for y, m, _ in items}
    print('表内星次、去重年月', len(items), len(base))
    assert len(items) == len(base) == 24
    at_dog = [(m+1, s) for y, m, s in items if y == 4]
    assert at_dog == [(1, '毛'), (2, '刑'), (10, '姚')]
    for n, s in at_dog:
        m = n - 1
        h, k = (3-m-10) % 12, (-m-10) % 12
        dates = body(k, h)
        assert dates == {'毛': [6, 7, 8], '刑': [4, 5], '姚': [13, 14, 15]}[s]
        print(n, s, Z[h], k, dates)
    for key, extra in [('異', '戌'), ('刑', '午')]:
        alt = test_verse({**VERSE, key: VERSE[key] + extra})
        print('附读', key, extra, len(alt), len({(y, m) for y, m, _ in alt}))
        if key == '刑':
            assert set(alt)-set(items) == {(0, 9, '刑')}
            assert (0, 9) not in base
        if key == '異':
            assert set(alt)-set(items) == {(4, 1, '異')}
            assert (4, 1, '刑') in items
            assert {(y, m) for y, m, _ in alt} == base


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
                image, = pdf[r['page']-1].get_images()
                assert (image[0], image[2], image[3], image[8]) == (
                    r['xref'], r['width'], r['height'], r['encoding'])
                data = pdf.xref_stream_raw(image[0])
                assert (len(data), sha256(data).hexdigest()) == (
                    r['encoded_bytes'], r['stream_sha256'])
        print(tag, len(book['images']), 'verified')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('请启用断言')
    p = ArgumentParser()
    p.add_argument('--scans', type=Path)
    args = p.parse_args()
    lists()
    cases()
    if args.scans:
        verify_scans(args.scans)
