#!/usr/bin/env python3
"""Read-only conditional comparison of the 2015 received text, not ancient glyph collation."""
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from fortune_training.ziwei_chart.transformations import ASSIGNMENTS_BY_STEM
from fortune_training.ziwei_chart.four_transformation_historical_candidates import (
    FULLBOOK_SHIDIAN_TABLE, ZHONGZHOU_WANGTINGZHI_TABLE,
)
STEMS = "甲乙丙丁戊己庚辛壬癸"
# Received text l109–116; simplified abbreviations, retain ambiguous 鳳 and 相.
# Six labels; adjacent two characters in the 禄 field are only a provisional parse.
ROWS = [
    [
        "雷",
        "医",
        "暴鳳",
        "鬼",
        "医",
        "雷"
    ],
    [
        "极",
        "雷",
        "驿雷",
        "驿",
        "白",
        "常"
    ],
    [
        "阁",
        "常",
        "鳳鬼",
        "医",
        "暴",
        "白"
    ],
    [
        "驿",
        "暴",
        "医鳳",
        "医",
        "进",
        "进"
    ],
    [
        "阁",
        "驿",
        "蛇医",
        "相",
        "座",
        "鬼"
    ],
    [
        "进",
        "阁",
        "雷常",
        "常",
        "龙",
        "暴"
    ],
    [
        "暴",
        "池",
        "常暴",
        "白",
        "鳳",
        "驿"
    ],
    [
        "龙",
        "白",
        "白医",
        "进",
        "阁",
        "鳳"
    ],
    [
        "常",
        "进",
        "进极",
        "暴",
        "雷",
        "医"
    ],
    [
        "医",
        "鳳",
        "鬼暴",
        "鳳",
        "蛇",
        "蛇"
    ]
]
ALIASES = {
    "雷": "武曲",
    "医": "太阴",
    "暴": "廉贞",
    "鬼": "破军",
    "极": "紫微",
    "驿": "天机",
    "白": "巨门",
    "常": "太阳",
    "阁": "文昌",
    "进": "天梁",
    "蛇": "贪狼",
    "龙": "文曲",
    "池": "文曲",
    "座": "右弼"
}
# l258–291, literal received曜 names; distinct labels, no inferred modern star mapping.
YAO_ROWS = [list(x) for x in (
    "火孛木金土月水氣計羅", "孛木金土月水氣計羅火", "木金土月水氣計羅火孛",
    "金土月水氣計羅火孛木", "土月水氣計羅火孛木金", "月水氣計羅火孛木金土",
    "水氣計羅火孛木金土月", "氣計羅火孛木金土月水", "計羅火孛木金土月水氣",
    "羅火孛木金土月水氣計",
)]
YAO_LABELS = "祿暗福耗蔭貴刑印囚權"
EXPECTED = {
    "production": {
        "lu": {
            "match": 9,
            "mismatch": 0,
            "unknown": 1
        },
        "quan": {
            "match": 1,
            "mismatch": 7,
            "unknown": 2
        },
        "ke": {
            "match": 7,
            "mismatch": 3,
            "unknown": 0
        }
    },
    "fullbook": {
        "lu": {
            "match": 9,
            "mismatch": 0,
            "unknown": 1
        },
        "quan": {
            "match": 1,
            "mismatch": 7,
            "unknown": 2
        },
        "ke": {
            "match": 7,
            "mismatch": 3,
            "unknown": 0
        }
    },
    "zhongzhou": {
        "lu": {
            "match": 9,
            "mismatch": 0,
            "unknown": 1
        },
        "quan": {
            "match": 1,
            "mismatch": 7,
            "unknown": 2
        },
        "ke": {
            "match": 7,
            "mismatch": 3,
            "unknown": 0
        }
    }
}
def compare(table):
    out = {k: {v: 0 for v in ("match", "mismatch", "unknown")} for k in ("lu", "quan", "ke")}
    for stem, row in zip(STEMS, ROWS, strict=True):
        for label, names, target in (
            ("lu", list(row[2]), table[stem][0]), ("quan", [row[3]], table[stem][1]),
            ("ke", [row[0]], table[stem][2]),
        ):
            resolved = [ALIASES.get(x) for x in names]
            key = "match" if target in resolved else "unknown" if None in resolved else "mismatch"
            out[label][key] += 1
    return out
def replay():
    assert len(ROWS) == 10 and all(len(row) == 6 and len(row[2]) == 2 for row in ROWS)
    assert "鳳" not in ALIASES and "相" not in ALIASES
    production = {stem: tuple(x.target_display_name for x in ASSIGNMENTS_BY_STEM[stem]) for stem in STEMS}
    stats = {"production": compare(production), "fullbook": compare(FULLBOOK_SHIDIAN_TABLE),
             "zhongzhou": compare(ZHONGZHOU_WANGTINGZHI_TABLE)}
    assert stats == EXPECTED, stats
    base = YAO_ROWS[0]
    assert len(set(base)) == 10
    assert len(YAO_LABELS) == len(YAO_ROWS) == 10
    assert all(row == base[i:] + base[:i] for i, row in enumerate(YAO_ROWS))
    assert all(len({row[j] for row in YAO_ROWS}) == 10 for j in range(10))
    return {"status": "PASS_CONDITIONAL_RECEIVED_CROSSWALK", "comparisons": stats,
            "yao_cells": 100, "cyclic_permutation": True,
            "ke_name_row_not_aligned": True, "hua_ji_not_mapped": True,
            "ancient_glyph_authority": False, "runtime_changed": False}
if __name__ == "__main__":
    print(json.dumps(replay(), ensure_ascii=False, separators=(",", ":")))
