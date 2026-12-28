"""Text-critical controls for the three examples. No inference of actual births."""
import argparse
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve()
G = '甲乙丙丁戊己庚辛壬癸'
Z = '子丑寅卯辰巳午未申酉戌亥'
C = [G[i % 10] + Z[i % 12] for i in range(60)]


def check(ok, label):
    if not ok:
        raise ValueError(label)


def month(y, b):
    return G[(2*G.index(y[0]) + 2 + (Z.index(b)-2) % 12) % 10] + b


def hour(d, b):
    return G[(2*G.index(d[0]) + Z.index(b)) % 10] + b


def julian(y, m, d):
    a = (14-m)//12
    y, m = y+4800-a, m+12*a-3
    return d + (153*m+2)//5 + 365*y + y//4 - 32083


def witnesses(e):
    k, n, q, w = (e['layer'][key] for key in 'KNQW')
    check(k == ['□','黄冕仲','丁度','庚寅年甲申月壬寅日己酉時生月帶祿也',
                '錦衣特賜格','無'], 'K long')
    check(n == q == ['爲形？', k[1], k[2], k[3][:1]+k[3][4:].replace('生月','主'),
                     k[4], '□'], 'short readings and blanks')
    check(w == ['為','貴晃仲','丁慶',k[3],'衣錦特賜格','無'], 'electronic layer')
    check(e['xun']['H'] == e['jin']['H'] == ['甲申','乙亥','丙辰','庚寅'], 'H')
    check(e['xun']['D'] == [k[3][i:i+2] for i in (0,3,6,9)], 'D from K only')
    check(e['jin']['S'] == ['壬申','己酉','甲辰','丙寅'], 'S')
    for y, m, d, h in [*e['xun'].values(), *e['jin'].values()]:
        check(all(p in C for p in [y,m,d,h]) and month(y,m[1]) == m and
              hour(d,h[1]) == h, 'local month/hour')
    check(''.join(g for g in G if month(g,'申') == '庚申') == '戊癸', 'short month')


def positions(e):
    check(e['lu'] == '寅卯巳午巳午申酉亥子', 'branch map')
    lu = dict(zip(G,e['lu']))

    def reaches(a,b):
        return C.index(a)//10 == C.index(b)//10 and lu[a[0]] == b[1]

    pairs = [(a,b) for a in C for b in C if reaches(a,b)]
    nonself = [(a,b) for a,b in pairs if a != b]
    both = [(a,b) for a,b in nonself if reaches(b,a)]
    ym = [(a,b) for a,b in nonself if month(a,b[1]) == b]
    two = [p for p in ym if p in both]
    check([len(pairs),len(pairs)-len(nonself),len(both),len(ym),len(two)]
          == e['counts'] == [50,4,8,10,2], 'pair enumeration')
    check(set(two) == {('庚寅','甲申'),('戊午','丁巳')}, 'month subset')
    hits = []
    for key, target in [('H',3),('D',1)]:
        row = e['xun'][key]
        check([j for j in (1,2,3) if reaches(row[0],row[j])] == [target], 'year track')
        check(all(lu[row[2][0]] != p[1] for p in row), 'no day-stem lu')
        hits.append((row[0],row[target]))
    check(hits[0] == hits[1][::-1] and hits[1] in two, 'reciprocal')
    y,m,d,h = e['xun']['D']
    check(m[0] == '甲' and lu[m[0]] == d[1] and not reaches(m,d), 'different xun')
    alt = e['other']
    check(alt['ying'] == ['庚子','甲申','乙庚'] and
          ''.join(g for g in G if hour(g,'申') == m) == '乙庚' and
          hour(d,'申') == '戊申', 'Ying')
    check(alt['exchange'] == [y,m,'日時'] and m not in (d,h), 'separate rubric')
    table = e['poem']
    check(table == dict(zip('寅巳申亥', ['甲丙庚','丙庚壬','庚壬甲','壬甲丙'])), 'poem')
    for key, expect in [('H', [True,True]), ('S',[False,True])]:
        y,m,d,h = e['jin'][key]
        check([p[0] in table[h[1]] for p in [y,d]] == expect,'fixed hour '+key)
    print('Distinct directed pairs:', len(nonself), 'reciprocal:', len(both), 'months:', two)


