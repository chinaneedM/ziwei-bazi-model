"""卷十。K 以通行字录时柱，保持原序。异本仅做局部对照。"""
from pathlib import Path
import sys

S, B = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
K = """甲子 丙寅己巳辛未乙亥
甲寅 甲子乙丑丙寅戊辰己巳辛未
甲辰 乙丑丙寅庚午甲戌
甲午 甲子辛未壬申癸酉
甲申 乙丑丙寅己巳辛未壬申乙亥
甲戌 甲子丙寅辛卯乙亥
乙丑 戊寅己卯辛未甲申乙酉丁亥
乙卯 丙子己卯壬午甲申
乙巳 丙子壬午甲申丙戌丁亥
乙未 丙子己卯丁亥
乙酉 丙子己卯丁亥庚辰
乙亥 丙子庚辰甲申
丙子 壬辰癸巳甲申
丙寅 己丑乙亥庚寅辛卯癸巳
丙辰 庚寅甲午己亥
丙午 壬辰癸巳丙申戊戌己亥
丙申 戊子己丑癸巳
丙戌 己丑辛卯癸巳甲午丙申
丁丑 壬寅丙午戊申
丁卯 壬寅甲辰丙午辛亥
丁巳 庚子辛丑壬寅丙午丁未
丁未 壬寅丙午庚戌
丁酉 壬寅甲辰丙午辛亥
丁亥 壬寅甲辰丙午
戊子 甲寅乙卯丁巳戊午
戊寅 甲寅丁巳癸亥
戊辰 丁巳庚申癸亥乙卯
戊午 甲寅丁巳癸亥
戊申 壬子丁巳己未
戊戌 乙卯丁巳己未
己丑 甲子庚午壬申甲戌丙寅
己卯 丙寅庚午甲戌乙亥
己巳 甲子庚午甲戌乙亥
己未 甲子庚午丙寅
己酉 丙寅庚午辛未壬申
己亥 丙寅庚午壬申乙亥
庚子 丙子甲申丁亥
庚寅 丁丑癸未甲申戊寅辛巳丁亥
庚辰 辛巳壬午甲申乙酉
庚午 丙子癸未甲申丁亥
庚申 丁丑甲申乙酉
庚戌 丙子戊寅壬午癸未甲申
辛丑 戊子己丑庚寅癸巳丙申丁酉己亥
辛卯 庚寅戊子丙申
辛巳 庚寅戊子癸巳甲午丙申丁酉
辛未 戊子庚寅壬辰丁酉丙申己亥
辛酉 戊子庚寅壬辰癸巳丙申丁酉
辛亥 戊子庚寅壬辰丁酉
壬子 辛丑壬寅丙午辛亥
壬寅 庚子壬寅丁未辛亥
壬辰 壬寅甲辰己酉辛亥
壬午 壬寅癸卯甲辰丁未辛亥
壬申 庚子壬寅甲辰乙巳辛亥
壬戌 壬寅庚戌辛亥
癸丑 甲寅丙寅戊午庚申癸亥
癸卯 癸丑乙卯辛丑癸亥
癸巳 壬子甲寅庚申
癸未 甲寅丙辰癸亥
癸酉 丙辰庚申癸亥
癸亥 壬子甲寅戊午庚申癸亥"""


def expected(d, b, offset=0):
    return S[(2*(S.index(d[0])+offset)+B.index(b))%10] + b


def run():
    cycle = {S[i%10]+B[i%12] for i in range(60)}
    data = [row.split() for row in K.splitlines()]
    assert len(data) == 60 and all(len(v)%2 == 0 for d,v in data)
    table = {d:[v[i:i+2] for i in range(0,len(v),2)] for d,v in data}
    assert set(table) == cycle
    entries = [(d,h) for d,row in table.items() for h in row]
    assert len(entries)==len(set(entries))==248 and all(h in cycle for d,h in entries)
    bad = [(d,h) for d,h in entries if expected(d,h[1])!=h]
    assert [d+h for d,h in bad] == '甲戌辛卯 乙丑辛未 丙子甲申 丙寅乙亥 癸丑丙寅 癸卯辛丑'.split()
    assert [d for d,row in table.items() if len({h[1] for h in row})!=len(row)] == ['癸丑','癸卯']
    def ordered(row):
        seq = [B.index(h[1]) for h in row]
        return all(a<b for a,b in zip(seq,seq[1:]))
    print('non-increasing steps in rows', [d for d,row in table.items() if not ordered(row)])
    for d,h in bad:
        row = table[d]
        stem_fix = expected(d,h[1])
        branch_fix = [expected(d,b) for b in B if expected(d,b)[0]==h[0]]
        def check(new):
            return (new,new in row,ordered([new if x==h else x for x in row]))
        print(d,h,check(stem_fix),list(map(check,branch_fix)))
        if d in ('癸丑','癸卯'):
            assert stem_fix in row and len(branch_fix)==1
            assert check(branch_fix[0])==({'癸丑':'丙辰','癸卯':'辛酉'}[d],False,True)
    zi = [(d,h) for d,h in entries if h[1]=='子']
    print('zi',len(zi),[sum(expected(d,'子',k)==h for d,h in zi) for k in (-1,0,1)])
    assert [sum(expected(d,'子',k)==h for d,h in zi) for k in (-1,0,1)] == [0,27,0]
    assert len(zi)==27 and sum(not ordered(row) for row in table.values())==11
    for d,old,other in [('乙丑','辛未','癸未'),('丙申','戊子','戊午')]:
        assert old in table[d] and (expected(d,old[1])==old)!=(expected(d,other[1])==other)
    assert '乙亥' in table['丙寅'] and '癸亥' in table['癸卯']
    print('K',len(entries)-len(bad),len(entries))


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
