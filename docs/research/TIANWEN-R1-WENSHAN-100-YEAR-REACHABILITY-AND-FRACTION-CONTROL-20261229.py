# -*- coding: utf-8 -*-
"""Modern-coordinate countermodel for the historical 518400 count; not a historical calendar reconstruction."""
from fractions import Fraction
from math import floor, ceil
import swisseph as swe

NOMINAL=60*12*60*12
BINS=[(0,1,0)]+[(2*i-1,2*i+1,i) for i in range(1,12)]+[(23,24,0)]

def need(x, why):
    if not x: raise ValueError(why)

def crossing(y,m):
    target=(315+30*m)%360
    guess=swe.julday(y,2,4,4)+m*30.44
    def delta(t):
        v,f=swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)
        need(bool(f&swe.FLG_MOSEPH),'Moshier flag')
        return (v[0]-target+180)%360-180
    a,b=guess-6,guess+6
    need(delta(a)<0<delta(b),'root bracket')
    for _ in range(30):
        mid=(a+b)/2
        if delta(mid)<0: a=mid
        else: b=mid
    return (a+b)/2+8/24

def generate(start,years):
    # Compute both date-boundary candidates over each year as sets for sliding windows.
    a=crossing(start,0)
    result=[]
    for y in range(start,start+years):
        midnight=set(); late=set()
        for m in range(12):
            b=crossing(y,m+1) if m<11 else crossing(y+1,0)
            ym=((y-4)%60)*12+m
            for n in range(floor(a+0.5),ceil(b+0.5)):
                day=n-0.5
                for lo,hi,hh in BINS:
                    if max(a,day+lo/24)<min(b,day+hi/24):
                        d=(n+49)%60
                        midnight.add(ym*720+d*12+hh)
                        late.add(ym*720+((d+(lo==23))%60)*12+hh)
            a=b
        result.append((midnight,late))
    return result

def union_rows(rows,offset,length,policy):
    return len(set().union(*(r[policy] for r in rows[offset:offset+length])))

def sweep(start,length):
    # Independent event sweep (same ephemeris roots, not an independent astronomy engine).
    terms=[crossing(y,m) for y in range(start,start+length) for m in range(12)]
    terms.append(crossing(start+length,0))
    a,b=terms[0],terms[-1]
    # Add all midnight and odd-hour branch transitions; sample positive-length intervals.
    edges=set(terms)
    for day in range(floor(a+0.5),ceil(b+0.5)):
        for hour in (0,1,3,5,7,9,11,13,15,17,19,21,23):
            edge=day-0.5+hour/24
            if a<edge<b: edges.add(edge)
    edges=sorted(edges); m=0; out=[set(),set()]
    for left,right in zip(edges,edges[1:]):
        t=(left+right)/2
        while m+1<len(terms)-1 and t>=terms[m+1]: m+=1
        day=floor(t+0.5); hour=(t-(day-0.5))*24
        hh=floor((hour+1)/2)%12
        ym=((start+m//12-4)%60)*12+m%12
        for p in (0,1):
            d=(day+49+(p==1 and hour>=23))%60
            out[p].add(ym*720+d*12+hh)
    return out

def main():
    need(NOMINAL==518400,'nominal product')
    need((int(swe.julday(1949,10,1,12))+49)%60==0,'day anchor')
    need((int(swe.julday(2019,1,27,12))+49)%60==0,'day anchor 2')
    print('100/120=',Fraction(100,120),'100/130=',Fraction(100,130),'four-sixths threshold=',NOMINAL*4//6,'five-sixths=',NOMINAL*5//6)
    # A structural approximation: 60 tropical years ~21915 days, i.e. +15 mod60.
    # Treat a typical solar-term month as 30 consecutive day phases; this is not
    # a full calendar, just an independent overlap model.
    first=set(range(30)); second={(d+15)%60 for d in first}
    need(len(first|second)==45,'toy cyclic overlap')
    approx=(20*len(first)+40*len(first|second))*12*12
    need(approx==345600 and Fraction(approx,NOMINAL)==Fraction(2,3),'toy century result')
    print('Toy model: 20 year phases once + 40 twice; 30/45 day phases:',approx,Fraction(approx,NOMINAL))
    for start in (1200,1900):
        rows=generate(start,150)
        for off in (0,10,20,30):
            for length in (60,100,120,130):
                if off+length>len(rows): continue
                a,b=(union_rows(rows,off,length,p) for p in (0,1))
                need(0<a<=NOMINAL and 0<b<=NOMINAL,'bound')
                print(start+off,length,a,b,f'{a/NOMINAL:.6f}',f'{b/NOMINAL:.6f}', 'excess above 4/6',a-NOMINAL*4//6,b-NOMINAL*4//6)
        cross=sweep(start,100)
        for p in (0,1):
            need(cross[p]==set().union(*(r[p] for r in rows[:100])), 'independent event sweep set equality')
        print('Independent event sweep exact set equality:',start,100,len(cross[0]),len(cross[1]))
        if start!=1900: continue
        need(union_rows(rows,0,60,0)==264356,'1900-1960 previous result')
        need(union_rows(rows,0,60,1)==263695,'1900-1960 previous result late')
        need(union_rows(rows,0,120,0)==389919,'1900-2020 previous result')
        need(union_rows(rows,0,120,1)==389259,'1900-2020 previous result late')
    print('PASS: bounded modern reachability; ratios do not adjudicate the historical text.')

if __name__=='__main__': main()
