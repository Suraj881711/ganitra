"""Adaptive teaching intelligence regression tests."""
import teaching_intelligence as ti
import gemini_fallback


def test_class_3_uses_concrete_objects_and_tiny_steps():
    text = ti.class_instruction(3)
    assert "Class 3" in text
    assert "toffees" in text
    assert "one tiny step" in text


def test_class_12_uses_rigorous_reasoning_without_baby_language():
    text = ti.class_instruction(12)
    assert "Class 12" in text
    assert "mathematically precise" in text
    assert "Do not oversimplify" in text


def test_invalid_or_missing_class_has_no_grade_assumption():
    for value in (None, "", "unknown", 0, 13, -1):
        assert ti.class_instruction(value) == ""


def test_calculation_and_conceptual_mistakes_are_not_conflated():
    assert ti.classify_mistake("2 + 3 = 6", "2 + 3 = 5") == "calculation"
    assert ti.classify_mistake("I used the wrong formula") == "conceptual"
    assert ti.classify_mistake("I am stuck") == "unknown"


def test_targeted_step_and_nonrepetition_guidance():
    text = ti.teaching_instruction(
        7, "ye step 2 samjhao", previous_explanations=["first explanation"])
    assert "FIRST step that goes wrong" in text
    assert "focus on that step" in text
    assert "different representation or analogy" in text


def test_all_provider_legs_share_adaptive_teaching_prompt():
    # Groq and OpenRouter both import the shared Gemini prompt builder.
    prompt = gemini_fallback._build_prompt(
        "2 + 3", student_class=3)
    assert "TEACHING MODE" in prompt
    assert "toffees" in prompt
    senior = gemini_fallback._build_prompt(
        "differentiate x^2", student_class=12)
    assert "mathematically precise" in senior
