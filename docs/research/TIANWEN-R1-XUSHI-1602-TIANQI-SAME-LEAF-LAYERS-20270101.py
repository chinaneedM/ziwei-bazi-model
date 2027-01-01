"""卷题、年款和栏位按人工录读锁定。示例年份只是逻辑反例。"""
from pathlib import Path
from itertools import product
import sys


def year(span, gz):
    stems = "甲乙丙丁戊己庚辛壬癸"
    branches = "子丑寅卯辰巳午未申酉戌亥"
    y, = [n for n in range(span[0],span[1]+1)
          if stems[(n-4)%10]+branches[(n-4)%12] == gz]
    return y


def run():
    # (current digital file, PDF one-based frame, side) -> numbered heading
    heads = {(1,8,'L'):1,(1,36,'L'):2,(2,2,'L'):3,(2,68,'L'):4,
             (3,2,'L'):5,(3,26,'L'):6,(3,53,'L'):7}
    assert list(heads.values()) == list(range(1,8))
    assert [sum(key[0]==f for key in heads) for f in range(1,5)] == [2,2,3,0]
    targets = {(2,43,'R',8):None,(2,47,'R',3):6}
    other = (2,47,'L',7)
    assert other not in targets and other[:2] == tuple(targets)[1][:2]
    for f,p,side,col in targets:
        assert max(v for (ff,pp,_),v in heads.items() if ff==f and pp<p) == 3
    pre = year((1573,1620),'壬寅')
    qi = 1621
    chong = year((1628,1644),'辛未')
    feng = 1634
    copy_note = year((1821,1850),'丁亥')
    assert (pre, chong, copy_note) == (1602,1631,1827)
    assert [v-pre for v in (qi,chong,feng,copy_note)] == [19,29,32,225]
    # Same observed copy. The two target lines have no individual year tags.
    assert pre < qi <= chong <= feng <= copy_note
    examples = list(product((pre, feng), repeat=2))
    for a,b in examples:
        assert max(b,qi) <= copy_note and max(a,b,qi,chong,feng) <= copy_note
    assert {(a<=pre,b<=pre) for a,b in examples} == set(product((True,False),repeat=2))
    print('7 headings / 4 files / 2 unanchored dates / 4 example assignments')
    print('preface, other column, career notes, collation note:',pre,qi,chong,feng,copy_note)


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
