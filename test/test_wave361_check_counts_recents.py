"""Wave 361: user-check teen fix.

1) "check the answer" bola jaye toh jaanch step dikhe
   (5x - 3 = 22, x = 5 -> Check: 5·5 - 3 = 22 ✓).
2) Progress vs Parent Report ek hi definition: Parent par
   answered bada number + asked neeche, account wala note —
   "session history" label ke neeche answered nahi.
3) Recents me ek hi sawal ek hi baar (duplicate chat entry
   nahi), More/Show less waisa hi.
"""
import os

ROOT = os.path.join(os.path.dirname(__file__), "..")


def _read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return fh.read()


def test_check_step_shown_when_asked():
    from solver.router import solve_question

    result = solve_question(
        "Solve 5x - 3 = 22 and check the answer")
    assert result["answer"] == "x = 5"
    assert result["steps"][-1] == "Check: 5·5 - 3 = 22 ✓"

    result = solve_question(
        "Solve step by step: If 3x + 7 = 25, find x and "
        "check the answer.")
    assert result["steps"][-1] == "Check: 3·6 + 7 = 25 ✓"

    result = solve_question("5x-3=22, check karo")
    assert result["steps"][-1] == "Check: 5·5 - 3 = 22 ✓"

    result = solve_question(
        "Solve x^2-5x+6=0 and check the answer")
    assert result["steps"][-1] == (
        "Check: 2^2 - 5·2 + 6 = 0 ✓; "
        "3^2 - 5·3 + 6 = 0 ✓")


def test_no_check_step_when_not_asked():
    from solver.router import solve_question

    result = solve_question("Solve 5x - 3 = 22")
    assert not any(str(step).startswith("Check")
                   for step in result["steps"])


def test_parent_report_same_definition_as_progress():
    app = _read("app.py")
    # Ek hi record: Parent answered + asked dono usi se.
    assert 'history_count = record["answered"]' in app
    assert 'asked_count = record["asked"]' in app
    template = _read("templates", "parent_report.html")
    assert "t.progress_answered_label" in template
    assert "t.progress_asked_label" in template
    assert "t.parent_account_note" in template
    i18n = _read("i18n.py")
    assert '"parent_account_note"' in i18n
    assert "same questions-asked and" in i18n


def test_recents_duplicate_question_once():
    menu = _read("templates", "_menu.html")
    assert "seenRecent" in menu
    assert "list = deduped;" in menu
    # More/Show less (Suraj 12 Dec) waisa hi rakha hai.
    assert "RECENTS_FIRST = 6" in menu
    assert '"Show less" : "More"' in menu
