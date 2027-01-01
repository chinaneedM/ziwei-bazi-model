"""三方与本宫的反例。枚举无闰月、无运限的十二年支乘十二月。"""
from itertools import product
from pathlib import Path
import sys

Z = "子丑寅卯辰巳午未申酉戌亥"
R = range(12)
ALL = list(product(R, repeat=2))
GOOD = dict(杖="子申亥未", 異="丑寅辰未", 毛="子卯未寅戌", 刃="申巳午寅",
            刑="寅酉戌", 姚="卯辰戌亥", 哭="丑申卯午")
SEVEN = "杖異毛刃刑姚哭"
EIGHT = SEVEN+"虛"
TRI = (0,4,8)
FULL = (0,4,6,8)
WINDOWS = ((0,),(4,8),(4,6,8),TRI,FULL)


def positions(y,m):
    p = {s:(y+7-i)%12 for i,s in enumerate("紫虛貴印壽空鸞庫貫文福祿")}
    p.update({s:(-m-i)%12 for i,s in enumerate("杖異毛刃")})
    p.update(刑=(m+9)%12, 姚=(m+1)%12, 哭=(1-y)%12)
    return p


def active(p, center, offsets, group=SEVEN, except_at=None):
    return {s for s in group if (p[s]-center)%12 in offsets
            and Z[p[s]] not in (except_at or {}).get(s,"")}


def clear(target, area, group=SEVEN, sites=Z, except_at=None):
    result = set()
    for y,m in ALL:
        p = positions(y,m)
        if Z[p[target]] in sites and not active(p,p[target],area,group,except_at):
            result.add((y,m))
    return result


def ids(rows):
    return [Z[y]+str(m+1) for y,m in sorted(rows)]


def run():
    for m,c in ALL:
        p = positions(0,m)
        assert len(active(p,c,TRI,"杖異毛刃")) == 1
        assert len(active(p,c,FULL,"杖異毛刃")) >= 1
    for y,m in ALL:
        p = positions(y,m)
        assert (p["祿"]==p["毛"]) == ((m+y)%12==2)
        assert (p["福"]-p["祿"])%12==1 and (p["文"]-p["祿"])%12==2
        assert (p["虛"]-p["庫"])%12==6
    expect = {("祿",Z):(80,36,28,0,0),("印",Z):(80,36,28,0,0),
              ("庫",Z):(80,36,28,0,0),("祿","巳申"):(13,6,5,0,0),
              ("庫","巳午亥"):(21,9,8,0,0)}
    for (t,z),values in expect.items():
        for group in (SEVEN,EIGHT):
            clean = [clear(t,a,group,z) for a in WINDOWS]
            n = tuple(map(len,clean))
            desired = (values if group==SEVEN or t!="庫" else values[:2]+(0,0,0))
            assert n==desired and not clean[0] & clean[1]
            print(t,z,len(group),n)
    two = {(y,m) for y,m in ALL if y in (0,9)}
    assert ids(two-clear("祿",(0,),"毛","巳申")) == ["子3","酉6"]
    assert len(clear("祿",(0,),"毛"))==132
    assert len(clear("祿",(0,),"毛","巳申")-clear("祿",(0,),SEVEN,"巳申"))==9
    assert active(positions(0,1),8,(0,))=={"刃"}
    assert active(positions(0,2),8,FULL)=={"毛"}
    assert active(positions(0,6),8,FULL)=={"毛"} and not active(positions(0,6),8,(0,))
    variants = (GOOD,dict(GOOD,異=GOOD["異"]+"戌",刑=GOOD["刑"]+"午"))
    for t,z,checks in [("祿","巳申",[(5,2),(5,2)]),("庫","巳午亥",[(10,5),(11,5)]),
                       ("庫",Z,[(42,25),(45,28)])]:
        for exc,n in zip(variants,checks):
            it = [clear(t,w,SEVEN,z,exc) for w in (TRI,FULL)]
            assert tuple(map(len,it))==n
            print(t,len(z),n,ids(it[1]))
    assert ids(clear("祿",FULL,SEVEN,"巳申",GOOD))==["子1","子5"]
    assert ids(clear("庫",FULL,SEVEN,"巳午亥",GOOD))==["午1","午8","午9","亥2","亥4"]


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
