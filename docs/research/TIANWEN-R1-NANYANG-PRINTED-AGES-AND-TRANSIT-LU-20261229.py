"""南阳堂卷六。先遮旁题试反求，再核实刻与两层星位。Python 3 标准库。"""
import hashlib
from itertools import product
import json
from pathlib import Path
import sys

S = "甲乙丙丁戊己庚辛壬癸"
Z = "子丑寅卯辰巳午未申酉戌亥"
G = [S[k % 10]+Z[k % 12] for k in range(60)]
I = Z.index
LU = "寅卯巳午巳午申酉亥子"
# 只录可辨位置。月、时、局、命、大限、小限、太岁、本组三星、流组三星，末两项为揭题数据。
DATA = {
    "199R": ("甲辰",9,"酉",2,"丑","巳","戌","辰","寅卯丑","申酉未",37,"庚辰"),
    "200R": ("己酉",3,"辰",2,"子","未","午","申","午未巳","巳午辰",60,"戊申"),
    "201R": ("癸丑",3,"辰",4,"子","巳","子","午","子丑亥","?午辰",66,"戊午"),
    "204L": ("己酉",11,"午",5,"午","子","酉","亥","午未巳","酉戌申",63,"辛亥"),
    "205L": ("丙午",8,"卯",4,"午","申","寅","辰","巳午辰","巳午辰",23,"戊辰"),
}
EXPECT = {
    "199R": ("庚",[37,97],[],[37]),
    "200R": ("丙戊",[48,60,108,120],[60],[48]),
    "201R": ("丙戊",[6,54,66,114],[],[66]),
    "204L": ("辛",[3,63],[],[63]),
    "205L": ("丙戊",[11,23,71,83],[],[23]),
}


def eq(a,b):
    if a != b:
        raise ValueError((a,b))
    return a


def trio(g):
    i = I(LU[S.index(g)])
    return "".join(Z[(i+p)%12] for p in (0,1,-1))


def stemset(obs):
    return "".join(g for g in S if all(u == "?" or u == v for u,v in zip(obs,trio(g))))


def xiao(y,a):
    start = "戌未辰丑"[I(y[1])%4]
    return Z[(I(start)+a-1)%12]


def big(y,life,age,s,k):
    d = 1 if S.index(y[0])%2 == 0 else -1  # all seven marked male
    return Z[(I(life)+d*(k+(age-s)//10))%12]


def choices(y,life,age,obs):
    return {(s,k) for s,k in product(range(1,11),range(12)) if big(y,life,age,s,k)==obs}


def run():
    eq(len(set(map(trio,S))),8)
    eq([stemset(trio(g)) for g in S], ["甲","乙","丙戊","丁己","丙戊","丁己","庚","辛","壬","癸"])
    for tag,row in DATA.items():
        b,m,h,j,life,da,x,ts,native,moving,age,annual = row
        eq(Z[(1+m-I(h))%12],life)
        eq(trio(b[0]),native)
        stems = stemset(moving)
        # Ignore margin year & age. Tai Sui branch plus any readable member.
        def year(a):
            return G[(G.index(b)+a-1)%60]
        cand = [a for a in range(1,121) if year(a)[1]==ts and year(a)[0] in stems]
        eq([a for a in cand if xiao(b,a)==x],cand)
        sets = [[a for a in cand if a>=j and big(b,life,a,j,k)==da] for k in (0,1)]
        eq((stems,cand,*sets), EXPECT[tag])
        eq(year(age),annual)
        eq(age in cand, True)
        # 五虎遁须从寅顺至子丑。按小限宫干代流年干作对照。
        xs = S[(2*S.index(b[0])+2+(I(x)-2)%12)%10]
        eq(xs in stems,False)
        eq((b[0] in stems),tag=="205L")
        for i in range(3):
            if moving[i] != "?":
                eq(stemset("?"*i+moving[i]+"?"*(2-i)),stems)
        print(tag,stems,cand,sets,"揭题",age,annual,"小限宫干",xs)
    # 水二局。即使放开首段偏移为十二种，也无法统一 200R 和 202R。
    water = {"199R":choices("甲辰","丑",37,"巳"),
             "200R":choices("己酉","子",60,"未"),
             "202R":choices("丁卯","午",32,"寅")}
    eq(water["199R"], {(s,1) for s in range(1,8)} | {(s,2) for s in range(8,11)})
    eq(water["200R"], {(s,0) for s in range(1,11)})
    eq(water["202R"], {(s,1) for s in (1,2)} | {(s,2) for s in range(3,11)})
    for other in (water["199R"],water["202R"],choices("丁卯","午",33,"寅")):
        eq(other & water["200R"], set())
    for a in (32,33,37):
        eq({(60-s)//10-(a-s)//10 for s in range(1,11)}, {2,3})
    # 金四局两图，同命同生年。首岁不限局数时仍有解。
    gold = choices("癸丑","子",64,"午") & choices("癸丑","子",66,"巳")
    eq(gold,{(5,1),(6,1)})
    eq([xiao("癸丑",a) for a in (64,66)],["戌","子"])
    eq([G[(G.index("癸丑")+a-1)%60] for a in (64,66)],["丙辰","戊午"])
    # 只替换项羽的年支，再试正月本宫、子时本宫；月八，卯时。
    eq(G[(G.index("丁卯")+31)%60], "戊戌")
    eq(G[(G.index("丁卯")+32)%60], "己亥")
    eq([xiao("丁卯",a) for a in (32,33)],["申","酉"])
    eq([Z[(I(z)-7+3)%12] for z in "亥戌"],["未","午"])
    eq([big("丁卯","午",a,2,1) for a in (32,33)],["寅","寅"])
    eq(G[(G.index("庚申")+42)%60][1],"寅")
    print("water",water,"gold",gold)


if __name__ == "__main__":
    run()
    if len(sys.argv) == 2:
        p = Path(__file__)
        files = json.loads(p.with_name(p.stem+"-evidence.json").read_text(encoding="utf-8"))["files"]
        for v in files:
            eq(hashlib.sha256((Path(sys.argv[1])/v["cache"]).read_bytes()).hexdigest(),v["sha256"])
        print("verified",len(files))
    print("PASS")
