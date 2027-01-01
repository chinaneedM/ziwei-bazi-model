"""卷六 114 幅时栏手检索引。宫位为图中所见，不以算式反填。"""
from pathlib import Path
from collections import Counter
import sys

Z = '子丑寅卯辰巳午未申酉戌亥'
# 分页闭区间。点表示未选入，不对其余十支作逐字转录。
SCREEN = (
    (383, '子..子..子...'),
    (393, '..........'),
    (403, '..........'),
    (413, '..........'),
    (423, '.子.子.子...子'),
    (433, '..........'),
    (443, '.......子亥.'),
    (453, '..........'),
    (463, '..亥子......'),
    (473, '.亥...亥....'),
    (483, '亥.子.......'),
    (493, '.子.子'),
)
# page, displayed month number, hour, life, body
# p483 intercalary 12, p478 body unread. See accompanying note.
SEEN = [
    (383,11,'子','子','子'), (386,3,'子','辰','辰'),
    (389,2,'子','卯','卯'), (424,1,'子','寅','寅'),
    (426,3,'子','辰','辰'), (428,4,'子','巳','巳'),
    (432,3,'子','辰','辰'), (450,9,'子','戌','戌'),
    (451,5,'亥','未','巳'), (465,1,'亥','卯','丑'),
    (466,2,'子','卯','卯'), (474,4,'亥','午','辰'),
    (478,1,'亥','卯',None), (483,12,'亥','寅','子'),
    (485,4,'子','巳','巳'), (494,9,'子','戌','戌'),
    (496,11,'子','子','子'),
]


def predict(m,h):
    return (Z[(m+1-Z.index(h))%12], Z[(m+1+Z.index(h))%12])


def run():
    rows = [(start+i,h) for start,s in SCREEN for i,h in enumerate(s)]
    assert [p for p,h in rows]==list(range(383,497))
    assert Counter(h for p,h in rows)=={'.':97,'子':12,'亥':5}
    assert [(p,h) for p,h in rows if h!='.']==[(p,h) for p,m,h,l,b in SEEN]
    complete = Counter()
    overlap = {}
    for p,m,h,l,b in SEEN:
        expected = predict(m,h)
        assert l==expected[0]
        other = '亥' if h=='子' else '子'
        assert predict(m,other)[0]!=l
        if b is None:
            assert p==478 and expected[1]=='丑'
            continue
        assert b==expected[1]
        complete[h]+=1
        gap = (Z.index(b)-Z.index(l))%12
        assert gap=={'子':0,'亥':10}[h]
        assert all((l,b)!=predict(month,other) for month in range(1,13))
        overlap.setdefault(l,{}).setdefault(h,[]).append((p,b))
    assert complete=={'子':12,'亥':4}
    both = {l:v for l,v in overlap.items() if len(v)==2}
    assert both=={'寅':{'子':[(424,'寅')],'亥':[(483,'子')]},
                  '卯':{'子':[(389,'卯'),(466,'卯')],'亥':[(465,'丑')]}}
    assert predict(1,'亥')!=('寅','子')
    print('screen',len(rows),'selected',len(SEEN),'pairs',dict(complete))
    print('complete pairs with same life and distinct hour',both)
    print('p478 body unresolved, prediction only',predict(1,'亥')[1])


def verify_scans(folder):
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        if tag.endswith(('.jpg','.webp','.json')):
            data = (folder/tag).read_bytes()
            assert len(data)==book['bytes'] and sha256(data).hexdigest()==book['sha256']
            if tag.endswith('.json'):
                canvases = json.loads(data)['sequences'][0]['canvases']
                assert len(canvases)==book['count']
                for row in book['canvases']:
                    c = canvases[row['canvas']-1]
                    assert c['@id']==row['id']
                    assert c['images'][0]['resource']['@id']==row['url']
            else:
                from PIL import Image
                with Image.open(folder/tag) as im:
                    assert list(im.size)==book['wh']
                    im.verify()
            print(tag, 'verified')
            continue
        assert tag=='nyp'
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
