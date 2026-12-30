"""Checks for the two different example years. No file is fetched or executed."""
import argparse
import hashlib
import json
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__)
EVIDENCE = HERE.with_name(HERE.stem + "-evidence.json")
DATA_SHA = "e8ca2676bc3ade543d8ba6f9f4de255b6a54c55134bbe172e474e60e34f67ee1"
TG, DZ = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"


def require(v, label):
    if not v:
        raise ValueError(label)


def gz(d):
    n = (d - date(2000, 1, 7)).days
    return TG[n % 10] + DZ[n % 12]


def minute(t):
    base = 1380 if t[:2] == "夜子" else 120 * DZ.index(t[0]) - 60 * ("初正".index(t[1]) == 0)
    frac = int(t[3:] or 0)
    require(0 <= frac < 15, t)
    return base + 15 * "初一二三".index(t[2]) + frac


def compare(rows, cal):
    require(len(rows) == 25 and rows[0][0] == rows[-1][0] == "立春", "paired year")
    require(len(set(r[0] for r in rows)) == 24, "term count")
    delta, conflict = [], []
    for n, m, d, a, t, e, b, u in rows:
        base = date(1824, 1, 1) + timedelta(days=cal[1824][m] - 1)
        for source, day, name in [("Z", d, a), ("K", e, b)]:
            expected = gz(base + timedelta(days=day-1))
            if expected != name:
                conflict.append((source, n, day, name, expected))
        delta.append(minute(u) - minute(t) + 1440 * (e-d))
    require(conflict == [("Z", "春分", 20, "庚寅", "甲寅")], conflict)
    # Z only resolves the quarter. No residual wrap or retrospective outlier correction.
    def best(ds):
        scores = {k: sum(0 <= d-k < 15 for d in ds) for k in range(-1440, 1441)}
        n = max(scores.values())
        return n, [k for k, v in scores.items() if v == n]

    misses = [(r[0], x) for r, x in zip(rows, delta) if not 42 <= x < 57]
    require(misses == [("芒种", -185), ("大暑", 104), ("秋分", -14)], misses)
    require(best(delta) == (22, [42]), best(delta))
    require(delta[3] == 46 and delta[14] == delta[18] == 42, "midnight and two exact gaps")
    print("K-Z", delta, "incompatible", misses, "day labels", conflict)
    for label, ds in [("all", delta), ("without spring equinox", delta[:3]+delta[4:]),
                      ("without White Dew", delta[:14]+delta[15:]), ("24 terms", delta[:-1]),
                      ("without two unmarked minutes", [x for i, x in enumerate(delta) if i not in (7, 12)])]:
        print(label, len(ds), best(ds))
    # 1800 record: read 字正 as 子正 only for this conditional check.
    require(1440 + minute("子正二3") - minute("夜子三6") == 42, "1800")
    require(minute("寅初初12") - minute("丑正二") == 42, "White Dew")


def calendar(path):
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == DATA_SHA, "unexpected calendar table")
    s = raw.decode()
    a = s.index("[", s.index("function ChineseToGregorian()"))
    data = json.loads(s[a:s.index("];}", a)+1])
    cal = {r[0]: r for r in data if 960 <= r[0] <= 1941}
    require(len(cal) == 982, "years")
    years = [y for y in cal if (y-4) % 60 == 20]
    matches = [y for y in years if cal[y][14] == 7]
    require(len(years) == 16 and matches == [1824], (years, matches))
    r = cal[1824]
    leap = date(1824, 1, 1) + timedelta(days=r[13]-1)
    white = leap + timedelta(days=15)
    require((r[8]-r[13], leap, white, gz(leap), gz(white)) ==
            (30, date(1824, 8, 24), date(1824, 9, 8), "辛卯", "丙午"), "leap month")
    r = cal[1941]
    first = date(1941, 1, 1) + timedelta(days=r[1]-1)
    require(r[2]-r[1] == 30 and [gz(first+timedelta(days=i)) for i in (0, 1, 10, 20)]
            == ["乙亥", "丙子", "乙酉", "乙未"], "P and S")
    print("jiashen", years, matches, leap, white, gz(white), "xinsi", first)
    return cal


def tong():
    same, cases = 0, []
    for y in range(10):
        for k in range(12):
            m = (2*y + 2 + k) % 10
            # Mao is one step from Yin. Test the index, not the origin of Mao.
            annual, monthly = (2*y+3) % 10, (2*m+3) % 10
            same += annual == monthly
            if k == 10 and m == 0:
                cases.append(TG[y]+TG[annual]+TG[monthly])
    require(same == 24 and cases == ["戊乙丁", "癸乙丁"], (same, cases))
    print("tong", same, 120-same, cases)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("table", type=Path)
    p.add_argument("--pdf-dir", type=Path, help="optional files named by id, e.g. X7.pdf")
    p.add_argument("--modern", action="store_true", help="optional pyswisseph 2.10.3.2")
    args = p.parse_args()
    obj = json.loads(EVIDENCE.read_bytes())
    sources = obj["sources"]
    require(len(sources) == len(set(x["sha256"] for x in sources)) == 16, "PDF count")
    if args.pdf_dir:
        for s in sources:
            data = (args.pdf_dir / (s["id"]+".pdf")).read_bytes()
            require(len(data) == s["bytes"] and hashlib.sha256(data).hexdigest() == s["sha256"], s["id"])
        print("PDF digests", len(sources))
    compare(obj["calendar_1824"]["rows"], calendar(args.table))
    tong()
    if args.modern:
        import swisseph as swe
        t = swe.solcross_ut(165, swe.julday(1824, 9, 1, 0), swe.FLG_MOSEPH)
        require(abs(t-2387512.2491556) < 1e-6, "model change")
        for lng in [116.4, 126.9]:
            print(lng, "mean", swe.revjul(t+lng/360), "apparent", swe.revjul(t+lng/360+swe.time_equ(t)))


if __name__ == "__main__":
    main()
