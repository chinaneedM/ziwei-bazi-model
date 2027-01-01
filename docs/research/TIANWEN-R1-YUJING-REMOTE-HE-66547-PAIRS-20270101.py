"""Compare selected three printed pairs to explicit hypotheses only."""
from itertools import combinations, product
from pathlib import Path
import sys
B, G = '子丑寅卯辰巳午未申酉戌亥', '甲乙丙丁戊己庚辛壬癸'
HIDDEN = dict(zip(B, '癸 己癸辛 甲丙戊 乙 戊乙癸 丙戊庚 丁己 己丁乙 庚壬戊 辛 戊辛丁 壬甲'.split()))
LU = dict(zip(G, '寅卯巳午巳午申酉亥子'))
COMBINE = dict(zip(G, G[5:] + G[:5]))


def pair(a, b):
    return ''.join(sorted([a,b],key=B.index))


def run():
    all_pairs = {a+b for a, b in combinations(B, 2)}
    given = {pair(*s) for s in ('申卯','子巳','亥午')}
    six = {s for s in all_pairs if sum(map(B.index,s))%12 == 1}
    triple = {a+b for a,b in all_pairs if (B.index(a)-B.index(b))%4 == 0}
    main = {a+b for a,b in all_pairs if COMBINE[HIDDEN[a][0]] == HIDDEN[b][0]}
    lu = {pair(LU[g], LU[COMBINE[g]]) for g in G}
    matches = {a+b:[x+y for x,y in product(HIDDEN[a], HIDDEN[b]) if COMBINE[x] == y]
               for a,b in all_pairs}
    any_match = {s for s in all_pairs if matches[s]}
    mutual = {a+b for a,b in all_pairs
              if {COMBINE[x] for x in HIDDEN[a]} == set(HIDDEN[b])}
    assert len(all_pairs) == 66 and len(six) == 6 and len(triple) == 12
    for name, group in [('六合',six),('主气',main),('双禄',lu),('任一',any_match),('全配',mutual)]:
        print(name, len(group), 'hit',len(group & given),'extra',len(group-given),
              'without trine/六合',len(group-triple-six),sorted(group-triple-six-given))
    print('ties', {s:matches[s] for s in sorted(given|lu)},sorted(mutual))
    assert [len(x) for x in (main,lu,any_match,mutual)] == [7,5,30,2]
    assert given - main == {'子巳'} and not (given & six)
    assert lu - given == {'寅午','巳酉'} and lu - triple == given
    assert lu <= any_match and len(any_match-triple-six)==22
    assert mutual == {'丑寅','午亥'}
    assert matches['午亥'] == ['丁壬','己甲']
    assert matches['子巳'] == ['癸戊'] and matches['卯申'] == ['乙庚']
    assert {s for s in any_match if s in lu and s not in triple} == given
    # Independent check against explicit pairs and table in the project, if present.
    pairs = {frozenset(x) for x in ('甲己','乙庚','丙辛','丁壬','戊癸')}
    assert all((frozenset((a,b)) in pairs)==(COMBINE[a]==b) for a,b in product(G,repeat=2))
    assert lu == {a+b for a,b in combinations(B,2) if any({LU[x] for x in pair_} == {a,b} for pair_ in pairs)}
    path = Path(__file__).resolve().parent.parent.parent/'src/fortune_training/bazi_facts.py'
    if path.is_file():
        import ast
        tree = ast.parse(path.read_text(encoding='utf8'))
        value, = [ast.literal_eval(node.value) for node in tree.body if isinstance(node, ast.Assign)
                  if any(getattr(t,'id',None)=='HIDDEN_STEMS' for t in node.targets)]
        assert {k:''.join(v) for k,v in value.items()} == HIDDEN
    # Visible stem and branch double match in the printed example.
    assert COMBINE['丙'] == '辛' and pair('午','未') in six
    assert '午未' not in given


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
