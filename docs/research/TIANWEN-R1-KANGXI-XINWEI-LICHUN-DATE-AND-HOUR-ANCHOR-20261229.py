# -*- coding: utf-8 -*-
"""Bounded date and time controls, not a reconstruction of the Qing calendar.
Requires pyswisseph; no network, no prediction or production rule changes.
"""
from datetime import date, timedelta
import swisseph as swe

STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'


def need(ok, why):
    if not ok:
        raise ValueError(why)


def pillar(i):
    return STEMS[i % 10] + BRANCHES[i % 12]


def day_index(d):
    return (int(swe.julday(d.year, d.month, d.day, 12, swe.GREG_CAL)) + 49) % 60


def clock(jd):
    y, m, d, hr = swe.revjul(jd, swe.GREG_CAL)
    seconds = round(hr * 3600)
    day = date(y, m, d) + timedelta(days=seconds // 86400)
    seconds %= 86400
    return f'{day.isoformat()} {seconds//3600:02d}:{seconds//60%60:02d}:{seconds%60:02d}'


def solar_root(calc):
    a = swe.julday(1692, 2, 2, 0, swe.GREG_CAL)
    b = swe.julday(1692, 2, 6, 0, swe.GREG_CAL)
    def residual(t):
        p, flags = calc(t, swe.SUN, swe.FLG_MOSEPH)
        need(bool(flags & swe.FLG_MOSEPH), 'Moshier ephemeris flag')
        return (p[0]-315+180) % 360 - 180
    need(residual(a) < 0 < residual(b), 'root bracket')
    for _ in range(40):
        c = (a+b)/2
        if residual(c) < 0:
            a = c
        else:
            b = c
    return (a+b)/2


def hour_pillar(day, branch):
    return STEMS[(2*day+branch)%10]+BRANCHES[branch]


def month_pillar(year, month):
    return STEMS[(2*year+2+month-1)%10]+BRANCHES[(month+1)%12]


def replay_synthetic(minutes, spring_minute, policy):
    # Minutes from the beginning of the hypothetical Xin-you civil date.
    # Fixed equal hours and a chosen 23:30 spring, NOT a recorded event.
    base = 57  # 辛酉, index 57
    need(pillar(base) == '辛酉', 'sample day')
    civil = base + minutes//1440
    within = minutes % 1440
    branch = ((within+60)//120)%12
    next_anchor = int(within >= 1380)
    day = civil + (next_anchor if policy == 'zi_initial' else 0)
    anchor = (civil+next_anchor if policy == 'split_continuous' else day)
    year = next(i for i in range(60) if pillar(i) == ('癸丑' if minutes < spring_minute else '甲寅'))
    month = 12 if minutes < spring_minute else 1
    return (pillar(year),month_pillar(year%10,month),pillar(day),hour_pillar(anchor%10,branch))


def main():
    swe.set_ephe_path('')
    need(day_index(date(1949,10,1)) == day_index(date(2019,1,27)) == 0, 'modern JDN anchors')
    # Received Qing Shilu month-start labels; no computed ancient lunation substituted.
    start = date(1692,1,18)
    seventeenth = start + timedelta(days=16)
    eighteenth = start + timedelta(days=17)
    next_month = date(1692,2,17)
    need(pillar(day_index(start)) == '辛巳', 'month start')
    need(pillar(day_index(seventeenth)) == '丁酉', 'day 17')
    need(pillar(day_index(eighteenth)) == '戊戌', 'day 18')
    need((next_month-start).days == 30 and pillar(day_index(next_month)) == '辛亥', 'next month check')
    for d in (start,seventeenth,eighteenth,next_month):
        print('date',d,pillar(day_index(d)))
    ut = solar_root(swe.calc_ut)
    tt = solar_root(swe.calc)
    delta = swe.deltat_ex(ut,swe.FLG_MOSEPH)
    need(abs(tt-ut-delta)*86400 < 0.05, 'TT/UT conversion')
    eq = swe.time_equ(ut)
    print('Swiss',swe.version,'TT JD',f'{tt:.9f}','UT JD',f'{ut:.9f}',clock(ut), 'deltaT seconds',f'{delta*86400:.3f}','equation of time min',f'{eq*1440:.3f}')
    local = ut+116.39/360+eq
    midnight = swe.julday(1692,2,4,0,swe.GREG_CAL)
    need(midnight+1/24 < local < midnight+3/24, 'Beijing example Chou hour')
    for label, value in [('Beijing mean',ut+116.39/360),('Beijing apparent',local),('UTC+8 illustrative',ut+8/24),('Shaoxing example apparent',ut+120.58/360+eq),('Changan example apparent',ut+108.94/360+eq)]:
        print(label,clock(value))
    print('Beijing apparent after midnight (s)', round((local-midnight)*86400,3))
    print('Hours earlier needed for prior-day 23-24 window', round((local-midnight)*24,4), round((local-midnight)*24+1,4))
    # Reuse the already studied printed example, without counting a new textual witness.
    samples = (1350,1395,1425,1470)  # 22:30,23:15,23:45,next day 00:30
    rows = [replay_synthetic(m,1410,'split_continuous') for m in samples]
    need(rows[0]==('癸丑','乙丑','辛酉','己亥'), 'printed before-spring example')
    need(rows[2]==('甲寅','丙寅','辛酉','庚子'), 'printed after-spring night-Zi example')
    need(rows[3]==('甲寅','丙寅','壬戌','庚子'), 'printed next-day example')
    need(rows[1]==('癸丑','乙丑','辛酉','庚子'), 'unobserved within-hour condition')
    for minute in samples:
        print('synthetic minute',minute,[(p,' '.join(replay_synthetic(minute,1410,p))) for p in ('split_continuous','midnight_same_day_hour','zi_initial')])
    print('PASS: fixed date anchors, modern ephemeris control, synthetic independent thresholds.')


if __name__ == '__main__':
    main()
