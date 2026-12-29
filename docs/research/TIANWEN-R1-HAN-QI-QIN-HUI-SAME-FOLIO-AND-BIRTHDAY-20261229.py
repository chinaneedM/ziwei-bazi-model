"""韩、秦同叶。儒略元旦为 1，年尾允许延入次年。只需标准库。
python3 FILE [calendarData.js [cacheDir]]
"""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import accumulate, product
import json
from pathlib import Path
import sys

G = "甲乙丙丁戊己庚辛壬癸"
B = "子丑寅卯辰巳午未申酉戌亥"
CYCLE = [G[i % 10]+B[i % 12] for i in range(60)]
# 只截取参与校验的朔、节。L 月从一数，S 小寒为零，立春为二。
LS = {1008:{7:217,8:247},1090:{10:299,11:328,12:358},1091:{1:23},
      1142:{12:353},1143:{12:372}}
SS = {1008:{14:214,16:244},1090:{18:273,20:304,22:334},1091:{0:0,2:30}}

def eq(x, y):
    if x != y:
        raise ValueError((x, y))
    return x


def day(y,n):
    return CYCLE[(1721423+365*(y-1)+(y-1)//4+n+49) % 60]


def add(d, offset):
    return CYCLE[(CYCLE.index(d)+offset) % 60]


def hour(d, b):
    return CYCLE[(12*(G.index(d[0]) % 5)+B.index(b)) % 60]



def diff(a,b):
    return (CYCLE.index(b)-CYCLE.index(a)) % 60


def jd(y,n):
    return 1721423+365*(y-1)+(y-1)//4+n


def target(pillar):
    return add(pillar,12)


def matches(w):
    return [i for i,p in enumerate(w) if p == target(w[0])]


def han():
    y = eq(1075-68+1,1008)
    eq(CYCLE[(y-4)%60],"戊申")
    # 己未在七月，八月己丑朔。允许中间闰七月，或无闰。
    gap = eq(diff("己未","己丑"),30)
    cases = [(dur,k) for j in (1,2) for dur in product((29,30),repeat=j)
             for k in range(dur[0]) if (sum(dur)-k)%60==gap]
    # 有闰七月时，通常七月末日距八月朔最少三十日。
    eq(cases,[((30,),0),((29,29),28),((30,29),29)])
    # 当月内还需容纳随后一天庚申。闰七月的两个解中己未已是通常七月末日。
    eq([(dur,k) for dur,k in cases if k+1<dur[0]],[((30,),0)])
    eq([day(y,k) for k in (217,218,238,247)],["己未","庚申","庚辰","己丑"])
    eq([jd(y,k) for k in (218,238)],[2089447,2089467])
    eq(day(y,218),add("己未",1))
    # 两读的立秋、白露，不以月日反定气策。
    F = 10100*36
    W = (716497+7)*3688970*36
    eq(divmod(W%(60*F),F),(4,2480*36))
    eq(day(y,-14),"戊辰")
    for r,expected in [(2207,[(214,5286,9),(244,9700,15)]),
                       (3207,[(216,86,9),(246,6500,15)])]:
        step = 15*F+r*36+3
        terms = []
        for i in (15,17):
            a = W+i*step
            terms.append((-14+a//F-W//F,*divmod(a%F,36)))
        eq(terms,expected)
        eq((step*24-3688970*36)//36,24*(r-2207))
        eq(all(terms[0][0]<k<terms[1][0] for k in (218,238)),True)
        print("气策",r,terms)
    # 戊年寅起甲。申月庚申，辰时庚辰。保留月干、日干、时干及辰时，穷举全月。
    eq(add("甲寅",6),"庚申")
    candidates = []
    for k in range(217,247):
        d = day(y,k)
        if d[0]=="庚":
            w = ["戊申","庚申",d,hour(d,"辰")]
            eq(w[3],"庚辰")
            candidates.append((k-216,d,matches(w)))
    eq(candidates,[(2,"庚申",[1,2]),(12,"庚午",[1]),(22,"庚辰",[1])])
    eq([k-216 for k in range(217,247) if hour(day(y,k),"辰")=="庚辰"],[2,7,12,17,22,27])
    print("韩",candidates)


def qin():
    eq(1155-66+1,1090)
    eq(CYCLE[(1090-4)%60],"庚午")
    eq([day(1090,k) for k in (299,302,305,358,362,382,388)],
       ["壬辰","乙未","戊戌","辛卯","乙未","乙卯","辛酉"])
    eq(day(1091,17),day(1090,382))
    eq([jd(1090,k) for k in (302,362,382)],[2119482,2119542,2119562])
    eq([1+diff(p,q) for p,q in [("己未","癸未"),("癸未","乙巳"),("辛卯","乙卯")]],
       [25,23,25])
    eq([day(1142,353+x) for x in (0,24)],["己未","癸未"])
    eq([day(1143,372+x) for x in (0,22)],["癸未","乙巳"])
    # 庚年寅起戊，考丑月时小寒为翌年序0，十一月朔以外不借当年小寒。
    eq([add("戊寅",m-1) for m in (9,10,11,12)],["丙戌","丁亥","戊子","己丑"])
    for m,d,l1,l2,t1,t2,expected in [
        ("丁亥","乙未",299,328,304,334,([302],[])),
        ("己丑","乙卯",358,365+23,365+0,365+30,([382],[382])),
    ]:
        def hits(i,j):
            return [n for n in range(i,j) if day(1090,n)==d]
        eq((hits(l1,l2),hits(t1,t2)),expected)
        eq(matches(["庚午",m,d,hour(d,"午")]),[3])
        eq(hour(d,"午"),"壬午")
        print("秦",m,d,expected)
    eq(diff("乙未","乙卯"),20)
    eq(382-302,80)
    eq(day(1090,362),day(1090,302))


def fengyuan():
    # 《畴人传》所记李锐补法。以次岁天正冬至为中心，两边等分。非奉元历原本。
    f,yr,p = 23700,8656273,699875
    eq(83185277-(1281-1074),83185070)
    w = eq((83185070+1091-1074)*yr,720072822600751)
    def unpack(a):
        i,r = divmod(a,f)
        n = i-w//f+350
        return n,eq(day(1090,n), CYCLE[i%60]),r
    eq(unpack(w),(350,"癸未",451))
    eq(day(1090,349),"壬午")
    terms = [unpack(w+Q(k*yr,24)) for k in (-3,-1,1,3)]
    eq(terms,[(304,"丁酉",Q(68935,8)),(334,"丁卯",Q(455351,24)),
              (365,"戊戌",Q(135097,24)),(395,"戊辰",Q(127881,8))])
    moons = [unpack(w-w%p+j*p) for j in (-1,0,1,2)]
    eq(moons,[(299,"壬辰",10400),(328,"辛酉",22975),
              (358,"辛卯",11850),(388,"辛酉",725)])
    eq([add(g,-k) for g,k in [("戊戌",6),("己亥",7),("戊子",27),
                              ("丙午",15),("乙未",4)]],["壬辰","壬辰","辛酉","辛卯","辛卯"])
    step = Q(yr,24*f)
    # 冬至取壬午或癸未任一日内点，月节相对它的前后关系统一平移。
    eq(303 < 349-3*step and 351-3*step < 362,True)
    eq(351-step < 362 < 363 < 349+step,True)
    eq(351+step < 382 < 383 < 349+3*step,True)
    print("李锐补法",terms,moons)


def check():
    for p in CYCLE:
        eq(target(p)[1],p[1])
        eq(target(p)[0],G[(G.index(p[0])+2)%10])
    han()
    qin()
    fengyuan()

def verify():
    m = json.loads(Path(__file__).with_name(Path(__file__).stem+"-evidence.json").read_text(encoding="utf-8"))
    if len(sys.argv) > 1:
        data = Path(sys.argv[1]).read_bytes()
        eq(sha256(data).hexdigest(),m["table"]["sha256"])
        s = data.decode()
        def table(name):
            return json.JSONDecoder().raw_decode(s[s.index("[",s.index("function "+name+"()")):])[0]
        l,q = table("ChineseToGregorian"), table("calendricalSolarTerms")
        for y,items in LS.items():
            eq(l[y+105][0],y)
            for k,n in items.items():
                eq(l[y+105][k], n)
        for y,items in SS.items():
            raw = q[y+105]
            terms = list(accumulate([raw[0]]+[d+14 for d in raw[1:]]))
            for k,n in items.items():
                eq(terms[k],n)
        print("table verified")
    if len(sys.argv) > 2:
        for item in m["files"]:
            eq(sha256((Path(sys.argv[2])/item["cache"]).read_bytes()).hexdigest(),item["sha256"])
        print("PDFs verified",len(m["files"]))


if __name__ == "__main__":
    check()
    verify()
    print("PASS")
