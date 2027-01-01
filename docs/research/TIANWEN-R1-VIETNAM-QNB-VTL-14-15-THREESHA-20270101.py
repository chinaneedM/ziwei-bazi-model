"""越译注文的条件复算。表以人工核读为输入，不把逐星位置归入古诀。"""
from collections import Counter
from pathlib import Path
import sys

H = '命兄妻子财疾迁奴官田福父'
Z = '子丑寅卯辰巳午未申酉戌亥'
VN = dict(zip('Tý Sửu Dần Mão Thìn Tị Ngọ Mùi Thân Dậu Tuất Hợi'.split(), Z))
VN['Tí'] = '子'
ROWS = ('寅午戌','申子辰','亥卯未','巳酉丑')
NAMED = '奏书 将军 直符'.split()


def convert(s):
    return ''.join(VN[term] for term in s.split())


def run():
    first = '命财疾妻福官'
    common = first + '奴迁子兄父田'
    q = first + '奴迁疾财子妻兄命命'
    direct = first + ''.join(H[(H.index('官') - n) % 12] for n in range(1,10))
    assert len(common) == len(set(common)) == len(H) and set(common) == set(H)
    assert q[:14] == direct[:14] and direct[14] == '父' and q[14] == '命'
    assert [i for i,(x,y) in enumerate(zip(common,q),1) if x!=y] == [9,10,11,12]
    assert set(H)-set(q) == set('父田')
    assert Counter(q)['命'] == 3
    print(common,q,direct)
    holds = [i for i in range(6,15) if direct[:i]+direct[i-1]+direct[i:14] == q]
    assert holds == [14]
    for m in range(12):
        def palace(p):
            return Z[(m - H.index(p)) % 12]
        assert palace(q[-1]) == Z[m]
        assert palace(direct[-1]) == Z[(m+1)%12]

    south = ('亥卯未','巳酉丑','申子辰','寅午戌')
    q_table = tuple(map(convert, ('Hợi Mão Mùi','Tị Dậu Sửu','Thân Tý Thìn','Dần Ngọ Tuất')))
    v_table = tuple(map(convert, ('Hợi Mão Mùi','Tị Dậu Sửu','Thân Tí Thìn','Dần Tuất Ngọ')))
    assert south == q_table
    assert v_table[-1] == '寅戌午'
    assert all(set(x)==set(y) for x,y in zip(south,v_table))
    assert convert('Dần Ngọ Tuất') == ROWS[0] and v_table[0] == '亥卯未'
    diffs = [(year,name,x,y) for years,qrow,vrow in zip(ROWS,q_table,v_table)
             for year in years for name,x,y in zip(NAMED,qrow,vrow) if x!=y]
    assert len(diffs) == 6
    assert set(diffs) == {(y,n,a,b) for y in '巳酉丑' for n,a,b in
                          [('将军','午','戌'),('直符','戌','午')]}
    print('same membership, conditional name changes',diffs)
    # Rotate the year branch independently of the birth branch at equal offsets.
    def row(x):
        return next(v_table[i] for i,s in enumerate(ROWS) if x in s)
    overlap = [all(row(Z[b]) == row(Z[(b+d)%12]) for b in range(12)) for d in range(12)]
    assert [d for d,ok in enumerate(overlap) if ok] == [0,4,8]
    assert row('寅')=='亥卯未' and row('卯')=='申子辰'
    print('birth/annual indistinguishable at offsets', [d for d,ok in enumerate(overlap) if ok])


def verify_scans(folder):
    import hashlib
    import json
    import fitz
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, m in json.loads(manifest.read_text(encoding='utf8')).items():
        path = folder / (tag+'.pdf')
        assert path.stat().st_size == m['bytes']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == m['source_sha256']
        with fitz.open(path) as d:
            assert len(d) == m['pages']
            for page in m['streams']:
                indices = d[page['page']-1].get_contents()
                assert indices and indices == [s['xref'] for s in page['streams']]
                for s in page['streams']:
                    assert hashlib.sha256(d.xref_stream_raw(s['xref'])).hexdigest() == s['sha256']
        print(tag, [p['page'] for p in m['streams']], 'verified')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run without -O")
    run()
    if len(sys.argv) > 1:
        verify_scans(Path(sys.argv[1]))
