# -*- coding: utf-8 -*-
"""Modern astronomical sensitivity control, not a reconstruction of Tang calendars."""
from math import floor
import swisseph as swe

NAME = ('winter_solstice', 'conjunction')
STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
LON = 108.94  # illustrative east longitude near Chang'an, not a proved observatory


def need(test, msg):
    if not test:
        raise ValueError(msg)


def angle(x):
    return (x + 180) % 360 - 180


def longitude(t, body, use_ut):
    values, flag = (swe.calc_ut if use_ut else swe.calc)(t, body, swe.FLG_MOSEPH)
    need(bool(flag & swe.FLG_MOSEPH), 'Moshier flag')
    return values[0]


def event(t, kind, use_ut):
    sun = longitude(t, swe.SUN, use_ut)
    if kind == 0:
        return angle(sun - 270)
    return angle(longitude(t, swe.MOON, use_ut) - sun)


def root(kind, use_ut):
    a = swe.julday(640, 12, 18, 0, swe.JUL_CAL)
    b = a + 1.0
    need(event(a, kind, use_ut) < 0 < event(b, kind, use_ut), 'bracket')
    for _ in range(32):
        c = (a + b) / 2
        if event(c, kind, use_ut) < 0:
            a = c
        else:
            b = c
    return (a + b) / 2


def nasa_delta_t():
    # Espenak/Meeus 500--1600 polynomial, middle of December 640.
    u = (640 + 11.5 / 12 - 1000) / 100
    return (1574.2 - 556.01*u + 71.23472*u**2 + 0.319781*u**3
            - 0.8503463*u**4 - 0.005050998*u**5 + 0.0083572073*u**6)


def fmt(t, cal=swe.JUL_CAL):
    y, m, d, hr = swe.revjul(t, cal)
    sec = floor(hr*3600 + 0.5)
    need(sec < 86400, 'no rounded date rollover in selected results')
    return f'{y:04d}-{m:02d}-{d:02d} {sec//3600:02d}:{sec//60%60:02d}:{sec%60:02d}'


def day_label(t, zi_initial=False):
    j = floor(t + 0.5 + (1/24 if zi_initial else 0))
    i = (j + 49) % 60
    return STEMS[i % 10] + BRANCHES[i % 12]


def main():
    print('Swiss Ephemeris', swe.version)
    need(day_label(swe.julday(1949, 10, 1, 12)) == '甲子', 'day anchor 1949')
    need(day_label(swe.julday(2019, 1, 27, 12)) == '甲子', 'day anchor 2019')
    official = swe.julday(640, 12, 19, 0, swe.JUL_CAL)
    need(day_label(official) == '甲子', 'Julian official-day candidate')
    need(fmt(official, swe.GREG_CAL).startswith('0640-12-22'), 'Gregorian conversion')
    print('Official date coordinate candidate:', fmt(official), fmt(official, swe.GREG_CAL), day_label(official))
    print('NASA polynomial delta T seconds', round(nasa_delta_t(), 2))
    for k in range(2):
        tt, ut = root(k, False), root(k, True)
        dt = swe.deltat_ex(ut, swe.FLG_MOSEPH)*86400
        need(abs((tt-ut)*86400-dt) < 0.05, 'TT/UT root consistency')
        local = ut + LON/360
        print(NAME[k], 'TT JD', f'{tt:.9f}', 'UT JD', f'{ut:.9f}', 'Swiss delta T seconds', f'{dt:.2f}')
        print(' UT Julian', fmt(ut), 'UT proleptic Gregorian', fmt(ut,swe.GREG_CAL))
        for label,delta,off in [('Swiss mean longitude',dt,LON/15),('NASA mean longitude',nasa_delta_t(),LON/15),('Swiss hypothetical UT+8',dt,8),('Swiss deltaT-600s mean longitude',dt-600,LON/15),('Swiss deltaT+600s mean longitude',dt+600,LON/15)]:
            t=tt-delta/86400+off/24
            print(' ',label,fmt(t),day_label(t),day_label(t,True))
        need(day_label(local) == '癸亥', 'Swiss local midnight date')
        if k == 1:
            need(day_label(local,True) == '癸亥', 'Swiss local 23 boundary')
            need(day_label(ut+8/24,True) == '甲子', 'fixed +8 23 boundary')
            edge23=official-1/24
            print(' conjunction delta T at local 23:00 threshold seconds',f'{(tt+LON/360-edge23)*86400:.2f}')
            print(' conjunction delta T at local midnight threshold seconds',f'{(tt+LON/360-official)*86400:.2f}')
            print(' conjunction local 23:00 threshold east longitude',f'{360*(edge23-ut):.6f}')
    print('PASS: coordinate sensitivity only; no ancient observed times, historical algorithm or natal day-boundary adjudication.')


if __name__ == '__main__':
    main()
