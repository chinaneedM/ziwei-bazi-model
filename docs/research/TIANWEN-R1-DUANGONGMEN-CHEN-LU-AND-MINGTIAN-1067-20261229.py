"""Jingji VI. Keep the witnesses intact. Test one-character readings separately.
Day number 1 = Julian 1 January. No engine imports. Optional pinned JS is data only.
"""
import hashlib
import json
import sys
from itertools import accumulate
from pathlib import Path

G, Z = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
CYCLE = tuple(G[i % 10] + Z[i % 12] for i in range(60))
LU = '丁未己酉乙巳丁巳'
CHEN = '乙丑甲戌己亥丁卯'
# 7th to 10th regular month starts, leap start & number, start of autumn to winter
ROWS = {
    1007: (228, 257, 287, 317, 169, 5, 214, 244, 275, 305),
    1067: (225, 255, 284, 314, 107, 3, 213, 243, 274, 304),
    1127: (222, 251, 281, 310, 0, 0, 213, 243, 273, 304),
    1187: (218, 248, 277, 306, 0, 0, 212, 243, 273, 303),
    1247: (215, 244, 274, 303, 0, 0, 212, 242, 273, 303),
    965: (212, 241, 271, 300, 0, 0, 214, 244, 274, 305),
    1025: (208, 238, 268, 297, 0, 0, 213, 244, 274, 304),
    1085: (206, 235, 265, 295, 0, 0, 212, 243, 273, 304),
    1145: (203, 232, 262, 291, 350, 11, 212, 242, 273, 303),
    1205: (199, 229, 287, 317, 258, 8, 211, 242, 272, 303),
    1265: (225, 254, 284, 314, 166, 5, 211, 241, 272, 302),
    989: (216, 246, 276, 306, 0, 0, 213, 244, 274, 305),
    1049: (214, 243, 273, 302, 0, 0, 213, 243, 274, 304),
    1109: (211, 240, 269, 299, 0, 0, 212, 243, 273, 303),
    1169: (207, 236, 266, 295, 0, 0, 212, 242, 273, 303),
    1229: (203, 233, 262, 292, 0, 0, 211, 242, 272, 303),
}
REF = [0, 15, 30, 46, 61, 76, 91, 106, 122, 137, 152, 167,
       183, 198, 213, 228, 243, 259, 274, 289, 304, 319, 335, 350]


def check(x, target):
    if x != target:
        raise ValueError((x, target))
    return x


def jd(y, n):
    return 1721423 + 365*(y-1) + (y-1)//4 + n


def day(y, n):
    return CYCLE[(jd(y, n)+49) % 60]


def year(y):
    return CYCLE[(y-4) % 60]


def admissible(s):
    if any(s[i:i+2] not in CYCLE for i in (0, 2, 4, 6)):
        return False
    month = (Z.index(s[3])-2) % 12 + 1
    return (s[2] == G[(2*G.index(s[0])+1+month) % 10]
            and s[6] == G[(2*G.index(s[4])+Z.index(s[7])) % 10])


def variants(s):
    check(admissible(s), False)
    return sorted(x for i in range(8) for ch in (Z if i % 2 else G)
                  if ch != s[i] and admissible(x := s[:i]+ch+s[i+1:]))


def search(y, m, label):
    r = ROWS[y]
    p, q = r[m-7:m-5]
    leap, index = r[4:6]
    if index == m:
        q = leap  # Test ordinary month only.
    j, k = r[m-1:m+1]
    check(q-p in (29, 30), True)
    found = []
    for n in range(min(p, j), max(q, k)+1):
        if day(y, n) != label:
            continue
        civil = n-p+1 if p <= n < q else 0
        terms = 'edge' if n in (j, k) else 'in' if j < n < k else 'out'
        if civil or terms != 'out':
            found.append((n, civil, terms))
    return found


def trials():
    check(variants(CHEN), sorted(['乙丑丙戌己亥丁卯', '乙丑甲申己亥丁卯', '己丑甲戌己亥丁卯']))
    check(variants(LU), sorted(['丁未己酉乙巳辛巳', '丁未己酉乙巳丁丑',
                                '丁未己酉乙巳丁亥', '丁未己酉癸巳丁巳']))
    check(sorted(ROWS), [y for y in range(960, 1280) if year(y) in ('乙丑', '丁未', '己丑')])
    cases = {s: {y: search(y, Z.index(s[3])-1, s[4:6])
                 for y in sorted(ROWS) if year(y) == s[:2]}
             for s in (LU, LU[:4]+'癸巳', '乙丑丙戌己亥', '乙丑甲申己亥', '己丑甲戌己亥')}
    check(cases[LU][1067], [(253, 0, 'in')])
    check(cases[LU[:4]+'癸巳'][1067], [])
    check(cases['乙丑丙戌己亥'][1025], [(287, 20, 'in')])
    check(cases['己丑甲戌己亥'][1049], [(281, 9, 'in')])
    check(cases['乙丑甲申己亥'][1025], [(227, 20, 'in')])

    def summary(hits):
        return tuple(''.join(('朔' if d else '')+{'in':'节','edge':'界','out':''}[mode]
                             for _, d, mode in days) or '无' for days in hits.values())
    check(summary(cases[LU]), ('朔节','节','无','无','朔节'))
    check(summary(cases[LU[:4]+'癸巳']), ('节','无','无','朔节','朔节'))
    check(summary(cases['乙丑丙戌己亥']), ('节','朔节','朔','无','朔节','朔节'))
    check(summary(cases['乙丑甲申己亥']), ('节','朔节','朔界','无','界','朔节'))
    check(summary(cases['己丑甲戌己亥']), ('朔节','朔节','无','无','节'))
    # Only one variant each can put like stems across the target, if required.
    def same_stem(text, pair):
        return any(text[a] == text[b] and {text[a+1], text[b+1]} == set(pair)
                   for a in range(0,8,2) for b in range(a+2,8,2))
    check([s for s in variants(CHEN) if same_stem(s, '丑亥')], ['己丑甲戌己亥丁卯'])
    check([s for s in variants(LU) if same_stem(s, '未巳')], ['丁未己酉癸巳丁巳'])
    return cases