def history(e):
    hist = e['history']
    check(hist['D'] == [1053,64,'庚戌','翌日','辛亥','是日','生八日目始開'] and
          C[(C.index(hist['D'][2])+1)%60] == hist['D'][4], 'D death conflict')
    check(hist['S'] == ['皇祐九年','皇祐元年',1049,78,'乙酉','庚寅','庚申'] and
          (C.index(hist['S'][6])-C.index(hist['S'][5]))%60 == 30, 'S era conflict')
    check(hist['H'] == ['建炎二年','次年',1129,87,'八月十八日卒于里第'] and
          hist['Y'] == ['建炎四年',1130,'十一月','庚子','甲寅'] and
          (C.index('甲寅')-C.index('庚子'))%60+1 == 15, 'H death conflict')
    years = {'H43': hist['H'][2]-hist['H'][3]+1, 'H':hist['Y'][1]-hist['H'][3]+1,
             'D': hist['D'][0]-hist['D'][1]+1, 'S':hist['S'][2]-hist['S'][3]+1}
    check(years == dict(D=990,S=972,H=1044,H43=1043), 'inclusive years')
    row = e['xun'] | e['jin']
    for key, (lunar, mark, diff, month_branch, day) in {
        'D':('八月','癸卯',-1,'申','壬寅'), 'S':('九月','丁巳',-13,'酉','甲辰'),
        'H':('十月','己丑',27,'亥','丙辰'), 'H43':('十月','乙未',21,'亥','丙辰')
    }.items():
        lm, anchor, offset, y, m, d, j = e['months'][key]
        check([lm,anchor,offset] == [lunar,mark,diff] and years[key] == y, 'anchor '+key)
        # A relative offset from a recorded first day. Julian dates are search labels.
        check(1 <= d <= 31 and m in (8,9,11) and
              (m,d) == dict(D=(8,22),S=(9,27),H=(11,20),H43=(11,26))[key] and
              julian(y,m,d) == j and C[(j-offset+49)%60] == anchor and
              C[(j+49)%60] == day, 'Julian label '+key)
        yg = C[(y-4)%60]
        mg = month(yg,month_branch)
        example = row[key if key!='H43' else 'H']
        if key == 'H43':
            check([yg,mg] == ['癸未','癸亥'] and [yg,mg] != example[:2], 'alternative')
        else:
            check(example[:2] == [yg,mg], 'conditional month')
        check(day == example[2] and hour(day,example[3][1]) == example[3], 'day and hour')
        print(key, y,m,d,j,yg,mg,day, 'first day',j-offset,anchor)
    check(e['months']['H'][-1]-e['months']['H43'][-1] == 360, 'six cycles')
    check(e['wang'] == dict(explicit='太原仲先作予命書',voice='自叙',origin='祖传说',count='十有二卦',
                              pillars=None,link_to_jingji=None), 'no textual bridge')


def verify(e,images=None):
    check(e['authority'] == 'SCOPED_READING_ONLY' and e['historical_births_confirmed'] == 0,
          'scope')
    witnesses(e)
    positions(e)
    history(e)
    pics = e['facsimiles']
    check(len(pics) == len({p['sha256'] for p in pics}) == 29, 'renderings')
    check({p['key'] for p in pics} == set(
        'BK388 BK389 BN357 BQ298 BN458 BK495 BK496 BQ375 BN362 BK399 BK3100 '
        'BD30 BD31 BD32 BD567 BD568 BH34 BH35 BH36 BH36b BH84 BH85 BH86 BH87 BH88 BW243 BW244 BW9 BW10'.split()),
        'page inventory')
    for p in pics:
        k, url = p['key'], p['url']
        src = p['source']
        pg = src.split('page=')[1].split('&')[0] if 'page=' in src else src.rsplit('/',1)[-1]
        check('/page'+pg+'-' in url and len(p['sha256']) == 64 and
              p['bytes'] > 0 and p['location'] and url.startswith('https://thumb.wikimedia.org/'), k)
        if images:
            raw = (images/k).read_bytes()
            check(len(raw) == p['bytes'] and hashlib.sha256(raw).hexdigest() == p['sha256'], k)
    root = ET.parse(HERE.with_suffix('.svg'))
    cells = {node.attrib['id']:node.text for node in root.iter() if node.get('id')}
    for k, seq in (e['xun'] | e['jin']).items():
        for i,p in enumerate(seq):
            check(cells[k+str(i)] == p, 'drawn pillar')
    for k in ('H43','H'):
        y = e['months'][k][3]
        check(cells[k+'age'] == str(y)+' '+C[(y-4)%60] and
              cells[k+'date'] == '十月'+str(e['months'][k][2]+1)+'日 丙辰', 'drawn date')
    print('PASS', '29 images verified' if images else 'image bytes not provided')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--images',type=Path)
    evidence = json.loads(HERE.with_name(HERE.stem+'-evidence.json').read_text(encoding='utf8'))
    verify(evidence,parser.parse_args().images)
