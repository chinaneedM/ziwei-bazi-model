"""文淵閣本卷三，字段摘录与条件检验。下标从子、太岁为零。"""
from pathlib import Path
import sys

Z = '子丑寅卯辰巳午未申酉戌亥'
R = '土土木火金水陽陰水金火木'
# 346下—348下。摘录每年各题的承载曜，- 为未辨，不补。
DATA = {
    '太歲': '土土木火金水陽陰水金火木',
    '太陽': '土木火金水陽陰水金火木土',
    '太陰': '火金水陽陰水金火木土土火',
    '勾':   '火-水陽陰---木土土木',
    '絞':   '----土----陽陰水',
    '厄':   '陰水--木土土木火金水陽',
    '暴':   '--金火--------',
}


def best(s):
    assert len(s) == 12 and set(s) <= set(R + '-')
    scores = [sum(c == R[(y+k) % 12] for y, c in enumerate(s)) for k in range(12)]
    top = max(scores)
    return [k for k, score in enumerate(scores) if score == top], top, 12-s.count('-')


def run():
    for name, line in DATA.items():
        print(name, best(line))
    assert best(DATA['太陰']) == ([3], 11, 12)
    assert best(DATA['勾'][:11]+'-') == ([3], 7, 7)
    assert best(DATA['勾']) == ([3], 8, 8)
    assert best(DATA['絞']) == ([9], 4, 4)
    assert best(DATA['厄']) == ([7], 10, 10)
    assert best(DATA['暴']) == ([7], 2, 2)
    assert all((a == '-') != (b == '-') for a, b in zip(DATA['厄'], DATA['暴']))
    # 只用岁、阳定位行。末例不回填表。
    pairs = [R[i] + R[(i+1) % 12] for i in range(12)]
    assert len(set(pairs)) == 12
    assert list(map(''.join, zip(DATA['太歲'], DATA['太陽']))) == pairs
    assert [Z[y] for y, c in enumerate(DATA['太陰']) if R[(y+3) % 12] != c] == ['亥']
    assert [(Z[y], k) for y in range(12) for k in range(12)
            if pairs[y] == '木土' and R[(y+k) % 12] == '火'] == [('亥', 4), ('亥', 11)]
    # 亥年火栏不整段换曜。亥、子、丑、寅、卯、戌的同宫复核。
    hai = {0:'木', 1:'土', 2:'土', 3:'火', 4:'火', 5:'金', 8:'陰', 9:'水', 11:'火'}
    for change in (False, True):
        rows = dict(hai)
        if change:
            rows.update({k:'木' for k in (3, 4, 11)})
        assert [k for k, v in rows.items() if v != R[(11+k) % 12]] == (
            [4, 11] if change else [3])
    assert R[2] == DATA['太歲'][2] == DATA['太陽'][1] == DATA['勾'][11] == '木'
    # 丙戌例官符、戊子例太阴和酉年例龙德，按明列项单验。
    assert R[(10+4) % 12] == '木'
    assert R[3] == '火' and R[(9+7) % 12] == '金'
    print('亥行唯一，太陰与勾分列，整栏改木会新增官、病两处差异')


def verify_scans(folder):
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        if tag == 'sk809':
            data = (folder / 'sk809.djvu').read_bytes()
            assert len(data) == book['bytes']
            assert sha256(data).hexdigest() == book['source_sha256']
            assert data[12:20] == b'DJVMDIRM'
            assert int.from_bytes(data[25:27], 'big') == book['pages'] == 876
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
