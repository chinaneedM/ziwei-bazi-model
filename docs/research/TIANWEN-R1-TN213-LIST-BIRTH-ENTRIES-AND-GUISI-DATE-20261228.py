"""Scoped checks on selected TN213 captions. This is not an identification of people."""
import argparse
from datetime import date, datetime, timedelta
import hashlib
import json
from pathlib import Path
from statistics import median
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve()
G = '甲乙丙丁戊己庚辛壬癸'
Z = '子丑寅卯辰巳午未申酉戌亥'
M = '角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸'


def check(ok,what):
    if not ok:
        raise ValueError(what)


def gz(i):
    return G[i%10]+Z[i%12]


def day(d):
    j=d.toordinal()+1721425
    return j,gz(j+49),M[(j+11)%28]


def join(entries,charts,with_hour=False):
    # Do not look at either year or the names.
    return {a:[k for k,_,mo,dy,hr in charts if (m,d)==(mo,dy) and
               (not with_hour or h==hr)] for a,_,m,d,h in entries}


def match(e,root):
    charts,entries=e['charts'],e['entries']
    check(len(charts)==len({x[0] for x in charts})==11,'chart count')
    check(len(entries)==len({x[0] for x in entries})==12,'entry count')
    groups=join(entries,charts)
    expect=['2+3/35/36','2+3/35/36','37',None,'38','39','40/51+52','41',
            None,None,'14+15','45']
    keys=['48'+s for s in 'abcdefghij']+['49a','49b']
    check(groups=={a:([k] if k else []) for a,k in zip(keys,expect)},'pairs')
    check(join(entries,charts,True)==groups,'hour test')
    check(len({k for row in groups.values() for k in row})==8,'collapse')
    check(len({x[0] for x in entries if x[2:4]==[5,11]})==1,'May')
    check(sum(x[2:4]==[5,11] for x in charts)==1,'May chart')
    y={r[0]:r[1] for r in charts}
    printed={r[0]:r[1] for r in entries}
    check(y['39']=='辛？' and printed['48f']=='辛酉','original distinction')
    check([a for a,row in groups.items() if row and y[row[0]]!=printed[a]]==['48f'],'revealed')
    check(printed['48g']=='庚午' and printed['48h']=='乙丑','sequence')
    check([i for i in range(60) if gz(6+i)=='乙丑']==[55],'year gap')
    for h in (None,'亥'):
        variant=[r[:4]+[h] if r[0]=='48e' else r for r in entries]
        check(join(variant,charts)==groups and not join(variant,charts,True)['48e'],'weak hour')
    variant=[r[:4]+[None] if r[0]=='48f' else r for r in entries]
    check(join(variant,charts)['48f']==['39'],'no hour')
    variant=[r[:3]+[23]+r[4:] if r[0]=='48j' else r for r in entries]
    check(not join(variant,charts)['48j'],'ambiguous day')
    check([g for g in groups if not groups[g]]==['48d','48i','48j'],'negatives')
    for row in entries[4:8]:
        key,yr,m,d,_=row
        g=root.find(".//*[@id='row-"+key+"']")
        check([t.text for t in g.findall(".//*[@class='value']")]==
              [str(m)+' 月 '+str(d)+' 日',groups[key][0].split('/')[0],yr],key)
    print('9 pairings / 8 groups. No match in selected sample: 48d,48i,48j.')


def calendar(e,root):
    check((e['note45']['chart'],e['note45']['record'])==('癸巳日斗星','日癸巳斗星'),'day and mansion')
    check(e['entries'][-1][1:]==e['charts'][-1][1:]==['辛卯',1,17,'申'],'45 and 49')
    results={}
    for instant,ds,g0,out in e['lunar']:
        ut=datetime.fromisoformat(instant)
        first=date.fromisoformat(ds)
        check(all((ut+timedelta(hours=h)).date()==first for h in (7,8)), 'UT date')
        t=first+timedelta(days=16)
        check(t.isoformat()==out and day(first)[1]==g0 and gz(t.year-4)=='辛卯','lunar')
        results[t.year]=day(t)
        j,g,m=results[t.year]
        group=root.find(".//*[@id='year-"+str(t.year)+"']")
        check([node.text for node in group.findall(".//*[@class='value']")]==
              [str(t.month)+' 月 '+str(t.day)+' 日',g,m],t)
        check(any(day(t+timedelta(days=d))[1]=='癸巳' for d in (-1,0,1))
              ==(t.year==1951),'one day sensitivity')
    check(len(e['lunar'])==4 and results=={1831:(2389878,'辛未','尾'),1891:(2411789,'壬午','参'),
          1951:(2433700,'癸巳','斗'),2011:(2455612,'乙巳','柳')},results)
    check([n for n in range(1,421) if n%60==n%28==0]==[420],'period')
    phases=e['relative']
    check(not phases['phase_fixed_by_history'] and
          ''.join(M[(10+60*t)%28] for t in range(7))==phases['jiazi'],'relative only')
    possible=''.join(M[(M.index(m)+29)%28] for m in phases['jiazi'])
    check(gz(29)=='癸巳' and possible=='危娄觜柳轸房斗','seven possible stations')
    # Extra screen: no lunar dates are assigned outside the four samples.
    both=[]
    extended=e['extra_check']
    check((extended['from'],extended['through'])==(1651,2011),'extra years')
    for y in range(extended['from'],extended['through']+1,60):
        t=date(y,1,1)
        while t.month<=3:
            if day(t)[1:]==('癸巳','斗'):
                both.append(t.isoformat())
            t+=timedelta(days=1)
    check(both==['1651-01-05','1951-02-22'],both)
    print('Additional screen:',both)
    earlier=date.fromisoformat(both[0])
    for h in (7,8):
        prev,nxt=[(datetime.fromisoformat(extended[k])+timedelta(hours=h)).date()
                  for k in ('prior_conjunction','next_conjunction')]
        check(prev<=earlier<nxt and (earlier-prev).days+1==14 and
              earlier-timedelta(days=16)==date(1650,12,20),'extra counterexample')
    check(e['note51']['chart']=='星宿日馬？','separate hypothesis')
    backs=[]
    for ds,dd in e['winter']:
        t=date.fromisoformat(ds)+timedelta(days=2)
        check(t.isoformat()==dd and gz(t.year-5)=='庚午','month 12')
        backs.append(day(t))
    check(backs==[(2426363,'丙子','箕'),(2448275,'戊子','鬼')],backs)
    print('Four dated trials:',results,'\nAlternate chart:',backs)


