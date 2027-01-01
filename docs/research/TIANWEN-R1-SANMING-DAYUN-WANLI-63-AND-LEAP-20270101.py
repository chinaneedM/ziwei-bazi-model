"""Wanli Dayun. Lunar dates from sexagenary month starts, checked against a separate table."""
from pathlib import Path
from itertools import combinations
from hashlib import sha256
import json
import sys

cycle = ['甲乙丙丁戊己庚辛壬癸'[i%10]+'子丑寅卯辰巳午未申酉戌亥'[i%12] for i in range(60)]
branch = '子丑寅卯辰巳午未申酉戌亥'
names = '正 二 三 四 闰四 五 六 七 八 九 十 十一 十二 次正'.split()
new = '癸亥 癸巳 壬戌 壬辰 辛酉 庚寅 庚申 己丑 戊午 戊子 戊午 丁亥 丁巳 丁亥'.split()
# 1368 to 1578 inclusive. Select every 甲 by year stem only. 0 means no insertion.
leap = [0,10,0,0,9,0,0,7,0,0,6,0,0,4,0,0,2,0,0,2,12]
row = [1504,17,47,76,106,164,194,223,252,282,312,341,371,135,4,384]

def forward(a,b):
    return (cycle.index(b)-cycle.index(a))%60


def main():
    shi = (29-24)*12+branch.index('申')-branch.index('巳')
    assert (shi,divmod(shi*10,360),shi*10//30)==(63,(1,270),21)
    assert [36+i for i in (-1,0,1)]==[35,36,37]
    years = list(range(1374,1579,10))
    assert [y for y,m in zip(years,leap,strict=True) if m==4]==[1504]
    assert [(y,m) for y,m in zip(years,leap) if (y-4)%60==0]==[(1384,10),(1444,7),(1504,4),(1564,2)]
    lengths = [forward(a,b) for a,b in zip(new,new[1:])]
    assert set(lengths)=={29,30}
    print('month, first day, length',list(zip(names[:13],new[:13],lengths,strict=True)))
    days = sorted(row[1:14])+[row[1]+row[15]]
    assert [x-y for x,y in zip(days[1:],days)]==lengths
    assert [m for m,n in zip(names,lengths) if n==29]==['二','四','闰四','六','七','十']
    assert sum(lengths)==384 and sum(lengths[:12])==354 and lengths[-1]==30
    assert 354+6==384+6-30==360
    assert cycle[(cycle.index(new[-2])+6)%60]=='癸亥'
    assert [forward(new[0],'癸酉')+1,forward(new[-2],'己卯')+1]==[11,23]
    # Hypothetical 13 months, six small. Combinatorics only, not a frequency estimate.
    cases=[sum(k<12 for k in ids) for ids in combinations(range(13),6)]
    assert (cases.count(6),cases.count(5))==(924,792)
    assert 12*30-5+6==361
    if len(sys.argv)>1:
        data=Path(sys.argv[1]).read_bytes()
        assert sha256(data).hexdigest()=='dd09b28914edfb2807afc7304794dd3ef137ff5253f721e2710628f02112bafe'
        rows=json.JSONDecoder().raw_decode(data.decode().split('function ChineseToGregorian(){return')[1])[0]
        assert [r[14] for r in rows if r[0] in years]==leap
        assert [r for r in rows if r[0]==1504]==[row]
    print('PASS',shi,'shi',shi*10,'scaled days',sum(lengths[:12])+6,'elapsed days')


if __name__=='__main__':
    main()
