"""Normalized bounded transcription of TNVNPF-110 scans 10–12; not a production change."""
from collections import Counter
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
OBS={4:{'巳':[25,19,16,6],'午':[29,23,20,10],'未':[27,24,14],'申':[18,28],'辰':[21,15,12,2],'酉':[22],'卯':[17,11,8],'戌':[26],'寅':[13,7,4],'丑':[9,3],'子':[5],'亥':[30,1]},3:{'巳':[14,12,4],'午':[7,17,15],'未':[10,18,20],'申':[13,21,23],'辰':[11,9,1],'酉':[16,24,26],'卯':[8,6],'戌':[19,27,29],'寅':[5,3],'丑':[28,2],'子':[25],'亥':[30,22]},2:{'巳':[9,8],'午':[11,10],'未':[12,13],'申':[14,15],'辰':[30,7,6],'酉':[16,17],'卯':[29,28,5,4],'戌':[18,19],'寅':[27,26,3,2],'丑':[25,24,1],'子':[23,22],'亥':[21,20]},6:{'巳':[29,24,10],'午':[30,16,2],'未':[22,8],'申':[28,14],'辰':[23,18,4],'酉':[20,1],'卯':[27,17,12],'戌':[26,7],'寅':[21,11,6],'丑':[25,5],'子':[19,9],'亥':[13,3]},5:{'巳':[24,20,8],'午':[29,25,13,1],'未':[30,18,6],'申':[23,11],'辰':[27,19,15,3],'酉':[28,16],'卯':[22,14,10],'戌':[21],'寅':[17,9,5],'丑':[12,4],'子':[7],'亥':[26,2]}}
def position(n,d):
    q=(d+n-1)//n
    r=q*n-d
    return BRANCHES[(q+1+(-r if r%2 else r))%12]
if __name__=='__main__':
    total=0
    for n,table in sorted(OBS.items()):
        observed=[(b,d) for b,days in table.items() for d in days]
        counter=Counter(d for b,d in observed)
        missing=sorted(set(range(1,31))-counter.keys())
        mismatches=[(b,d,position(n,d)) for b,d in observed if position(n,d)!=b]
        duplicates=[d for d,v in counter.items() if v>1]
        assert not mismatches and not duplicates
        assert missing==([15] if n==6 else [])
        total+=len(observed)
        print(n,len(observed),missing,mismatches,duplicates)
    assert total==149
    print('total',total,'unread fire day 15; modern expected palace only:',position(6,15))
    print('earth day 10:',position(5,10))