def shifts(path, left, right):
    # Optional verification on the exact JPEG display files, without resampling.
    from PIL import Image
    import numpy as np
    def pixels(k):
        with Image.open(path / k) as im:
            return np.asarray(im.convert('L'), dtype=np.int16)
    a,b = map(pixels,(left,right))
    stats = []
    for y in (94,256,430,586):
        for x in (100,246,412,550):
            patch=a[y-32:y+32,x-32:x+32]
            errors=[]
            for dy in range(-12,13):
                for dx in range(-12,13):
                    v=b[y-32+dy:y+32+dy,x-32+dx:x+32+dx]
                    errors.append((int(np.abs(v-patch).sum()),dx,dy))
            stats.append(min(errors))
    return stats


def compare(e,path=None):
    computed={}
    for key,rows in e['patches'].items():
        check(len(rows)==16 and all(s>=0 and max(abs(x),abs(y))<=12 for s,x,y in rows),key)
        val=round(median([s/4096 for s,_,_ in rows]),2)
        tight=sum(max(abs(x),abs(y))<=3 for _,x,y in rows)
        computed[key]=(val,tight)
        if path:
            a,b=key.split('-')
            measured=shifts(path,'Vb'+a,'Vb'+b)
            check(measured==[tuple(t) for t in rows],'patches '+key)
    check(computed=={'35-36':(13.56,16),'46-47':(8.94,16),'39-45':(32.94,0),
                     '41-42':(26.9,1),'47-48':(20.53,1),'40-41':(34.38,2)},computed)
    print('Median intensity errors / optima within 3 px each way:',computed)


def verify(e,images=None,measure=False):
    q=e['dedup']
    check(e['authority']=='SCOPED_READING_ONLY' and q['commit']==e['parent'] and
          (q['status'],q['files'],q['records'],q['truncated'],len(q['hits']))==
          ('PASS',409,2040,False,1) and
          q['request_blob_sha']=='3dbdbf53f7a1efc56ef84a6a65ab83dc8bbdea74','query')
    files=e['facsimiles']
    check(len(files)==len({f['key'] for f in files})==len({f['sha256'] for f in files})==26,'images')
    check(sum('already_in' in f for f in files)==19,'known renderings')
    for f in files:
        k=f['key']
        if k.startswith('Vb'):
            check(f['source'].endswith('/1515/page/'+k[2:]) and
                  f['url'].endswith('115-'+k[2:].zfill(3)+'.jpg'),k)
        else:
            check(f['source']==f['url']+'#page='+('16' if k=='KC16' else '1'),k)
        if 'already_in' in f:
            check(f['sha256'] in HERE.with_name(f['already_in']).read_text(encoding='utf8'),k)
        if images:
            data=(images/k).read_bytes()
            check(len(data)==f['bytes'] and hashlib.sha256(data).hexdigest()==f['sha256'],k)
    check(not measure or images,'--measure needs --images')
    root=ET.parse(HERE.with_suffix('.svg'))
    match(e,root)
    calendar(e,root)
    compare(e,images if measure else None)
    print('PASS.', '26 renderings verified.' if images else 'External bytes not supplied.',
          'Measured.' if measure else 'Using stored patch statistics.')


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--images',type=Path)
    parser.add_argument('--measure',action='store_true',help='Requires Pillow, NumPy, and --images')
    args=parser.parse_args()
    evidence=json.loads(HERE.with_name(HERE.stem+'-evidence.json').read_text(encoding='utf8'))
    verify(evidence,args.images,args.measure)
