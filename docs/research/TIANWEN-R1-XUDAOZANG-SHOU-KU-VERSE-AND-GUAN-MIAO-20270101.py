"""正文保持原顺序。标签匹配只检验内部相容性，不能裁移文。"""
from pathlib import Path
import sys

Z = "子丑寅卯辰巳午未申酉戌亥"
R = range(12)
NATAL = "紫虛貴印壽空鸞庫貫文福祿"
MOVING = "紫鸞文貴虛印壽福祿庫貫"
NOTES = {"壽":"亥酉戌", "庫":"卯巳亥午", "貫":"卯巳午未亥"}
# 分列庙、旺、乐。支列中的己形字按巳试读，另测试删去巳。
TIER = {"壽":("亥","酉","寅"), "庫":("午","亥巳","卯未"), "貫":("未","巳","亥卯午")}


def pair(seq,start,step):
    return tuple(Z[(start+step*seq.index(s))%12] for s in "庫貫")


def count(models,k,g):
    return [(a,b,c) for a,(b,c) in models if b in k and c in g]


def run():
    groups = (("庫","庫","庫貫"), ("壽",)*4)
    def score(titles,blocks):
        return sum(t in v for t,block in zip(titles,blocks) for v in block)
    assert [score("壽庫",groups),score("壽庫",groups[::-1]),score("庫壽",groups)] == [0,7,7]
    assert set("巳亥午") <= set(NOTES["庫"]) and set("亥酉") <= set(NOTES["壽"])
    # 异体、近形先按通行字归并，仅检测规范录文两处读差。
    prefix = "雖然天庫號孤神吉曜相逢時有名最喜逢危中有救一生"
    poems = [prefix+w+"作閑人" for w in ("閑樂","幽雅")]
    assert len(poems[0])==len(poems[1])==28
    assert [i for i,(a,b) in enumerate(zip(*poems),1) if a!=b] == [24,25]
    n = [(Z[y],pair(NATAL,y+7,-1)) for y in R]
    assert all(k==y and g==Z[(Z.index(y)-1)%12] for y,(k,g) in n)
    assert count(n,NOTES["庫"],NOTES["貫"])==[("午","午","巳")]
    def trial(i,drop=False):
        k,g = (''.join(TIER[s][:i]) for s in "庫貫")
        if drop:
            k,g = k.replace("巳",""),g.replace("巳","")
        return count(n,k,g)
    assert trial(1)==[]
    assert trial(2)==[("午","午","巳")]
    assert trial(3)==trial(2)+[("未","未","午")]
    assert trial(2,True)==[] and trial(3,True)==[("未","未","午")]
    # 只取共同支集合会丢掉等第以及先后。
    assert set(''.join(TIER["庫"]))==set(''.join(TIER["貫"]))==set("卯巳午未亥")
    assert count(n,"午","巳午未亥卯")==[("午","午","巳")]
    assert count(n,"卯巳午未亥","未")==[]
    for depth in (1,2,3):
        print("natal", depth,trial(depth),"without si",trial(depth,True))
    for step in (1,-1):
        moving = [(Z[i],pair(MOVING,i,step)) for i in R]
        answer = count(moving,"午","未")
        assert answer==([("酉","午","未")] if step==1 else [])
        print("moving, first palace",step,answer)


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
