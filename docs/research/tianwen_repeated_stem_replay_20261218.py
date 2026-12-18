from collections import Counter
from itertools import product

counts = {a: {s: Counter() for s in (8,5,6)} for a in ('year','day','both')}
examples = {}
for y,m,d,h in product(range(60),range(12),range(60),range(12)):
    stems = (y%10,(2*(y%5)+2+m)%10,d%10,(2*(d%5)+h)%10)
    for a, eligible in [('year',stems[0]==0),('day',stems[2]==0),('both',stems[0]==stems[2]==0)]:
        if eligible:
            for s in (8,5,6):
                n=stems.count(s)
                counts[a][s][n]+=1
                if n==3:
                    examples.setdefault((a,s),(y,m+1,d,h,stems))
for a, targets in counts.items():
    for s,c in targets.items():
        assert sum(c.values()) == (5184 if a=='both' else 51840)
        print(a,s,[c[i] for i in range(4)],examples.get((a,s)))
assert all(counts['both'][s][3]==0 for s in (8,5,6))