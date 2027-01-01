"""《协纪》卷35年干表。右至左的同格小字作集合，跨字段不合并。"""
from pathlib import Path
import sys

G, Z = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
MAIN = '癸己甲乙戊丙丁己庚辛戊壬'
LU = '寅卯巳午巳午申酉亥子'
PALACE = '坎艮艮震巽巽離坤坤兌乾乾'
# 文渊阁0811:989上及国图285037第23册:42。两图共用归一工作读数。
OBS = {
    '官星': '辛酉 庚申 癸子 壬亥 乙卯 甲寅 丁午 丙巳 己丑未 戊辰戌'.split(),
    '催官': list('辰巳丑寅戌亥未申')+['子午','酉卯'],
    '干鬼': list('申酉亥子寅卯巳午')+['戌辰','丑未'],
    '羊刃': list('卯辰午未午未酉戌子丑'),
    '飛刃': list('酉戌子丑子丑卯辰午未'),
    '天祿': '艮寅 震卯 巽巳 離午 巽巳 離午 坤申 兌酉 乾亥 坎子'.split(),
    '文昌': list('巳午巳午申酉亥子寅卯'),
    '魁名': '寅卯 寅卯 巳午 巳午 辰戌丑未 辰戌丑未 申酉 申酉 亥子 亥子'.split(),
    '天財': '亥子 亥子 寅卯 寅卯 巳午 巳午 辰戌丑未 辰戌丑未 申酉 申酉'.split(),
    '文魁': '午未 巳申 辰酉 戌卯 申巳 酉辰 子丑 亥寅 寅亥 卯戌'.split(),
}


def he(z):
    return Z[(1-Z.index(z)) % 12]


def positions(stems):
    return {z for z, main in zip(Z,MAIN) if main in stems}


def run():
    assert all(len(v)==10 for v in OBS.values())
    hits = {k:[] for k in OBS}
    food_pairs, main_pairs = [], []
    for i, g in enumerate(G):
        food = (i+2) % 10
        officer = ((i+6) % 10) ^ 1
        ghost = (i+6) % 10
        branch = Z[(Z.index(LU[i])+1) % 12]
        hurt = food ^ 1
        exp = {
            '官星': {G[officer]} | positions(G[officer]),
            '催官': {he(z) for z in positions(G[officer])},
            '干鬼': positions(G[ghost]),
            '羊刃': {branch},
            '飛刃': {Z[(Z.index(branch)+6) % 12]},
            '天祿': {LU[i], PALACE[Z.index(LU[i])]},
            '文昌': {LU[food]},
            '魁名': positions({g,G[i^1]}),
            '天財': positions({G[i-2],G[(i-2)^1]}),
            '文魁': {LU[hurt],he(LU[hurt])},
        }
        for k, items in exp.items():
            if set(OBS[k][i]) == items:
                hits[k].append(g)
        pair = set(OBS['文魁'][i])
        assert pair == {he(z) for z in pair}
        if pair == {LU[food],he(LU[food])}:
            food_pairs.append(g)
        if any(pair == {z,he(z)} for z in positions(G[hurt])):
            main_pairs.append(g)
    assert all(v==list(G) for k,v in hits.items() if k!='文魁')
    assert ''.join(hits['文魁']) == '甲乙庚辛'
    assert ''.join(food_pairs) == '戊己壬癸'
    assert ''.join(main_pairs) == '甲乙丁庚辛'
    print('九栏各10/10。文魁：伤官禄', *hits['文魁'], '食神禄', *food_pairs,
          '伤官居本气任选一支', *main_pairs)


def check_runtime():
    # 可选只读对照，按本仓基线运行 python -B ...py /tmp --repo
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'src'))
    from fortune_training.bazi_chart.ten_gods import ten_god_semantic_id as rel
    from fortune_training.bazi_chart.registries import HIDDEN_STEMS
    from fortune_training.bazi_application import shensha as s
    assert ''.join(HIDDEN_STEMS[z][0] for z in Z)==MAIN
    assert set(s.YANGREN_BY_STEM)==set(G[::2])
    for i,g in enumerate(G):
        for registry, target in [(s.TIANCHU_BY_STEM,OBS['文昌'][i]),
                                 (s.LU_BY_STEM,LU[i]),
                                 (s.FEIREN_BRANCH_BY_STEM,OBS['飛刃'][i])]:
            assert registry[g] == (target,)
        if i%2==0:
            assert s.YANGREN_BY_STEM[g]==(OBS['羊刃'][i],)
        for j,name in [((i+6)%10,'QISHA'),(((i+6)%10)^1,'ZHENGGUAN'),
                       ((i+2)%10,'SHISHEN'),(((i+2)%10)^1,'SHANGGUAN')]:
            assert rel(g,G[j]) == name
    print('只读对照通过：十神、藏干首位、禄、天厨、飞刃及阳干羊刃')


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
    if '--repo' in sys.argv[2:]:
        check_runtime()
