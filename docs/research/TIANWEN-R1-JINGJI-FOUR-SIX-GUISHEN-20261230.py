"""卷十四遇支，卷十五禄位，卷十八和卷三十三对读。仅校验结构，不能验证古书效验。"""
from argparse import ArgumentParser
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

S = '甲乙丙丁戊己庚辛壬癸'
B = '子丑寅卯辰巳午未申酉戌亥'
PH = '生败冠禄旺衰病死墓绝胎养'
LU = dict(zip(S, '寅卯巳午巳午申酉亥子'))
# 只录卷末的干、支。六辛人不拆成六个不同的天干。
A = {'甲':'丑','庚':'未','戊':'丑未','己':'子申'}
D = {'乙':'申子','丙':'亥酉','丁':'亥酉','壬':'巳卯','癸':'巳卯','辛':'午寅'}
TEXT = dict(zip('乙丙丁壬癸辛', ('绝败','绝死','绝死','绝死','绝死','败绝')))
MARK = {'乙申','丁亥','癸巳'}
YUN = {'丁亥','癸巳'}
P18 = {'丙酉'}
PAIR = {S[i]:S[(i+5)%10] for i in range(10)}


def check(ok, what):
    if not ok:
        raise ValueError(what)


def phase(pair, reverse=False):
    s,b=pair
    i=S.index(s)
    start=('亥午寅酉寅酉巳子申卯' if reverse else '亥亥寅寅申申巳巳申申')[i]
    return PH[((B.index(b)-B.index(start))*(-1 if reverse and i%2 else 1))%12]


def pairs(d):
    return {s+b for s in d for b in d[s]}


def audit():
    a,d=pairs(A),pairs(D)
    check(set(A).isdisjoint(D) and set(A)|set(D)==set(S), '十干')
    check((len(a),len(d))==(6,12),'十八条关系')
    x,y=({p[1] for p in z} for z in (a,d))
    check((len(x),len(y),x&y,set(B)-(x|y))==(4,8,set('子申'),set('辰戌')), '支的交并')
    check('庚丑' not in a and '甲未' not in a,'不补')
    for s,bs in D.items():
        check(''.join(phase(s+b) for b in bs)==TEXT[s],s)
    check({phase('己'+b) for b in A['己']}==set('生旺'),'己人不依词序')
    for p,ab in {'乙申':'绝胎','己申':'生败','乙子':'败病','己子':'旺绝'}.items():
        check(phase(p)+phase(p,True)==ab,p)
    candidates={s+b for s,b in d if LU[PAIR[s]]==b}
    check(candidates==MARK|P18, '五合对干禄')
    check({p for p in candidates if phase(p)=='绝'}==MARK, '卷十四三标')
    check(YUN < MARK and all(phase(p)=='绝' for p in YUN), '卷三十三')
    check({p for p in d if phase(p)=='绝'}-MARK=={'丙亥','壬巳','辛寅'},'仅绝不充分')
    # 现代常见藏干仅作竞争模型，考察这十二条中有没有合干。
    hidden=dict(zip(B,('癸','己癸辛','甲丙戊','乙','戊乙癸','丙戊庚',
                       '丁己','己丁乙','庚壬戊','辛','戊辛丁','壬甲')))
    extra={s+b for s,b in d if PAIR[s] in hidden[b]} - candidates
    check(extra=={'辛寅'} and LU['丙']=='巳','辛寅')
    cycle=[S[n%10]+B[n%12] for n in range(60)]
    check((set(cycle)&candidates)==YUN,'同柱限制')
    # 一个年干配六个年柱，一个所遇支配五个日柱。这里没有声称任意四柱历法可达。
    check(all(sum(yr[0]+day[1]==p for yr,day in product(cycle,repeat=2))==30
              for p in candidates),'年干见日支')
    # 只让月日时在12支上独立取值，比较增加月位时新增的“仅月命中”。
    counts=[]
    for s,bs in D.items():
        n=sum(m in bs and j not in bs and h not in bs for m,j,h in product(B,repeat=3))
        check(n==2*10*10,s)
        counts.append(n)
    print('四神/六贵神 6+12, 子申交叠。仅月新增',sum(counts),'/',6*12**3)
    print('对干禄',sorted(candidates),'再限绝',sorted(MARK),'同柱能取',sorted(YUN),'藏干另见',extra)


def verify(root):
    import fitz
    files=json.loads(Path(__file__).with_name(Path(__file__).stem+'-evidence.json').read_text(encoding='utf-8'))['images']
    n=0
    for fn,info in files.items():
        path=root/fn
        check(path.stat().st_size==info['bytes'] and sha256(path.read_bytes()).hexdigest()==info['sha256'],fn)
        with fitz.open(path) as doc:
            check(len(doc)==info['total'],fn)
            for p,t in info['pages'].items():
                (img,)=doc[int(p)-1].get_images()
                raw=doc.xref_stream_raw(img[0])
                rec=dict(xref=img[0],filter=img[8],width=img[2],height=img[3],
                         bytes=len(raw),sha256=sha256(raw).hexdigest())
                check(t==rec,fn+p)
                n+=1
    check((len(files),n)==(8,17),'总数')
    print('8 PDFs, 17 image streams PASS')


if __name__=='__main__':
    cli=ArgumentParser()
    cli.add_argument('--dir',type=Path)
    args=cli.parse_args()
    audit()
    if args.dir:
        verify(args.dir)
