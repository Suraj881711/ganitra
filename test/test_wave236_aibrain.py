"""Wave 236 AI-first front door (ai_brain built by Groq,
reviewed by ChatGPT): practice intent, Q-ref follow-up,
paper extraction, banned phrases, cleanup."""
import ai_brain as b


def test_practice_request_hinglish():
    assert b.is_practice_request(
        "12th class ke kuch qustin milinge solve karane ke liye")
    assert b.is_practice_request("class 10 ke questions chahiye")
    assert not b.is_practice_request("Solve x^2-5x+6=0")


def test_extract_qref():
    assert b.extract_qref("Q22 solve kar toh") == 22
    assert b.extract_qref("22 wala sawal") == 22
    assert b.extract_qref("hello") is None


def test_find_question_inline_and_multiline():
    paper = ("Q21. First. OR alt. Q22. A statue 2m tall. "
             "Find height. (4 marks) Q23. Survey.")
    assert b.find_question_in_paper(paper, 22) == \
        "A statue 2m tall. Find height. (4 marks)"
    paper2 = "Q1. One.\nQ2. Two\nlines here.\nQ3. Three."
    assert "Two" in b.find_question_in_paper(paper2, 2)


def test_clean_answer_text():
    out = b.clean_answer_text("atan (y) = x ↩\n\n\n\nnext")
    assert "tan⁻¹y" in out and "↩" not in out


def test_brain_answer_never_raises_without_legs():
    assert b.brain_answer("12th class ke kuch qustin milinge") is None \
        or isinstance(b.brain_answer("test"), (dict, type(None)))
