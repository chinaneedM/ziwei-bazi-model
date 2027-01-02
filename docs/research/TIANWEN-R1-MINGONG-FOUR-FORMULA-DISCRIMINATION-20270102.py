#!/usr/bin/env python3
"""Reproduce the bounded 12x12 comparison of three text-specified mingong rules.

Branches are indexed 子=0, 丑=1, ... 亥=11. This is a formal replay of
the cited rules only; it is not a calendar conversion or empirical test.
"""
from collections import Counter

def mod12(value: int) -> int:
    return value % 12

def yuanhai_ziwei_daozang(month: int, hour: int) -> int:
    # 子起正月，逆数生月；生时置于生月宫，顺数至卯。
    return mod12(4 - month - hour)

def sancai_xu_anchor(month: int, hour: int) -> int:
    # 戌(10)起正月，逆数生月；生时置于生月宫，顺数至卯。
    return mod12(14 - month - hour)

def ziwei_quanshu_ming(month: int, hour: int) -> int:
    # 寅(2)起正月，顺数生月；从生月宫起子，逆数至生时安命。
    return mod12(month + 1 - hour)

def ziwei_quanshu_shen(month: int, hour: int) -> int:
    # 同一月宫起子，顺数至生时安身。
    return mod12(month + 1 + hour)

def main() -> None:
    counts = Counter()
    for month in range(1, 13):
        for hour in range(12):
            y = yuanhai_ziwei_daozang(month, hour)
            s = sancai_xu_anchor(month, hour)
            z = ziwei_quanshu_ming(month, hour)
            counts["yuanhai_sancai_equal"] += y == s
            counts["yuanhai_ziwei_equal"] += y == z
            counts["sancai_ziwei_equal"] += s == z
            counts["rows"] += 1
    assert counts["rows"] == 144
    assert counts["yuanhai_sancai_equal"] == 0
    assert counts["yuanhai_ziwei_equal"] == 0
    assert counts["sancai_ziwei_equal"] == 0
    assert yuanhai_ziwei_daozang(4, 2) == 10  # 戌
    assert sancai_xu_anchor(3, 9) == 2       # 寅
    assert ziwei_quanshu_ming(1, 0) == 2     # 寅
    print(dict(counts))
    print("PASS")

if __name__ == "__main__":
    main()
