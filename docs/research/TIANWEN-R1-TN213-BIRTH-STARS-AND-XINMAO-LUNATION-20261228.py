"""Recheck working readings only. Original images are optional and not distributed."""
import argparse
from datetime import date, datetime, timedelta
import hashlib
import json
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve()
Z = '子丑寅卯辰巳午未申酉戌亥'
I = Z.index


def check(ok, note):
    if not ok:
        raise ValueError(note)


def z(i):
    return Z[i % 12]


def jan(y, m, h):
    return z(I(y) - m + 1 + I(h))


def inner(y, t, step=1):
    return z(10 - 3 * I(y) + step * (I(t) - I(y)))


def ring(y, step, order):
    inverse = {inner(y, t, step): t for t in Z}
    return ''.join(inverse[x] for x in order)


def names(y, m, h):
    n = I(y)
    group = next(i for i,g in enumerate(['申子辰','巳酉丑','寅午戌','亥卯未']) if y in g)
    return {'天马':'寅亥申巳'[group], '桃花':'酉午卯子'[group],
            '太岁':y, '岁破':z(n+6), '斗君':jan(y,m,h),
            '龙池':z(4+n), '凤阁':z(10-n), '红鸾':z(3-n),
            '丧门':z(n+2), '白虎':z(n+8), '吊客':z(n+10)}


def neighbours(e):
    hits = {}
    for p,y,horse,tai,po,m,h,dou in e['controls']:
        check(p not in hits, 'duplicate')
        expect = names(y,m or 1,h or '子')
        readings = dict(zip(('天马','太岁','岁破','斗君'),(horse,tai,po,dou)))
        check((m is None) == (h is None) == (dou is None), p)
        used = [k for k,v in readings.items() if v is not None]
        check(all(expect[k] == readings[k] for k in used), p)
        hits[p] = len(used),sum(str(p)+k not in e['tentative'] for k in used)
        if str(p) in e['other_years']:
            t,step = e['other_years'][str(p)]
            d = [jan(a,m,h) for a in (y,t,inner(y,t,step))]
            check(d == list({35:'申寅申',42:'戌子寅'}[p]), (p,d))
    check(set(hits) == {35,38,40,41,42,43} and
          [sum(v) for v in zip(*hits.values())] == [22,16], 'control counts')
    print('Cells by chart, all / without uncertain:', hits)


def case39(e,svg):
    x = e['x39']
    order = e['paper_order']
    check(order == Z[5:]+Z[:5] and x['sex']=='男' and
          (x['year_graph'],x['stem']) == ('卯？','辛？'), 'diplomatic')
    valid = [y for y in Z if ring(y,1,order) == x['ring']]
    check(''.join(valid) == '子卯午酉' and
          not any(ring(y,-1,order) == x['ring'] for y in Z), 'inner')
    m,h = x['birth_month'],x['hour']
    check((m,h) == (5,'辰'), 'birth')
    full = {y:names(y,m,h) for y in Z}
    for k in ('天马','桃花'):
        conflict = [y for y in Z if full[y][k] == x['main'][k]]
        check(''.join(conflict) == '丑巳酉' and set(valid).intersection(conflict)=={'酉'},k)
    check(full['酉']=={**x['main'],**x['supporting']}, 'star observations')
    check(all(full['卯'][k] != p for k,p in full['酉'].items()), 'opposite hypothesis')
    other = e['x45']
    check((other['stem'],other['year'],other['sex']) == ('辛','卯','男'), 'comparison')
    check(other['inner'] == {'丑':'卯','寅':'辰'} and
          all(inner(other['year'],t)==p for p,t in other['inner'].items()), 'inner 45')
    expected = names(other['year'],other['month'],other['hour'])
    for k,p in {**other['main'],**other['supporting']}.items():
        check(p == expected[k], '45 '+k)
        if k != '斗君':
            check(z(I(p)+6) == full['酉'][k], 'annual opposition '+k)
    check((other['month'],other['hour'],expected['斗君']) == (1,'申','亥'), '45 month and hour')
    for key,collection in [('天马','main'),('桃花','main'),('太岁','main'),
                           ('岁破','main'),('斗君','main')]:
        check(svg.find(".//*[@id='star-"+key+"']").get('data-z') == x[collection][key], key)
    check(''.join(t.text for t in svg.findall(".//*[@class='inner']")) == x['ring'], 'drawing')
    age = x['age_reading']
    a = x['annotation']
    check(age==29 and a=={'month':4,'paper':'寅','linked':None,'label':'四月限〔死？〕'},'no asserted link')
    for y,want,ages in [('卯','未巳申',[11,23,35]),('酉','丑亥寅',[5,17,29])]:
        def test(age):
            t = z(I(y)+age-1)
            small = inner(y,t)
            return t+small+z(I(jan(small,m,h))+a['month']-1)
        check(test(age)==want and [n for n in range(1,37) if test(n)[2]==a['paper']]==ages,y)
        check(svg.find(".//*[@id='path-"+y+"']").text == '  →  '.join(want),'age diagram')
        print(y, 'age',age,want,'also reach 寅 at ages <=36:',ages)


