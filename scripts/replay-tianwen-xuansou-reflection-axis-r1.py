#!/usr/bin/env python3
"""Research-only replay of received Xuan-sou day table; no runtime changes."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from fortune_training.ziwei_chart.main_stars import MainStarGenerator

# Inclusive day intervals, zero-based branch origin. Water 26-29 is unresolved.
TABLES = {
    2: [(1,3,2),(4,5,3),(6,7,4),(8,9,5),(10,11,6),(12,13,7),(14,15,8),(16,17,9),(18,19,10),(20,21,11),(22,23,0),(24,25,1),(30,30,4)],
    3: [(1,5,2),(6,8,3),(9,11,4),(12,14,5),(15,17,6),(18,20,7),(21,23,8),(24,26,9),(27,29,10),(30,30,11)],
    4: [(1,7,2),(8,11,3),(12,15,4),(16,19,5),(20,23,6),(24,27,7),(28,30,8)],
    5: [(1,9,2),(10,14,3),(15,19,4),(20,24,5),(25,29,6),(30,30,7)],
    6: [(1,11,2),(12,17,3),(18,23,4),(24,29,5),(30,30,6)],
}
EXPECTED = {2:(26,5,[],0,26),3:(30,8,[1],4,25),4:(30,10,[6,30],5,23),
            5:(30,9,[1],3,26),6:(30,11,[8],4,25)}
def replay():
    totals = {}
    examples = {}
    for n, spans in TABLES.items():
        days = {}
        axis, both, one, neither = 0, [], 0, 0
        for lo, hi, b in spans:
            for day in range(lo, hi+1):
                assert day not in days
                old = ((b+n-1)%12, (b-n+1)%12)
                z = MainStarGenerator.ziwei_anchor(day,n)
                new = (z, MainStarGenerator.tianfu_anchor(z))
                assert sum(old)%12 == 2*b%12
                assert sum(new)%12 == 4
                compatible = b in (2,8)
                assert (sum(old)%12 == 4) == compatible
                axis += compatible
                equal = sum(x==y for x,y in zip(old,new))
                if equal == 2:
                    assert compatible
                    both.append(day)
                elif equal == 1:
                    one += 1
                else:
                    neither += 1
                days[day] = (old,new)
        assert set(range(1,31))-set(days) == ({26,27,28,29} if n==2 else set())
        totals[n] = (len(days),axis,both,one,neither)
        assert totals[n] == EXPECTED[n], (n,totals[n])
        if n==3:
            assert days[8] == ((5,1),(3,1))
            examples["wood3_day8"] = days[8]
        if n==6:
            assert days[20] == ((9,11),(9,7))
            examples["fire6_day20"] = days[20]
    return {"status":"PASS_RECEIVED_TEXT_CONDITIONAL_REPLAY","rows":146,
            "excluded_water_days":[26,27,28,29],"axis_compatible":43,"both_equal":5,
            "one_equal":16,"neither_equal":125,"groups":totals,"examples":examples,
            "ancient_glyph_authority":False,"runtime_changed":False}
if __name__ == "__main__":
    print(json.dumps(replay(), ensure_ascii=False, separators=(",",":")))
