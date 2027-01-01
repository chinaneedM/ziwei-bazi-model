"""Compare separate 37-cell readings, then test a restricted one-cell repair."""
from pathlib import Path
from runpy import run_path
from collections import Counter
from hashlib import sha256
from copy import deepcopy
import json,sys

root = Path(__file__).parent
prior = run_path(str(root/'TIANWEN-R1-SANMING-67186-YUJING-AND-QINGMING-20270101.py'))
parse = prior['parse']
# Normalize month order. Preserve 申 typesetting order separately.
t = parse("""己7丙5甲18 乙18甲9癸3 戊18乙9癸3 丙18戊7庚5 丁18丙9乙3 己18乙5丁7
庚17戊3己7壬3 辛20庚7丁3 戊18辛7丁5 壬18甲5戊7 癸18壬5辛3 己18癸7辛5""")
c = parse("""己7丙5甲18 乙18甲9癸3 戊18乙9癸3 丙18戊7庚5 丁18丙9乙3 己18乙5丁7
庚17己7戊3壬3 辛20庚7丁5 戊18辛7丁5 壬18甲5戊7 癸18壬5辛3 己18癸7辛5""")
d = parse("""己7丙5甲18 乙18甲9癸3 戊18乙9癸3 丙18戊7庚5 丁18丙9乙3 己18乙5丁7
庚17己7戊3壬3 辛20庚7丁5 戊18辛7丁5 壬18甲5戊7 癸18壬5辛3 己18癸7辛5""")


def non30(table):
    return {k:sum(v.values()) for k,v in table.items() if sum(v.values())!=30}


def main():
    assert prior['b']==t and c==d
    for x,total in [(t,356),(c,358)]:
        assert sum(map(len,x.values()))==37 and sum(sum(r.values()) for r in x.values())==total
        print(total,non30(x))
    assert all(c[m].keys()==t[m].keys() for m in t)
    assert [(m,s,n,c[m][s]) for m in t for s,n in t[m].items() if n!=c[m][s]]==[('酉','丁',3,5)]
    assert non30(c)=={'酉':32,'子':26} and non30(t)=={'子':26}
    for key in t['子']:
        x=deepcopy(t)
        x['子'][key]+=4
        assert not non30(x)
        counts=Counter()
        for row in x.values():
            counts.update(row)
        print(key,x['子'][key],counts['壬'],counts['辛'],counts['癸'])
        assert counts['戊']==53 and counts['庚']==29 and counts.total()==360
    evidence=json.loads(Path(__file__).with_name(Path(__file__).stem+'-evidence.json').read_text())
    assert [v['pages'] for v in evidence.values()]==[1000,232,236]
    for k,v in evidence.items():
        assert [p['page'] for p in v['images']]==([126,127,128] if k.startswith('NCL') else list(range(69,74)))
    if len(sys.argv)>1:
        for v,name in zip(evidence.values(),sys.argv[1:],strict=True):
            data=Path(name).read_bytes()
            assert len(data)==v['bytes'] and sha256(data).hexdigest()==v['source_sha256']
            print('verified',name)


if __name__=='__main__':
    main()
