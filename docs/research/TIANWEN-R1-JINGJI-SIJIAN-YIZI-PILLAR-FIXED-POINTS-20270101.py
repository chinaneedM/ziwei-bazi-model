"""从仓库根目录用 PYTHONPATH=src 运行，依赖项目 astronomy-engine。"""
from datetime import date, datetime, timedelta, timezone
from importlib.metadata import version

from fortune_training.calendar_foundation.bazi import BaziTimeResolver
from fortune_training.calendar_foundation.solar import SolarTimeEngine
from fortune_training.ziwei_chart.registries import NAYIN_PAIRS

S, B = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
cycle = [S[i%10]+B[i%12] for i in range(60)]
def pair(p, is_month):
    idx = S.index(p[0]) % 5
    start = ('丙戊庚壬甲' if is_month else '甲丙戊庚壬')[idx]
    n = (B.index(p[1]) - (2 if is_month else 0)) % 12
    return S[(S.index(start)+n)%10]+p[1]

def by_branch(p):
    return (B.index(p[1])-2)%12

month = {x for x in cycle if pair(x, True)==x}
hour = {x for x in cycle if pair(x, False)==x}
both = sorted(month & hour,key=by_branch)
assert len(month)==len(hour)==12
assert month-hour=={'壬子','辛丑'} and hour-month=={'甲子','癸丑'}
assert both == '壬寅 辛卯 庚辰 己巳 戊午 丁未 丙申 乙酉 甲戌 癸亥'.split()
assert pair('己酉',True)==pair('己酉',False)=='癸酉'
for raw,n in [('壬寅 辛卯 庚辰 丁未 丙申 己酉 甲戌 癸亥',7),
              ('壬寅 辛卯 庚辰 己巳 戊午 丁未 丙申 己酉 甲戌 癸亥',9)]:
    assert len(set(raw.split()).intersection(both))==n
for p in ('己酉','乙酉'):
    print(p,pair(p,True),pair(p,False),NAYIN_PAIRS[cycle.index(p)//2])
print('astronomy-engine',version('astronomy-engine'))
solar=SolarTimeEngine()
resolver=BaziTimeResolver()
zone=timezone(timedelta(hours=8))

def samples(p, lo, hi):
    """Only test centers of double hours. The search is constructive, not an exhaustive census."""
    for y in range(lo,hi+1):
        if cycle[(y-4)%60]!=p:
            continue
        base=date(y,1,1)
        # All target months are 寅 to 亥. A branch-center match suffices.
        i=(cycle.index(p)-(base-date(2000,1,7)).days)%60
        for offset in range(i,366,60):
            d=base+timedelta(days=offset)
            if d.year!=y or abs(d.month-B.index(p[1]))>1:
                continue
            t=datetime(y,d.month,d.day,2*B.index(p[1]),tzinfo=zone).astimezone(timezone.utc)
            a=solar.resolve(t,120.0,28800).local_apparent_solar_datetime
            chart=resolver.resolve(t,a,year_boundary_policy='START_OF_SPRING',
                                   day_boundary_policy='MIDNIGHT',late_zi_hour_stem_policy='CURRENT_DAY_STEM')
            assert chart.day_pillar==chart.hour_pillar==p
            if chart.year_pillar==chart.month_pillar==p:
                hours=min(t-chart.active_month_boundary.utc_instant,
                          chart.next_month_boundary.utc_instant-t).total_seconds()/3600
                yield d.isoformat(),a.strftime('%H:%M'),round(hours,2)

for p in both:
    results=list(samples(p,1800,2199))
    example=max(results,key=lambda x:x[2])
    assert example[2]>24
    print(p, *example)
print('PASS')
