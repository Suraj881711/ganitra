"""Conversion answers carried a DOUBLE unit.

"Convert 500 cm to m" served "5 m cm" (and corrupted the
closing step to "= 5 cm"): the conversion solver already
returns the TARGET unit, then the router's Wave-140 unit
pin appended the question's SOURCE unit on top, because
_wave140_with_unit only checked whether the source unit
was already in the answer.  Same for "5 km to miles" ->
"3.10686 miles km", "1 m2 to cm2" -> "10000 cm2 m²".

Fix: the router skips the unit pin for type="units"
results, and _wave140_with_unit leaves any answer already
ending in a length/area unit untouched.  Mensuration
answers must still gain their unit (154 cm² / 44 cm).
"""
from solver.router import solve_question


def _ans(q):
    r = solve_question(q)
    return r.get("answer"), r.get("steps") or []


def test_convert_length_no_double_unit():
    assert _ans("Convert 500 cm to m")[0] == "5 m"
    assert _ans("Convert 5 km to m")[0] == "5000 m"
    assert _ans("Convert 1000 m to km")[0] == "1 km"
    assert _ans("45 mm ko cm me badlo")[0] == "4.5 cm"
    assert _ans("Convert 250 cm to metre")[0] == "2.5 metre"


def test_convert_area_no_double_unit():
    assert _ans("Convert 1 m2 to cm2")[0] == "10000 cm2"
    assert _ans("Convert 10000 cm2 to m2")[0] == "1 m2"
    assert _ans("Convert 1 km2 to hectare")[0] == "100 hectare"


def test_convert_imperial_no_double_unit():
    assert _ans("Convert 5 km to miles")[0] == "3.10686 miles"
    assert _ans("Convert 100 cm to inches")[0] == "39.3701 inches"
    assert _ans("Convert 2 m to feet")[0] == "6.56168 feet"


def test_convert_step_not_corrupted():
    _, steps = _ans("Convert 500 cm to m")
    assert not steps[-1].endswith("5 cm")


def test_mensuration_unit_still_pinned():
    assert _ans(
        "A circle has radius 7 cm. Find its circumference."
    )[0] == "44 cm"
    assert _ans(
        "Find the area of a square of side 5 cm.")[0] == "25 cm²"
    assert _ans(
        "Find the volume of a cube of side 3 cm.")[0] == "27 cm³"
