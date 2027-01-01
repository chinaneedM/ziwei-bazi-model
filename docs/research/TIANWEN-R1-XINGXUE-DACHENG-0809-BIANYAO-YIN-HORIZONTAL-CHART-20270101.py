"""Normalized labels by row. No joins to a production chart."""
from pathlib import Path
from collections import Counter
import sys

GAN = '甲乙丙丁戊己庚辛壬癸'
STARS = '火孛木金土月水炁計羅'
SONG = '祿暗福耗陰貴刑印囚權'
# Upper block of scan 302, right half first. Read each row right to left.
ROWS = [
    '甲火乙孛丙木丁金戊土己月庚水辛炁壬計癸羅',
    '乙孛丙木丁金戊土己月庚水辛炁壬計癸羅甲火',
    '丙木丁金戊土己月庚水辛炁壬計癸羅甲火乙孛',
    '丁金戊土己月庚水辛炁壬計癸羅甲火乙孛丙木',
    '戊土己月庚水辛炁壬計癸羅甲火乙孛丙木丁金',
    '己月庚水辛炁壬計癸羅甲火乙孛丙木丁金戊土',
    '庚水辛炁壬計癸羅甲火乙孛丙木丁金戊土己月',
    '辛炁壬計癸羅甲火乙孛丙木丁金戊土己月庚水',
    '壬計癸羅甲火乙孛丙木丁金戊土己月庚水辛炁',
    '癸羅甲火乙孛丙木丁金戊土己月庚水辛炁壬計',
]
# Repeated notes grouped by identical wording, normalized only for comparison.
NOTES = {
    '甲': '坐處陽刃食神傷官偏財六合七煞正官偏官正印',
    '丙戊庚壬': '坐處陽刃食神傷官偏財六合七煞正官偏印正印',
    '乙丁己辛癸': '坐處傷官食神正財偏財六合七煞正印偏印比肩',
}
PROSE = '祿暗福耗陰貴刑陰囚權'


def run():
    assert len(ROWS) == len(GAN) == len(SONG) == 10
    assert len(set(STARS)) == len(set(SONG)) == 10
    assert sorted(''.join(NOTES)) == sorted(GAN)
    notes = {g:[r[i:i+2] for i in range(0,20,2)] for group,r in NOTES.items() for g in group}
    for i,r in enumerate(ROWS):
        assert r[::2] == GAN[i:]+GAN[:i]
        assert r[1::2] == STARS[i:]+STARS[:i]
    for j in range(10):
        assert {r[2*j+1] for r in ROWS} == set(STARS)
    assert Counter(row[8] for row in notes.values()) == {'偏官':1,'偏印':9}
    assert [(g,ROWS[i][16:18]) for i,g in enumerate(GAN)
            if notes[g][8] != '偏印'] == [('甲','壬計')]
    assert [g for g in GAN if notes[g][7] == '正印'] == list('乙丁己辛癸')
    assert [g for g in GAN if notes[g][7] == '正官'] == list('甲丙戊庚壬')
    assert [(i,a,b) for i,(a,b) in enumerate(zip(SONG,PROSE),1) if a!=b] == [(8,'印','陰')]
    assert len(set(PROSE)) == 9
    # Restoring ten distinct names does not determine their order.
    assert PROSE[:7]+'印'+PROSE[8:] == SONG
    assert PROSE[:4]+'印'+PROSE[5:] != SONG
    print('100 pairs, 囚 column:',[(g,ROWS[i][16:18],notes[g][8]) for i,g in enumerate(GAN)])
    print('song and assignment list',SONG,PROSE)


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
