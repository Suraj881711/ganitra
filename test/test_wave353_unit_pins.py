"""Wave 353: unit pins completed (check-fix cycle).

Wave 350 gave length answers their plain unit beside the
area's cm², but several serving paths still dropped the
unit and several old pins still expected bare numbers:

  * sector area (tierA169 + router translation) "33"
  * cuboid / cylinder TSA (word-problem path) "376"/"748"
  * length-from-area served the WRONG power "8 cm²"
  * hypotenuse / diagonal / chord / distance bare
  * ring area generalised to "201.062 square units"

Rule pinned here: a cm/mm/km/m question gets its unit on
the answer (plain / ² / ³ by quantity); a question with
no unit stays plain, and calculus "square units" stands.
"""
from solver.router import solve_question
from solver.tierA169 import solve_tierA169


def _ans(q):
    return str(solve_question(q).get("answer", ""))


def test_length_answers_carry_plain_unit():
    assert _ans("perimeter of a square with side 5 cm") == \
        "20 cm"
    assert _ans("Find the hypotenuse of a right triangle "
                "with legs 9 cm and 12 cm.") == "15 cm"
    assert _ans("ek train 60 km ki speed se 2 ghante "
                "chalti hai kitni door gayi") == "120 km"


def test_no_unit_in_question_stays_plain():
    assert _ans("perimeter of a square with side 5") == "20"
    assert _ans("hypotenuse of right triangle with sides "
                "5 and 12") == "13"


def test_sector_area_carries_cm2_every_path():
    assert _ans("Find the area of a sector of a circle "
                "with radius 6 cm and arc length 11 cm") == \
        "33 cm²"
    assert _ans("Find the area of a sector of a circle "
                "with radius 7 cm and angle 90 degrees") == \
        "38.5 cm²"
    out = solve_tierA169(
        "Radius of a sector of a circle is 3.5 cm and "
        "length of its arc is 2.2 cm. Find the area of "
        "the sector.")
    assert out["answer"] == "77/20 cm²"


def test_surface_area_paths_carry_cm2():
    assert _ans("Find the total surface area of a cuboid "
                "with length 10 cm, breadth 8 cm and "
                "height 6 cm.") == "376 cm²"
    assert _ans("Find the total surface area of a "
                "cylinder with radius 7 cm and height "
                "10 cm.") == "748 cm²"
    assert _ans("Find the area of a ring with outer "
                "radius 10 cm and inner radius 6 cm") == \
        "201.062 cm²"


def test_inverse_answers_are_lengths_not_areas():
    assert _ans("Find the length of a rectangle with "
                "area 40 cm² and breadth 5 cm.") == "8 cm"
    assert _ans("The area of a square is 25 cm². Find "
                "its side.") == "5 cm"
    assert _ans("The volume of a cube is 125 cm³. Find "
                "its side.") == "5 cm"


def test_calculus_square_units_stand():
    assert _ans("Find the area under the curve y = x^2 "
                "from x = 0 to x = 1").endswith(
                    "square units")
