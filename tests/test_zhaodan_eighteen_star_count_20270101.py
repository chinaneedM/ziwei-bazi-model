import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate-zhaodan-eighteen-star-count-20270101.py"
SPEC = importlib.util.spec_from_file_location("zhaodan_star_count", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

def test_eighteen_stars_excluding_ziwei_are_11_zhengyao_plus_7_fuyao():
    assert len(MODULE.PALACE_STARS) == 12
    assert len(MODULE.ELEVEN_ZHENGYAO) == 11
    assert len(MODULE.FOUR_GROUP) == 4
    assert len(MODULE.ADDITIONAL) == 3
    assert len(MODULE.SEVEN_FUYAO) == 7
    assert len(MODULE.inventory()) == 18
    assert len(set(MODULE.inventory())) == 18
    assert "紫微" not in MODULE.inventory()
    assert "毛头" in MODULE.SEVEN_FUYAO  # Keep received-text spelling; 旄头 remains an open variant.

def test_total_named_inventory_has_nineteen_stars_including_ziwei():
    assert len(set(MODULE.PALACE_STARS + MODULE.FOUR_GROUP + MODULE.ADDITIONAL)) == 19
