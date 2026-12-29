"""只枚举手读的宫位，非任何一张安星表的实现。运行可附公开影像目录（R002.jpg、H022.jpg、L008.jpg 等）。"""
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().with_suffix("")
ROWS = {  # 星名与所在格，化名固定次序为禄权科忌
    "045": ("巨日曲昌", "辰子子寅", "辰子子寅"),
    "059": ("巨日曲昌", "戌巳卯亥", "戌巳卯亥"),
    "042": ("破巨陰貪", "戌卯丑寅", "戌卯丑寅"),
    "010+011": ("破巨陰貪", "午亥酉戌", "午亥酉戌"),
    "016+017": ("破巨陰貪", "亥辰寅卯", "亥辰寅卯"),
}


def fits(key, slots=(0, 1, 2, 3)):
    names, places, marks = ROWS[key]
    pos = dict(zip(names, places))
    return {"".join(row) for row in permutations(names)
            if all(pos[row[j]] == marks[j] for j in slots)}


def check():
    for key in ROWS:
        assert len(set(ROWS[key][0])) == 4
        print(key, sorted(fits(key)))
    assert fits("045") == {"巨日曲昌", "巨曲日昌"}
    assert fits("059") == {"巨日曲昌"}
    assert all("巨日昌曲" not in fits(k, (2, 3)) for k in ("045", "059"))
    for key in ("042", "010+011", "016+017"):
        assert fits(key) == {"破巨陰貪"}
        assert fits(key, (0, 1)) == {"破巨陰貪", "破巨貪陰"}
        assert "巨破陰貪" not in fits(key, (0, 1))
    # 庚只比较四组既有假设。静态纸面位置取自前次比较，不补出残损标记。
    cases = {"酉": dict(zip("同相陰府", "辰亥申未")),
             "亥": dict(zip("同相陰府", "午酉午巳"))}
    def compatible(z, ke, ji=None):
        pos = cases[z]
        return {pair for pair in ("同相", "陰同", "府同", "同陰")
                if pos[pair[0]] == ke and (ji is None or pos[pair[1]] == ji)}
    assert compatible("酉", "辰") == {"同相", "同陰"}
    assert compatible("酉", "辰", "亥") == {"同相"}
    assert compatible("酉", "辰", "申") == {"同陰"}
    assert compatible("亥", "午") == {"同相", "陰同", "同陰"}
    assert not compatible("亥", "午", "申")
    assert compatible("亥", "午", "酉") == {"同相"}
    assert compatible("亥", "午", "午") == {"陰同", "同陰"}
    # 只问固定列交换能否同时调成两组相容顺序，允许辛卯权科同格。
    def reorder(s, ix):
        return "".join(s[i] for i in ix)
    def indices(s, allowed):
        return {ix for ix in permutations(range(4)) if reorder(s, ix) in allowed}
    xin = indices("巨日昌曲", fits("045") & fits("059"))
    gui = indices("巨破陰貪", fits("042"))
    assert xin == {(0, 1, 3, 2)} and gui == {(1, 0, 2, 3)}
    assert not (xin & gui)
    assert not (indices("巨日昌曲", fits("045")) &
                indices("巨破陰貪", fits("042", (0, 1))))
    print("common permutation", len(xin & gui))


def evidence(folder):
    manifest = json.loads(Path(str(ROOT) + "-evidence.json").read_text(encoding="utf-8"))
    files = manifest["files"]
    assert len(files) == len({f["sha256"] for f in files}) == 14
    if folder:
        for f in files:
            work, number, _ = f["witness"].split("-")
            prefix = {"R.293": "R", "TN208": "H", "TN213": "L"}[work]
            data = (Path(folder) / (prefix + number + ".jpg")).read_bytes()
            assert len(data) == f["bytes"] and sha256(data).hexdigest() == f["sha256"]
        print("verified images", len(files))


if __name__ == "__main__":
    check()
    evidence(sys.argv[1] if len(sys.argv) == 2 else None)
