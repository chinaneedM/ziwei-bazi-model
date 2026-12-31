from fractions import Fraction as F
from math import floor
import json

S, B = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
G = [S[i % 10] + B[i % 12] for i in range(60)]
U, Y, N, E = 23700, 8656273, 699875, 83185070

def jdn(y,m,d):
    a=(14-m)//12; v=y+4800-a; u=m+12*a-3
    return d+(153*u+2)//5+365*v+v//4-32083

def gz(j):
    return G[(j+49)%60]

def year(y):
    return G[(y-4)%60]

def month(y,m):
    return S[(2*(S.index(year(y)[0])%5)+2+m-1)%10]+B[(2+m-1)%12]

def verify():
    q=F(Y,24*U); lun=F(N,U)
    assert q==15+F(5178*360+15,360*U)
    winters=[]
    for y, expected in ((1077,'己巳'),(1078,'甲戌')):
        w=F((E+y-1074)*Y,U)
        j=jdn(y-1,12,15)
        assert G[floor(w)%60]==gz(j)==expected
        winters.append([y-1,j,expected,str(w%1)])
    w=F((E+4)*Y,U); anchor=jdn(1077,12,15)-floor(w)
    shuo=F(((E+4)*Y)//N*N,U)
    civil=[jdn(1077,11,19),jdn(1077,12,18),jdn(1078,1,17),jdn(1078,2,15),jdn(1078,3,17),jdn(1078,4,15)]
    assert [gz(j) for j in civil]==['戊申','丁丑','丁未','丙子','丙午','乙亥']
    months=[]
    for i,j in enumerate(civil):
        a=shuo+i*lun; z=a+lun
        middle=[k for k in range(-4,12) if a<=w+k*2*q<z]
        civil_middle=[k for k in range(-4,12) if floor(a)<=floor(w+k*2*q)<floor(z)]
        m=floor(a)+anchor
        months.append({'index':i,'mean_jdn':m,'civil_jdn':j,'difference_days':m-j,'mean_midqi':middle,'mean_midqi_by_day':civil_middle})
    assert [x['difference_days'] for x in months]==[-1,0,-1,0,-1,0]
    assert [x['mean_midqi'] for x in months]==[x['mean_midqi_by_day'] for x in months]==[[0],[1],[2],[],[3],[4]]
    spring=w+3*q; term=floor(spring)+anchor
    assert term==jdn(1078,1,30) and gz(term)=='庚申' and spring%1==F(96289,189600)
    start,end=civil[2],civil[3]
    assert end-start==29 and term-start==13 and end-term-1==15
    assert (year(1078),month(1078,1))==('戊午','甲寅') and (year(1077),month(1077,12))==('丁巳','癸丑')
    assert all(gz(start+k)==G[(G.index('丁未')+k)%60] for k in range(end-start))
    return {'status':'PASS','winter_anchors':winters,'mean_conjunctions_vs_calendar':months,'civil_start_JDN':start,'civil_end_exclusive_JDN':end,'dual_label_days':end-start,'spring_mean_JDN':term,'spring_fraction':str(spring%1),'days_before_spring':term-start,'excluded_spring_day':1,'days_after_spring':end-term-1,'civil_label_candidate_song':['戊午','甲寅'],'civil_label_candidate_liao':['丁巳','癸丑']}

if __name__=='__main__':
    print(json.dumps(verify(),ensure_ascii=False,indent=2))
