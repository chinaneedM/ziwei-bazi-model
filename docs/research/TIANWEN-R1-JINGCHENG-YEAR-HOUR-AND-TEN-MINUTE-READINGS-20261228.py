"""Position and date checks for two worked examples, independent of the product."""
import argparse
from datetime import date, timedelta
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve()
G,Z = '甲乙丙丁戊己庚辛壬癸','子丑寅卯辰巳午未申酉戌亥'
I = Z.index
R = range(12)


def check(test,msg):
    if not test:
        raise ValueError(msg)


def z(n):
    return Z[n%12]


def gz(n):
    return G[n%10]+z(n)


def month(stem,n):
    return G[(2*G.index(stem)+n+1)%10]+z(n+1)


def hour(stem,h):
    return G[(2*G.index(stem)+h)%10]+z(h)


def clock(s):
    # Whole minutes in the printed intervals. 24:00 is the closing minute.
    hh,mm = map(int,s.split(':'))
    check(0<=hh<=24 and 0<=mm<60 and 0<hh*60+mm<=1440,'clock')
    k = hh*60+mm+59
    return k//120%12,k%120+1


def rank(t,unit):
    check(1<=t<=120, 'elapsed')
    return (t-1)//unit+1


def walk(first,n,step=1):
    return ''.join(z(I(first)+i*step) for i in range(n))


def chain(x,branch,day_step=1,ke_step=1,width=10):
    m,d=x['lunar']
    h,t=clock(x['clock'])
    jan=I(x['jan_zi'])+I(branch)
    mo=jan+m-1
    dy=mo+day_step*(d-1)
    hr=dy+h
    ke=hr+ke_step*(rank(t,width)-1)
    return ''.join(z(p) for p in (jan,mo,dy,hr,ke))


def dates(e):
    a,b=e['A'],e['B']
    table=e['book_tables']
    check(''.join(month(g,6) for g in G[:5])==table['m6'],'June')
    for k,h in [('shen',8),('hai',11),('early_late_zi',0)]:
        check(''.join(hour(g,h) for g in G[:5])==table[k],k)
    check((table['minute_scale'],table['ke_per_branch'],table['fen_per_branch'])==(10,12,60),'scale')
    check(not any(gz(y)=='辛巳' and month(gz(y)[0],6)=='癸未' for y in range(60)), 'joint impossible')
    check((a['year_number'],a['calendar_assumption'],b['year_number'],b['calendar_comparison'])
          ==(None,1998,2000,2001),'chronology')
    check(a['pillars']==['戊寅','己未','癸酉','庚申'] and
          b['pillars']==['辛巳','癸未','丙子','己亥'],'retain printed forms')
    check(len(e['calendar'])==3,'calendar')
    expected={1998:(2451020,'1111','戌卯巳丑戌'),2000:(2451743,'0111','子巳申未戌'),
              2001:(2452127,'1000','丑午酉申亥')}
    for source,first,chosen,year_text in e['calendar']:
        start,day=map(date.fromisoformat,(first,chosen))
        x=a if source=='HD1' else b
        m,d=x['lunar']
        check((day-start).days==d-1 and m==6 and start.year==day.year, first)
        y=gz(day.year-4)
        check(y==year_text, 'year')
        jdn=day.toordinal()+1721425
        p=gz(jdn+49)
        h,t=clock(x['clock'])
        row=[y,month(y[0],m),p,hour(p[0],h)]
        mask=''.join('1' if v==w else '0' for v,w in zip(row,x['pillars']))
        result=(jdn,mask,chain(x,y[1]))
        check(result==expected.pop(day.year),result)
        check(x['ke']==rank(t,10),'ordinal')
        print(source,chosen,' '.join(row),*result)
    check(not expected,'coverage')


