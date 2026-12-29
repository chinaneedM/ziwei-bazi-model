# -*- coding: utf-8 -*-
"""Candidate-only NaYin replay; not a production or prediction rule."""
STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
ELEMENTS = '金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水'
START = dict(木='亥', 火='寅', 金='巳', 水='申', 土='申')
PHASES = ('长生','沐浴','冠带','临官','帝旺','衰','病','死','墓','绝','胎','养')
PILLARS = {STEMS[i%10]+BRANCHES[i%12]:ELEMENTS[i//2] for i in range(60)}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def phase(element, branch):
    return PHASES[(BRANCHES.index(branch)-BRANCHES.index(START[element]))%12]

def own(element, target):
    return [p for p,e in PILLARS.items() if e==element and phase(e,p[1])==target]

def main():
    require(len(ELEMENTS)==30 and len(PILLARS)==60,'cycle')
    expected = {'木':('己亥','庚寅','癸未'),'火':('丙寅','乙巳','甲戌'),'金':('辛巳','壬申','乙丑'),'水':('甲申','癸亥','壬辰'),'土':('戊申','丁亥','丙辰')}
    for e,values in expected.items():
        actual = tuple(own(e,t) for t in ('长生','临官','墓'))
        require(actual==tuple([p] for p in values), e)
        print(e,*values)
    require('戊甲' not in PILLARS and PILLARS['戊申']=='土','variant')
    for target, water, earth in [('长生','甲申','戊申'),('墓','壬辰','丙辰')]:
        require(water[1]==earth[1] and phase('水',earth[1])==target and phase('土',water[1])==target,'borrow geometry')
    case = ['戊午','己未','辛巳','庚寅']
    year = PILLARS[case[0]]
    self_phases = [phase(PILLARS[p],p[1]) for p in case]
    year_phases = [phase(year,p[1]) for p in case]
    require(self_phases==['帝旺','衰','长生','临官'],'self')
    require(year_phases==['帝旺','衰','临官','长生'],'year')
    require(all(p not in own(year,'长生')+own(year,'墓') for p in case),'same-family test')
    print('京镗 own:',*self_phases,'; year:',*year_phases)
    print('PASS: 60合法柱；15自位各唯一；水土借位几何；京例双参照。')

if __name__ == '__main__':
    main()
