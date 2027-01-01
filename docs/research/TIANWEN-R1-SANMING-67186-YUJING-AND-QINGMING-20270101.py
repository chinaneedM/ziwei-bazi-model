"""NLC 67186, PDF pp. 26–29. Literal weights and a separate 1256 counterfactual."""
from collections import Counter
from pathlib import Path
from runpy import run_path
import re

months = '寅卯辰巳午未申酉戌亥子丑'
# Normalize 己/巳. Preserve 艮 and 坤 as separate names. No chronological sorting.
def parse(text):
    rows = text.split()
    assert len(rows)==12
    parsed = {}
    for m,row in zip(months,rows):
        cells = re.findall(r'([^0-9])([0-9]+)',row)
        assert ''.join(''.join(c) for c in cells)==row
        parsed[m] = {s:int(n) for s,n in cells}
        assert len(parsed[m])==len(cells)
    return parsed

a = parse("""艮5丙5甲20 甲7乙23 乙7壬5戊18 戊7庚5丙18 丙7丁23 丁7甲5己18
坤5壬5庚20 庚7辛23 辛7丙5戊18 戊5甲5壬20 壬7癸23 癸7庚5己18""")
b = parse("""己7丙5甲18 乙18甲9癸3 戊18乙9癸3 丙18戊7庚5 丁18丙9乙3 己18乙5丁7
庚17戊3己7壬3 辛20庚7丁3 戊18辛7丁5 壬18甲5戊7 癸18壬5辛3 己18癸7辛5""")

def totals(table):
    c = Counter()
    for m in months:
        c.update(table[m])
    phases = [sum(c[t] for t in group) for group in ('甲乙','丙丁','戊己艮坤','庚辛','壬癸')]
    print(dict(c), phases, c.total())
    return phases

def main():
    for m in months:
        print('|'+m+'|'+ '|'.join(''.join(k+str(n) for k,n in t[m].items())+'（'+str(sum(t[m].values()))+'）' for t in (a,b))+'|')
    assert all(sum(row.values())==30 for row in a.values())
    assert {m:sum(c.values()) for m,c in b.items() if sum(c.values())!=30}=={'子':26}
    assert 8*35+2*50==380
    pa,pb = totals(a),totals(b)
    assert sum(pa)==360 and sum(pb)==356
    assert pa==[67,65,94,67,67] and pb==[67,65,103,64,57]
    def elements(row):
        return {t for t in ("甲乙","丙丁","戊己艮坤","庚辛","壬癸") if set(t)&row.keys()}
    assert [m for m in months if elements(a[m])!=elements(b[m])]==list("卯午酉子")
    for prev,m in zip("子卯午酉","卯午酉子"):
        pred = max(a[prev],key=a[prev].get)
        assert b[m].keys()-a[m].keys()=={pred} and b[m][pred]==3
    for m,s,t in zip("辰未戌丑","壬甲丙庚","癸乙丁辛"):
        assert a[m][s]==5 and b[m][t]==(3 if m=="辰" else 5)
    assert [m for m in months if a[m]==b[m]]==['巳']
    assert [m for m in months if set(a[m])==set(b[m])]==['巳','亥']
    # Compare with the WYG transcription in the previous audit, without executing JS.
    src = next(Path(__file__).parent.glob('TIANWEN-R1-YUJING-MODERN-360-*-20261231.js')).read_text()
    pairs = re.findall(r'\["(.)",\{([^}]+)\}\]',src.split('const base=')[1].split(';')[0])
    assert ''.join(m for m,_ in pairs)==months
    base = parse(' '.join(row.replace(',','').replace(':','') for _,row in pairs))
    assert all(set(b[m])==set(base[m]) for m in months)
    assert [(m,s,n,base[m][s]) for m in months for s,n in b[m].items() if n!=base[m][s]]==[('酉','丁',3,5)]
    assert sum(map(len,b.values()))==37
    cal = run_path(str(Path(__file__).with_name('TIANWEN-R1-HUITIAN-1256-TUWANG-AND-GUAQI-20270101.py')))
    solar, rel, earth, y = (cal[k] for k in ('starts','rel','earth','Y'))
    x = [solar[i]+d for i,d in ((0,0),(2,6),(4,12),(6,0))]
    assert [int(t) for t in x]==[rel(d) for d in ('1/1','2/8','3/15','4/3')]
    assert [int(u)-int(t) for t,u in zip(x,x[1:])]==[37,36,18]
    assert [u-t for t,u in zip(x,x[1:])]==[y/12+6,y/12+6,y/12-12]
    for i,d in zip((4,10,16,22),earth):
        print(cal['names'][i], int(solar[i])+12, d, rel(d),float((solar[i]+12)%1*24))
    assert [rel(d)-(int(solar[i])+12) for i,d in zip((4,10,16,22),earth)]==[0,1,0,0]
    assert all(solar[i+1]-y/120-(solar[i]+12)==y/30-12 for i in (4,10,16,22))
    print('seasonal hours',float((y/30-12)*24))

if __name__=='__main__':
    main()