def mingtian():
    base, annual, parts, syn = 39000, 14244500, 18, 1151693
    step = (15*base + 8520)*parts + 15
    check(step*24, annual*parts)

    def cycle(t):
        return divmod(t % (60*base), base)
    for a in (400, 711760):
        check(cycle(a*annual), (57, 17000))
        check(cycle((a+1)*annual), (2, 26500))
    t = 711760*annual
    rem = t % syn
    check((rem, cycle(t-rem)), (883890, (34, 30110)))
    # If read literally, quoted mean conjunction and remainder miss solstice.
    check((34*base+31000+883990)-(57*base+17000), 990)
    check([(v*10000+base//2)//base for v in (17000, 30110, 31000)], [4359, 7721, 7949])
    c, s = cycle(711763*annual)
    check((c, s), (13, 6500))
    z, = [i for i in range(-32, 1) if day(1067, i) == CYCLE[c]]
    check(z, -15)

    def term(i):
        d, f = divmod(s*parts+i*step, base*parts)
        return (z+d, day(1067, z+d), *divmod(f, parts))
    check([term(i)[0] for i in range(1, 25)], REF)
    check(term(17), (243, '乙未', 34354, 3))
    check(term(19), (274, '丙寅', 12395, 15))
    return {i: term(i) for i in (0, 17, 19)}


def other_terms():
    from fractions import Fraction as F
    half = 182 + F(24250, 39000)
    bound = half**2 / (4*4135)
    check(2 < bound < F(202,100), True)
    for i in (17, 19):
        x = (i-12)*half/12
        correction = x*(half-x)/4135
        check(correction <= bound, True)
        base = -15+F(6500,39000)+i*half/12
        check((int(base), int(base+correction)), {17:(243,245), 19:(274,276)}[i])

    # Earlier calendar as a counterfactual, not a second simultaneous policy.
    law, annual, parts = 10590, 3867940, 36
    c, s = divmod(((97556340+43)*annual) % (60*law), law)
    check((c,s), (13,7150))
    answers = {}
    for rem in (2314, 5314):
        step = (15*law+rem)*parts+6
        if rem == 2314:
            check(step, 3*((5*law+771)*parts+14))
            check(2*(step-15*law*parts), 4628*parts+12)
        ns = [-15+(s*parts+i*step)//(parts*law) for i in (17,19)]
        check(ns[0] < 253 < ns[1], True)
        answers[rem] = (ns, [day(1067,n) for n in ns], (24*step-annual*parts)//parts)
    check(answers[2314], ([244,274], ['丙申','丙寅'],0))
    check(answers[5314], ([249,280], ['辛丑','壬申'],72000))
    return answers


def chronology():
    # The two historical month starts bracket the day without relying on JS.
    diff = lambda a, b: (CYCLE.index(b)-CYCLE.index(a)) % 60
    check(diff('丁未', '甲寅'), 7)
    check(diff('丁丑', '壬辰'), 15)
    check(diff('丁丑', '丁未'), 30)
    check(diff('丁丑', '乙巳'), 28)
    check(diff('乙巳', '丁未'), 2)
    check((day(1067, 225), day(1067, 240), day(1067, 255)), ('丁丑', '壬辰', '丁未'))
    check([day(1067, n) for n in (18,25,262)], ['庚戌','丁巳','甲寅'])
    check(day(1067, 241), '癸巳')
    check(jd(1067, 253), 2111032)
    check(ROWS[1067][:3], (225, 255, 284))
    check(ROWS[1067][-3:-1], (243, 274))


def pinned(path):
    raw = Path(path).read_bytes()
    check(hashlib.sha256(raw).hexdigest(), "e8ca2676bc3ade543d8ba6f9f4de255b6a54c55134bbe172e474e60e34f67ee1")
    text = raw.decode("utf-8")
    def read(label):
        start = text.index("[", text.index(f"function {label}()"))
        return json.JSONDecoder().raw_decode(text[start:])[0]
    lunar, solar = read("ChineseToGregorian"), read("calendricalSolarTerms")
    for y, row in ROWS.items():
        m, b = lunar[y+105], solar[y+105]
        check(m[0], y)
        terms = list(accumulate([b[0]] + [x+14 for x in b[1:]]))
        check(tuple(m[7:11]+m[13:15]+terms[14:21:2]), row)
        if y == 1067:
            check(terms, REF)
            check(m[1], 18)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        pinned(sys.argv[1])
    chronology()
    print(json.dumps([variants(CHEN), variants(LU), mingtian(), other_terms(), trials()], ensure_ascii=False))