def timings(e):
    a,b=e['A'],e['B']
    check((a['clock'],b['clock'])==('16:37','21:36'),'clock values')
    check(clock('00:01')==(0,61) and clock('01:00')==(0,120) and
          clock('23:00')==(11,120) and clock('23:01')==(0,1) and clock('24:00')==(0,60),'ends')
    check([clock(v) for v in ('15:00','15:01','17:00','17:01','21:00','21:01','23:00')]
          ==[(7,120),(8,1),(8,120),(9,1),(10,120),(11,1),(11,120)], 'hour boundaries')
    check([rank(i,10) for i in range(1,121)]==[v for v in range(1,13) for _ in range(10)],'bins')
    check((a['spelling'],a['normalized'])==('戍','戌'),'graph')
    path=chain(a,'寅')
    check(a['normalized']+a['printed_month']+a['printed_day']==path[:3],'A beginning')
    check(a['steps_hour']==walk(path[2],9) and a['steps_hour'][-1]==path[3]=='丑','A list')
    check(a['hour_end']=='申' and a['hour_end']!=path[3],'A contradiction')
    check(a['steps_ke']==walk(a['hour_end'],10) and a['steps_ke'][-1]=='巳','A given hour')
    check(walk('丑',10)[-1]==path[-1]=='戌','A computed hour')
    check(walk('申',10,-1)[-1]=='亥' and walk('申',rank(97,15))[-1]=='寅','A negative tests')
    check(b['printed']==chain(b,'巳') and b['printed']=='丑午酉申亥','B printed')
    check((chain(b,'巳',-1)[2],chain(b,'巳',ke_step=-1)[4],chain(b,'巳',width=15)[4])
          ==('卯','巳','戌'),'B negative tests')
    check((a['jan_zi'],b['jan_zi'],b['ming'])==('申','申','午') and
          z(2-I(b['ming']))==b['jan_zi'],'chart B')
    check(rank(97,2)==a['fen']==49 and
          a['fen_text']==[[1,'申'],[2,'亥'],[3,'子'],[49,'申']],'subdivision')
    def fit(rows):
        return [(z(n),s) for n in R for s in [1,-1] if all(z(n+s*(k-1))==p for k,p in rows)]
    ff=a['fen_text']
    check(not fit(ff) and fit(ff[1:3])==[('戌',1)] and
          fit([ff[0],ff[-1]])==[('申',1),('申',-1)], 'positions 1-3,49')
    print('A positions 1,2,3,49 have no constant unit step; 1 and 49 alone admit either sign.')


def leap(e):
    l=e['leap']
    dates=[date.fromisoformat(l[k]) for k in ['regular_fifth','extra_fifth','regular_sixth']]
    check(dates[2].isoformat()==e['calendar'][0][1] and
          [dates[i+1]-dates[i] for i in (0,1)]==[timedelta(days=29)]*2,'leap dates')
    check(l['cut']==16 and l['explicit_day_reindex'] is None,'boundary')
    check(dates[1]+timedelta(days=l['cut']-1)==date(1998,7,9),'date 16')
    jan=I(chain(e['A'],'寅')[0])
    may,june=jan+4,jan+5
    check([z(may),z(june),z(jan+6)]==list('寅卯辰'),'leap anchors')
    check([z(may),z(may+29),z(june),z(june+15)]==list('寅未卯午'),'day hypotheses')
    print('1998 extra fifth month day 1: 寅 or 未; day 16: 卯 or 午, conditional only.')


def references(e):
    c=e['cai']
    check([yy+1911 for yy,_ in c['dates']]==[1985,1988],'bibliographic')
    check(c['palace_at_yin']=='子女' and c['composed_check_only'] is True,'reading')
    m=I(c['ming'])
    t=I(c['annual'][1])
    check((2-m)%12==9 and z(t+9)=='戌','Cai')
    check([month(c['annual'][0],b) for b in (1,2)]==c['other_route']==['戊寅','己卯'],'Cai month')
    check([(a,b) for a in R for b in R if z(a+2-b)=='寅']==[(a,a) for a in R],'fixed 寅')
    check((e['excluded']['work'],e['excluded']['system'])==
          ('太乙人道命法二','百六小限'),'distinct treatise')


def figure(e):
    root=ET.parse(HERE.with_suffix('.svg'))
    a,b=e['A'],e['B']
    rows={'A1':chain(a,'寅')[:3]+a['hour_end']+a['steps_ke'][-1],
          'A2':chain(a,'寅'),'B1':b['printed'],'B2':chain(b,'辰')}
    for name,path in rows.items():
        cells=root.find(".//*[@id='"+name+"']").findall(".//*[@class='cell']")
        check(''.join(v.text for v in cells)==path,name)
    print('Diagram:',rows)


def verify(e,images=None):
    q=e['dedup']
    check(e['authority']=='SCOPED_READING_ONLY' and q['commit']==e['parent'] and
          (q['status'],q['files'],q['records'],q['truncated'],len(q['hits']))==
          ('PASS',409,2040,False,1) and
          q['request_blob_sha']=='356d0e5ee4cc709d6c8021a45d41512b40d164de','query')
    files=e['facsimiles']
    check(len(files)==len({f['key'] for f in files})==len({f['sha256'] for f in files})==23,'images')
    for f in files:
        k=f['key']
        if k=='CT39':
            check(f['source'].endswith('djvu/39') and 'page39-' in f['url'],k)
        else:
            check(f['source']==f['url']+'#page='+k[2:],k)
        if images:
            data=(images/k).read_bytes()
            check(len(data)==f['bytes'] and hashlib.sha256(data).hexdigest()==f['sha256'],k)
    dates(e)
    timings(e)
    leap(e)
    references(e)
    figure(e)
    print('PASS.', '23 renderings verified.' if images else 'External bytes not supplied.')


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--images',type=Path)
    evidence=json.loads(HERE.with_name(HERE.stem+'-evidence.json').read_text(encoding='utf8'))
    verify(evidence,parser.parse_args().images)
