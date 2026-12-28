"""Cross-reading only. Z indices start at 子. Months and days are one-based."""
import argparse
from collections import Counter
import hashlib
from itertools import product
import json
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve()
Z = '子丑寅卯辰巳午未申酉戌亥'
I = Z.index
R = range(12)


def check(condition, what):
    if not condition:
        raise ValueError(what)


def label(n):
    return Z[n % 12]


def small(y, t, direction):
    return (10-3*y+direction*(t-y)) % 12


def month_steps(anchor, m, h, mode):
    # modes A and B count from annual anchor to birth month, then to birth hour.
    if mode == 'C':
        return None, anchor
    intermediate = (anchor + {'A':-1, 'B':1}[mode]*(m-1)) % 12
    return intermediate, (intermediate+h) % 12


def paths(y,t,direction,m,h,month,day):
    check(1 <= m <= 12 and 1 <= month <= 12 and 1 <= day <= 30, 'inputs')
    r = {}
    for tag, anchor in [('S', small(y,t,direction)), ('T',t)]:
        for mode in 'ABC':
            mid, jan = month_steps(anchor,m,h,mode)
            mi = (jan+month-1) % 12
            for direction_day, step in [('+',1),('-',-1)]:
                r[tag+mode+direction_day] = (label(anchor), label(mid) if mid is not None else '—',
                                              label(jan), label(mi), label(mi+step*(day-1)))
    return r


def teaching_case(e):
    x = e['example']
    check(x['birth'] == '己未' and x['gender'] is None and x['queried_hour'] is None, 'no additions')
    y,t,m,h = I(x['birth'][1]), I(x['target_year_branch']), x['month'], I(x['hour'])
    a,b = x['target_month'],x['target_day']
    check((t,m,h,a,b) == (1,4,4,5,9), 'worked inputs')
    by_path = paths(y,t,1,m,h,a,b)
    check(by_path == paths(y,t,-1,m,h,a,b), 'sex immaterial for this example')
    check(''.join(by_path['SA+']) == '未辰申子申', 'worked path')
    check([k for k,r in by_path.items() if list(r[-2:]) == x['answers']] == ['SA+', 'TB+'], 'collision')
    check(by_path['SA+'][1:] == by_path['TB+'][1:], 'even intermediate cell')
    check([by_path['S'+mode+sg][-1] for mode in 'ABC' for sg in '+-'] ==
          list('申辰寅戌未卯'), 'six day results')
    other = paths(y,t,1,m-1,h,a,b)
    check(len({(r[-1],other[k][-1]) for k,r in by_path.items()}) == 12, 'paired inputs')
    check(other['SA+'][-1] == '酉' and other['TB+'][-1] == '未', 'counterfactual')
    root = ElementTree.parse(HERE.with_suffix('.svg'))
    for key in ('SA+','TB+','SB+','SC+'):
        line = root.find(".//*[@id='"+key[:2]+"']")
        check([node.text for node in line.findall(".//*[@class='cell']")] == list(by_path[key]), key)
    print('Worked, alternative, comparison:', by_path['SA+'], by_path['TB+'], other['SA+'])


def limits():
    diffs = {(small(y,t,s)-t) % 12 for y,t,s in product(R,R,[1,-1])}
    check(diffs == {0,2,4,6,8,10}, 'possible start differences')
    peaks = {}
    for delta in sorted(diffs):
        density = Counter()
        for m,h,day in product(range(1,13),R,range(1,31)):
            endpoints = set()
            for a,k,d in product((0,delta),'ABC',[1,-1]):
                _,jan = month_steps(a,m,h,k)
                endpoints.add((jan+d*(day-1)) % 12)
            density[len(endpoints)] += 1
        peaks[delta] = max(density)
        check(sum(density.values()) == 4320, 'coverage')
        if delta == 0:
            check(density[6] == 1080, 'six-way with anchor fixed')
    check(peaks == {0:6,2:10,4:10,6:10,8:10,10:10}, 'upper bound')
    print('Largest number of different day cells by S minus T:', peaks)