def pillar(t):
    index = t.toordinal()+1721425+49
    return '甲乙丙丁戊己庚辛壬癸'[index%10] + z(index)


def calendar(e):
    check(e['x42']['years_are_samples'] is True and '〔卅？〕' in e['x42']['date_reading'], 'date status')
    first = {1831:('05-12','06-10'),1891:('05-08','06-07'),1951:('05-06','06-05')}
    observed = {}
    for a,b,g1,g2 in e['phases']:
        start,end = map(datetime.fromisoformat,(a,b))
        yr = start.year
        check((yr-4)%60 == 27 and yr not in observed, 'year')
        minutes = [t.hour*60+t.minute for t in (start,end)]
        check(minutes == {1831:[1437,410],1891:[376,986],1951:[96,1000]}[yr],'UT')
        days = []
        for offset in [7,8]:
            t,u = [(s+timedelta(hours=offset)).date() for s in (start,end)]
            days.append((u-t).days)
            if offset == 8:
                check((t.strftime('%m-%d'),u.strftime('%m-%d')) == first[yr], 'printed dates')
                check((pillar(t),pillar(u)) == (g1,g2),'day cycle')
            if yr == 1951:
                claims = [(date.fromisoformat(ds) < u) == (m==4) and
                          (date.fromisoformat(ds)-(t if m==4 else u)).days+1 == day
                          for ds,m,day in e['later_pair']]
                check(claims == ([False,True] if offset==7 else [True,False]), 'two texts')
        observed[yr] = days
    check(observed == {1831:[29,29],1891:[29,30],1951:[29,30]},observed)
    print('Conditional month lengths [+7,+8]:',observed)


def verify(e,images=None):
    q=e['dedup']
    check(e['authority']=='SCOPED_READING_ONLY' and q['commit']==e['parent'] and
          (q['status'],q['files'],q['records'],q['truncated'],len(q['hits']))==
          ('PASS',409,2040,False,1) and
          q['request_blob_sha']=='5cfd9e8dd7cb9f370c632eccb728755559b39b14','query')
    files=e['facsimiles']
    check(len(files)==len({f['key'] for f in files})==len({f['sha256'] for f in files})==17,'images')
    check(sum('already_in' in f for f in files)==12,'prior images')
    for f in files:
        k=f['key']
        n=k[2:]
        if k.startswith('V'):
            v,seq = ('1510','110') if k[1]=='a' else ('1515','115')
            check(f['source'].endswith('/'+v+'/page/'+n) and
                  f['url'].endswith(seq+'-'+n.zfill(3)+'.jpg'),k)
        else:
            check(f['source']==f['url']+'#page='+n,k)
        if 'already_in' in f:
            check(f['sha256'] in HERE.with_name(f['already_in']).read_text(encoding='utf8'),k)
        if images:
            data=(images/k).read_bytes()
            check(len(data)==f['bytes'] and hashlib.sha256(data).hexdigest()==f['sha256'],k)
    neighbours(e)
    case39(e,ET.parse(HERE.with_suffix('.svg')))
    calendar(e)
    print('PASS.', '17 renderings verified.' if images else 'External bytes not supplied.')


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--images',type=Path)
    evidence=json.loads(HERE.with_name(HERE.stem+'-evidence.json').read_text(encoding='utf8'))
    verify(evidence,parser.parse_args().images)
