"""Historical controls only. Proleptic Gregorian output, Julian day-of-year inputs."""
from datetime import date, timedelta
from importlib.metadata import version
import astronomy as a

# ChineseToGregorian: selected ordinary month start, next ordinary month start,
# leap month start (or 0), leap month number (or 0). Julian day of year, 1-based.
data={991:(49,107,78,2),1051:(74,104,0,0),1111:(71,100,0,0),
      1171:(68,97,0,0),1231:(65,94,0,0),1018:(167,197,138,4),
      1078:(164,193,46,1),1138:(160,190,0,0),1198:(158,187,0,0),1258:(155,184,0,0)}
S,B='甲乙丙丁戊己庚辛壬癸','子丑寅卯辰巳午未申酉戌亥'
gz=[S[i%10]+B[i%12] for i in range(60)]
day=timedelta(days=1)
def convert(y,n):
    # Julian 1 January, noon JDN. JDN at Gregorian ordinal 1 is 1721426.
    k=y+4799
    return date.fromordinal(1+(153*10+2)//5+365*k+k//4-32083+n-1-1721425)
def index(d):
    return (d-date(2000,1,7)).days%60
def get_day(t):
    return (t.Utc()+timedelta(hours=8)).date()
def hit(i,lo,hi):
    x=lo+((i-index(lo))%60)*day
    return x if x<hi else None
def apparent(t):
    ra=a.Equator(a.Body.Sun,t,a.Observer(0,120,0),True,True).ra
    return (12+a.SiderealTime(t)+8-ra)%24

assert {y for y in range(960,1280) if gz[(y-4)%60] in ('辛卯','戊午')}==set(data)
print('astronomy-engine',version('astronomy-engine'))
sets=[set() for _ in range(4)]
for y,(n1,n2,leap,lm) in data.items():
    i=(y-4)%60
    m,lon,h=(2,345,6) if gz[i]=='辛卯' else (5,75,12)
    assert S[(2*i+m+1)%10]+B[m+1]==gz[i]
    lo=convert(y,n1)
    hi=convert(y,leap if lm==m else n2)
    assert (hi-lo).days in (29,30)
    ordinary=hit(i,lo,hi)
    extra=None
    if lm in (m,m-1):
        leap_lo=convert(y,leap)
        leap_hi=convert(y,n2 if lm==m else n1)
        extra=hit(i,leap_lo,leap_hi)
    start=a.SearchSunLongitude(lon,a.Time.Make(y,1,1,0,0,0),190)
    end=a.SearchSunLongitude((lon+30)%360,start,35)
    mid=a.SearchSunLongitude((lon+15)%360,start,24)
    # Include both boundary dates. Ensure no target day is at either boundary.
    x=hit(i,get_day(start),get_day(end)+day)
    assert x not in (get_day(start),get_day(end))
    if x:
        t=a.Time.Make(x.year,x.month,x.day,h,0,0).AddDays(-8/24)
        assert start.ut<t.ut<end.ut and abs(apparent(t)-h)<0.6
    prev=a.SearchMoonPhase(0,mid.AddDays(-31),32)
    nxt=a.SearchMoonPhase(0,prev.AddDays(21),13)
    if get_day(nxt)<=get_day(mid):
        prev=nxt
        nxt=a.SearchMoonPhase(0,prev.AddDays(21),13)
    assert get_day(prev)<=get_day(mid)<get_day(nxt)
    modern=hit(i,get_day(prev),get_day(nxt))
    for dest,d in zip(sets,(x,ordinary,extra,modern)):
        if d:
            assert index(d)==i
            assert S[(2*index(d)+h//2)%10]+B[h//2]==gz[i]
            dest.add(y)
    print(y,gz[i],get_day(start),get_day(end),lo,gz[index(lo)],hi,get_day(prev),
          x or '-',ordinary or '-',extra or '-',modern or '-')
assert sets==[{1051,1111,1018,1198,1258},{1051,1198,1258},{991,1018},{1051,1198,1258}]
assert gz[index(convert(1051,74))]=='壬午' and gz[index(convert(1018,167))]=='壬戌'
assert gz[index(convert(1258,155))]=='庚戌'
assert gz[(1036-53+1-4)%60]=='甲申'
assert gz[(1232-71+1-4)%60]==gz[(1231-70+1-4)%60]=='壬午'
assert gz[index(convert(991,78))]=='辛未'
assert gz[index(convert(1111,71)-2*day)]=='壬辰'
assert gz[index(convert(1198,158))]=='戊戌'
assert gz[index(convert(1018,138))]=='癸巳'
print('PASS')
