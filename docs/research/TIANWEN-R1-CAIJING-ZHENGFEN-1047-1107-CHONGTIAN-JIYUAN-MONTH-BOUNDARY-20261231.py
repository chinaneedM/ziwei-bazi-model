from fractions import Fraction as Q
from math import floor
import json

S = '甲乙丙丁戊己庚辛壬癸'
B = '子丑寅卯辰巳午未申酉戌亥'
GZ = [S[i % 10] + B[i % 12] for i in range(60)]

def historical(n, period, denominator, step, base):
    winter = Q(n * period % (60 * denominator), denominator)
    spring = winter + 3 * step
    def describe(x):
        return {'day': GZ[(base + floor(x)) % 60], 'fraction': str(x % 1), 'nominal_hours': float(24 * (x % 1))}
    return {'winter': describe(winter), 'spring': describe(spring)}

def month_of_first(year_stem):
    return S[(2 * S.index(year_stem) + 2) % 10] + '寅'

def hour_of_hai(day_stem):
    return S[(2 * S.index(day_stem) + 11) % 10] + '亥'

def ephemeris():
    import swisseph as swe
    rows = []
    for year, month, day in [(1047, 2, 14), (1107, 1, 30)]:
        jd = swe.julday(year, month, day, 0, swe.JUL_CAL)
        lo = swe.julday(year, 2, 1, 0, swe.GREG_CAL)
        hi = lo + 10
        for _ in range(50):
            mid = (lo + hi) / 2
            if swe.calc_ut(mid, swe.SUN, swe.FLG_MOSEPH)[0][0] < 315:
                lo = mid
            else:
                hi = mid
        term = (lo + hi) / 2
        assert GZ[(floor(jd + 0.5) + 49) % 60] == '壬辰'
        assert term < jd - 8/24
        rows.append({'year': year, 'julian_birth': [year, month, day], 'gregorian_birth': list(swe.revjul(jd, swe.GREG_CAL)), 'spring_gregorian_UT': list(swe.revjul(term, swe.GREG_CAL)), 'spring_julian_UT': list(swe.revjul(term, swe.JUL_CAL)), 'sun_longitude_at_birth_date_0UT': swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH)[0][0]})
    return {'version': swe.version, 'method': 'MOSEPH, apparent tropical geocentric solar longitude, calc_ut', 'rows': rows}

def verify():
    assert GZ[(GZ.index('丙子') + 16) % 60] == GZ[(GZ.index('戊子') + 4) % 60] == '壬辰'
    assert month_of_first('丁') == '壬寅' and hour_of_hai('壬') == '辛亥'
    f = 10590
    literal = 15 + Q(5314 * 36 + 6, 36 * f)
    equal_year = Q(3867940, 24 * f)
    assert literal - equal_year == Q(3000, f)
    c1 = historical(97556340 + 23, 3867940, f, literal, 0)
    c2 = historical(97556340 + 23, 3867940, f, equal_year, 0)
    assert c1['spring']['day'] == '己卯' and c2['spring']['day'] == '戊寅'
    assert [(GZ.index('壬辰') - GZ.index(c['spring']['day'])) % 60 for c in (c1, c2)] == [13, 14]
    q = 15 + Q(1592 * 4 + 3, 4 * 7290)
    assert q == Q(2662626, 24 * 7290)
    j = historical(28613460 + 7, 2662626, 7290, q, GZ.index('己卯'))
    assert j['winter']['day'] == '丙午' and j['spring']['day'] == '壬辰'
    assert j['spring']['fraction'] == '563/1080'
    assert Q(j['spring']['fraction']) < Q(21, 24)
    return {'status': 'PASS', 'nominal_pillars': '丁亥 壬寅 壬辰 辛亥', 'chongtian_literal': c1, 'chongtian_equal_year': c2, 'jiyuan_1107': j, 'modern_control': ephemeris()}

if __name__ == '__main__':
    print(json.dumps(verify(), ensure_ascii=False, indent=2))
