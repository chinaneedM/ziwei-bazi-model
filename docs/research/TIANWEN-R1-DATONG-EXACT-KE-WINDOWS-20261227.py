"""Read-only research replay for 12OW/12OX. Standard library, no network.

Run from the repository root, or place this script in docs/research and run
from anywhere. --rows includes the evidence behind the short JSON summary.
The rational windows model the modern comparison's 落地算法. Neither the
webpage's unknown internal values nor any natal rule is reconstructed.
"""
import argparse
import importlib.util
import json
import re
import sys
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

ENGINE = "scripts/research_ming_datong_d1_precision_profile_sensitivity_r1.py"
FIXTURE = "docs/research/MING-DATONG-D1-56-CONJUNCTION-VALIDATION-R1.json"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
DAYS = ["甲乙丙丁戊己庚辛壬癸"[n % 10] + BRANCHES[n % 12] for n in range(60)]


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def load_engine(root):
    # Fixed research inputs. Permit Git's native CRLF checkout on Windows.
    for path, digest in [
        (ENGINE, "4a45eb3831547a95093b724274d3996a301f89c9df8d9f2ffb8d42d1e3b8bc1e"),
        (FIXTURE, "6275489d4c191e1239037c7016581bfade638fb53240fa57eb645a65d97ef8c7"),
        ("docs/research/MING-DATONG-1569-YINGSUO-FULL-NUMERIC-RECONSTRUCTION-R1.json",
         "179e614a8d9e5dfec62c8fa7838779abef7f7b93e2f09af3c3d76a6575118f50"),
        ("docs/research/MING-DATONG-1569-CHIJI-FULL-NUMERIC-RECONSTRUCTION-R1.json",
         "f5ab7684f9236b9c1834451ad387442655701b86a9f8903b4b294cad84654890"),
        ("docs/research/MING-DATONG-1578-D1-SOURCE-REPLAY-R1.json",
         "d889f42442dc44ac6343121af643c98a54c23e7469a4c617f888489a53dc8c7a"),
    ]:
        raw = (root / path).read_bytes().replace(b"\r\n", b"\n")
        require(sha256(raw).hexdigest() == digest, f"Review changed input: {path}")
    spec = importlib.util.spec_from_file_location("datong_12ox", root / ENGINE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def clock_window(label):
    """[lo, hi), in days from 甲子, reconstructed from the printed label only."""
    match = re.fullmatch(r"(..)(夜?)([子丑寅卯辰巳午未申酉戌亥])([初正])([初一二三四?])刻", label)
    require(match, f"unreadable label: {label}")
    gz, night, z, half, ke = match.groups()
    require(bool(night) == (z + half == "子初"), f"ambiguous midnight: {label}")
    hour = (2 * BRANCHES.index(z) - int(half == "初")) % 24
    start = DAYS.index(gz) + F(hour, 24)
    end = start + F(1, 24)
    if ke == "?":  # Two damaged 1604 labels only specify the half-shichen.
        return start, end
    lo = start + F("初一二三四".index(ke), 100)
    return lo, min(end, lo + F(1, 100))


def overlap(lo, hi, a, b):
    """Locate a hypothetical closed uncertainty interval [a,b] in [lo,hi)."""
    if b < lo or a >= hi:
        return "outside"
    return "inside" if lo <= a and b < hi else "edge"


def run(root, include_rows):
    engine = load_engine(root)
    ctx = engine._load(root)
    rows = ctx["fixture"]["rows"]
    require(len(rows) == 56 and len(engine.PROFILES) == 4, "unexpected corpus")
    require(clock_window("癸亥夜子初四刻") == (60 - F(1, 600), 60), "rollover")
    require(clock_window("甲子子正初刻") == (0, F(1, 100)), "zero")
    require(clock_window("辛亥寅正?刻") == (47 + F(4, 24), 47 + F(5, 24)), "damage")
    require(overlap(0, 1, 1, 1) == "outside" and overlap(0, 1, 0, 0) == "inside", "endpoints")

    # The web table (L68–128) was checked against all 56 fixture rows.
    # Its D columns have 3 decimal places except 1639 month 4 (4 places).
    # JSON numbers can lose trailing zeroes. Do not infer width from str(float).
    ordinal, profiles, old_counts, points = Counter(), Counter(), Counter(), Counter()
    nearest = {key: Counter() for key in ("d1", "d2")}
    margins, records, edge, missed = [], [], [], []
    for row in rows:
        year, month = row["year"], row["month"]
        ordinal[year] += 1  # includes intercalary months in the ordered fixture
        label = row["almanac_display"].split()[0]
        lo, hi = clock_window(label)
        lower, upper = (F(str(row[k + "_day_index"])) for k in ("lower", "upper"))
        digits = 4 if (year, month) == (1639, "四") else 3
        radius = F(1, 2 * 10**digits)
        record = dict(year=year, month=month, label=label, lo=str(lo), hi=str(hi))
        for key in ("d1", "d2"):
            value = Decimal(str(row[key + "_day_index"]))
            x = F(value)
            old_counts[key] += lower <= x <= upper
            points[key] += lo <= x < hi
            status = overlap(lo, hi, x - radius, x + radius)
            nearest[key][status] += 1
            record[key] = dict(printed=f"{value:.{digits}f}", point_inside=lo <= x < hi,
                               if_rounded_to_nearest=status)
            if key == "d1" and status == "edge":
                edge.append([year, month])
            if key == "d1" and not lo <= x < hi:
                missed.append([year, month])

        values = {}
        for p in engine.PROFILES:
            v = engine.conjunction_for_sequence(ctx, year, ordinal[year], p)["day_index"]
            values[p] = str(v)
            profiles[p] += lo <= F(v) < hi
            margins.append((min(F(v) - lo, hi - F(v)) * 86400, year, month, p))
        record["D1_12OX"] = values
        records.append(record)

    require(old_counts == {"d1": 56, "d2": 8}, old_counts)
    require(points == {"d1": 54, "d2": 8}, points)
    require(nearest == {"d1": {"inside": 52, "edge": 4},
                        "d2": {"inside": 8, "outside": 48}}, nearest)
    require(missed == [[1532, "九"], [1616, "四"]], missed)
    require(edge == [[1531, "五"], [1532, "九"], [1604, "正"], [1616, "四"]], edge)
    require(all(profiles[p] == 56 for p in engine.PROFILES), profiles)
    margin, year, month, _ = min(margins)
    require((margin, year, month) == (F("11.7216"), 1616, "十一"), "exact edge margin")
    result = dict(rows_checked=len(rows), published_decimal_window_matches=old_counts,
                  exact_window_printed_points=points, d1_printed_point_outside=missed,
                  if_rounded_to_nearest=nearest, d1_straddling=edge,
                  exact_window_12OX_replay=profiles,
                  min_margin_12OX=dict(year=year, month=month,
                                      seconds=str(Decimal(margin.numerator) / margin.denominator)))
    if include_rows:
        result["rows"] = records
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    sys.dont_write_bytecode = True
    base = Path(__file__).resolve().parents[2]
    if not (base / ENGINE).is_file():
        base = Path.cwd()
    with localcontext():
        print(json.dumps(run(base, args.rows), ensure_ascii=False, indent=2))