def japanese_tables(e):
    d = e['japan']['small']
    physical = []
    check(len(d['men']) == 3 and len(d['women']) == 6 and not d['irregular_cells'], 'rows')
    for row, (born, first, step) in enumerate(zip(d['men']+d['women'],d['starts'],d['steps'])):
        check(step == (1 if row < 3 else -1), 'row direction')
        physical.append(('男' if row < 3 else '女', born, [label(I(first)+step*t) for t in R]))
    check(sum(len(r[2]) for r in physical) == 108, 'recorded cells')
    def audit(rows):
        bad = {}
        for sex,y in product('男女',R):
            matches = [seq for gender,names,seq in rows if sex == gender and Z[y] in names]
            answer = [label(small(y,t,1 if sex == '男' else -1)) for t in R]
            if matches != [answer]:
                bad[sex+Z[y]] = [sum(a == b for a,b in zip(answer,r)) for r in matches]
        return bad
    check(audit(physical) == {'男酉':[12,0],'男亥':[]}, 'unemended lookup')
    amended = physical.copy()
    amended[2] = ('男','寅巳申亥',physical[2][2])
    check(not audit(amended), 'one proposed emendation')
    du = e['japan']['months']
    check(d['men'][2] == '寅巳申酉', 'keep actual third row')
    check(not du['irregular_cells'] and du['steps'] == 1, 'month rows')
    for i,first in enumerate(du['first_column_in_ming_order']):
        check(all(label(I(first)+t) == label(t+2-i) for t in R), 'month table')
    check(len(du['first_column_in_ming_order']) == 12, 'month columns')
    zi = ''.join(label(h-b) for b,h in product(R,R))
    check(hashlib.sha256(zi.encode()).hexdigest() == e['japan']['other_table']['normalized_sha256'],
          'second table reading')
    for t,b,h in product(R,R,R):
        ming = (2+b-h) % 12
        check((t+2-ming) % 12 == month_steps(t,b+1,h,'A')[1] ==
              (I(zi[12*b+h])+t) % 12, 'three ways')
    print('Printed row conflicts:', audit(physical), '| 144 month cells, 1728 common inputs')


def other_cases(e):
    x = e['hours']
    check(x['printed'] == ['Thìn','Tý','Ngọ'] and x['branches'] == '辰子午', 'per print')
    idx = [x['order'].index(p) for p in x['positions']]
    bases = [(p-I(h))%12 for p,h in zip(idx,x['branches'])]
    check(bases == [8,1,8] and x['order'][8] == '财帛', 'three implications')
    check([Z[(p-bases[0])%12] for p in idx] == list('辰巳午') and x['conjecture'] == 'Tị', 'emendation')
    check(not any(all((v+step*I(h))%12 == p for p,h in zip(idx,x['branches']))
                  for v,step in product(R,[1,-1])), 'direction cannot fix it')
    rows = []
    tagged = {'Vb37':('午',-1), 'Vb39':('卯',1), 'Vb42':('丑',-1)}
    for key,m,h,ming,target,origin,change in e['monthly_notes']:
        born,way = tagged[key]
        check(label(small(I(born),I(target),way)) == origin, 'conditional anchor '+key)
        check(label(m+1-I(h)) == ming, 'natal '+key)
        mid,jan = month_steps(I(origin),m,I(h),'A')
        check(label(mid) == change, 'intermediate '+key)
        rows.append(''.join(label(month_steps(I(origin),m,I(h),k)[1]) for k in 'ABC')
                    +label(I(target)+2-I(ming)))
    check(rows == ['未巳卯亥','亥未亥丑','寅辰巳子'], rows)
    print('Manuscript reconstructions (A/B/C/fixed A):',rows)


def verify(data, images=None):
    q = data['dedup']
    check(data['authority'] == 'SCOPED_READING_ONLY' and q['commit'] == data['parent'], 'scope')
    check((q['status'],q['files'],q['records'],q['truncated'],len(q['hits'])) ==
          ('PASS',409,2040,False,2), 'receipt')
    check(q['request_blob_sha'] == 'e39a78a8700e1fa758d7b6a470a717f9310bc43c', 'q6')
    files = data['facsimiles']
    check(len({x['key'] for x in files}) == len({x['sha256'] for x in files}) == len(files) == 17,
          'image count')
    for f in files:
        key = f['key']
        if 'already_in' in f:
            check(f['sha256'] in HERE.with_name(f['already_in']).read_text(encoding='utf8'), key)
        else:
            check(f['source'] == f['url']+'#page='+key[2:], 'page '+key)
        if images:
            raw = (images/key).read_bytes()
            check(len(raw) == f['bytes'] and hashlib.sha256(raw).hexdigest() == f['sha256'], key)
    teaching_case(data)
    limits()
    japanese_tables(data)
    other_cases(data)
    print('PASS.', '17 renderings checked.' if images else 'No external image bytes checked.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--images',type=Path)
    doc = json.loads(HERE.with_name(HERE.stem+'-evidence.json').read_text(encoding='utf8'))
    verify(doc,parser.parse_args().images)
