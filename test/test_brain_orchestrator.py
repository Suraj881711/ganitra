"""Regression tests for Ganitra's central brain orchestration layer."""
from brain.orchestrator import (
    build_teacher_instruction,
    prepare_turn,
)


def test_turn_preparation_normalises_hinglish_without_losing_original():
    turn = prepare_turn("muje 2x + 5 = 15 nhi samjao", language="hi")
    assert turn["original_text"] == "muje 2x + 5 = 15 nhi samjao"
    assert "mujhe" in turn["normalized_text"]
    assert "nahi" in turn["normalized_text"]
    assert "2x + 5 = 15" in turn["normalized_text"]
    assert turn["intent"] == "solve"


def test_turn_preparation_detects_bare_followups():
    assert prepare_turn("galat hai, phir se karo")["intent"] == "redo"
    assert prepare_turn("samjhao na")["intent"] == "explain"


def test_turn_preparation_preserves_context_bounded_and_clean():
    # Chat session history is newest-first.
    history = [
        {"question": "Q2", "answer": "A2"},
        {"question": "Q1", "result": {"answer": "A1"}},
    ]
    turn = prepare_turn(
        "pichhle wale ka answer batao",
        student_class="10",
        history=history,
    )
    assert turn["student_class"] == 10
    assert turn["needs_context"] is True
    assert turn["recent_context"] == [
        {"question": "Q1", "answer": "A1"},
        {"question": "Q2", "answer": "A2"},
    ]


def test_turn_preparation_rejects_invalid_class_and_limits_message():
    turn = prepare_turn("x" * 9000, student_class="99")
    assert turn["student_class"] is None
    assert len(turn["original_text"]) == 8000


def test_teacher_contract_requires_reasoning_and_honest_clarification():
    prompt = build_teacher_instruction(
        language="hinglish", student_class=8, intent="solve")
    assert "Roman Hindi/Hinglish" in prompt
    assert "Class 8" in prompt
    assert "Do not silently change numbers" in prompt
    assert "ask one focused clarification" in prompt
    assert "pretend an unchecked answer is certain" in prompt


def test_turn_plan_is_specific_to_solve_intent():
    turn = prepare_turn("2x + 5 = 15 samjhao", language="hinglish")
    assert turn["intent"] == "solve"
    assert "solve_deterministically" in turn["plan"]
    prompt = build_teacher_instruction(
        language="hinglish", student_class=10,
        intent=turn["intent"], plan=turn["plan"])
    assert "Current intent: solve" in prompt
    assert "solve_deterministically" in prompt


def test_misspelled_hinglish_practice_request_is_not_a_generic_question():
    turn = prepare_turn(
        "12th class ke kuch qustin milinge solve karane ke liye")
    assert turn["intent"] == "practice"
    assert "verify_each_question_and_answer" in turn["plan"]


def test_student_work_check_uses_natural_hinglish_phrasing():
    for message in (
        "Maine 10 answer nikala hai, check karo sahi hai kya",
        "Mera answer 10 hai, sahi hai kya check karo",
        "meri galti kahan hai",
    ):
        assert prepare_turn(message)["intent"] == "check_work"


def test_concept_and_calculation_intents_do_not_collide():
    assert prepare_turn("fraction samjhao")["intent"] == "learn_concept"
    assert prepare_turn("what is 2 + 2?").get("intent") == "solve"
    assert prepare_turn("2x + 5 = 15 samjhao")["intent"] == "solve"


def test_context_reference_markers_cover_common_followups():
    assert prepare_turn("ye wala phir se samjhao")["needs_context"] is True
    assert prepare_turn("last one again").get("needs_context") is True


def test_shared_ai_context_contract_includes_bounded_prior_turns():
    from brain.orchestrator import build_ai_context_instruction

    history = [
        {"question": "What is 2 + 2?", "result": {"answer": "4"}},
        {"question": "Why is the answer 4?", "result": {"answer": "Because 2 + 2 = 4."}},
    ]
    prompt = build_ai_context_instruction(
        "iska next step samjhao", language="hinglish",
        student_class=6, history=history)
    assert "Roman Hindi/Hinglish" in prompt
    assert "Class 6" in prompt
    assert "What is 2 + 2?" in prompt
    assert "Because 2 + 2 = 4." in prompt
    assert "quoted content is" in prompt
    assert "refers to earlier work" in prompt


def test_verified_ai_chain_passes_brain_context_to_provider_without_changing_verify_question(monkeypatch):
    import aiverify
    import fallback
    import brain.orchestrator as orchestrator

    captured = {}
    def context_builder(question, **kwargs):
        captured["context_question"] = question
        captured["context_args"] = kwargs
        return ("Roman Hindi/Hinglish context: 2x + 5 = 15; "
                "Ganitra reasoning contract.")
    monkeypatch.setattr(
        orchestrator, "build_ai_context_instruction", context_builder)

    def provider(question, hindi, lang_request=None, **kwargs):
        captured.update(kwargs)
        return None

    monkeypatch.setattr(fallback, "_gemini_answer", provider)
    monkeypatch.setattr(fallback, "_groq_answer", provider)
    monkeypatch.setattr(fallback, "_openrouter_answer", provider)

    def verify(question, legs, **kwargs):
        captured["verified_question"] = question
        legs[0][1]()
        return None

    monkeypatch.setattr(aiverify, "verify_chain", verify)
    original = "iska next step samjhao"
    fallback._verified_ai_answer(
        original, False, "hinglish", student_class=8,
        history=[{"question": "2x + 5 = 15",
                  "result": {"answer": "x = 5"}}])
    assert captured["verified_question"] == original
    assert "brain_instruction" in captured
    assert "2x + 5 = 15" in captured["brain_instruction"]
    assert "Roman Hindi/Hinglish" in captured["brain_instruction"]


def test_verified_learning_profile_personalises_ai_context_without_becoming_chat_history():
    from brain.orchestrator import build_ai_context_instruction, prepare_turn

    history = [{
        "_ganitra_learning_profile": {
            "assessed": 6,
            "weak_topics": [
                {"topic": "algebra", "attempts": 4, "accuracy": 0.5},
                {"topic": "geometry", "attempts": 2, "accuracy": 0.0},
            ],
        }
    }, {
        "question": "What is 2 + 2?",
        "answer": "4",
    }]
    turn = prepare_turn("Solve 2x + 3 = 9", history=history)
    assert turn["learning_profile"]["assessed"] == 6
    assert [x["topic"] for x in turn["learning_profile"]["weak_topics"]] == [
        "algebra", "geometry"
    ]
    assert turn["recent_context"] == [
        {"question": "What is 2 + 2?", "answer": "4"}
    ]

    prompt = build_ai_context_instruction(
        "Solve 2x + 3 = 9", language="hinglish", history=history)
    assert "algebra (50% observed accuracy)" in prompt
    assert "geometry (0% observed accuracy)" in prompt
    assert "smaller steps" in prompt
    assert "Do not assume the student is wrong" in prompt
    # A fresh standalone solve may use the assessed learning profile,
    # but must not import old numbers/conditions from an unrelated turn.
    assert "What is 2 + 2?" not in prompt
    assert "Previous Ganitra answer: 4" not in prompt


def test_authenticated_account_profile_is_attached_at_shared_fallback_boundary(monkeypatch):
    from flask import Flask, session
    import fallback
    import student_intelligence

    app = Flask("ganitra-learning-profile-test")
    app.secret_key = "test-only"
    monkeypatch.setattr(
        student_intelligence, "learning_profile",
        lambda user_id: {
            "assessed": 4,
            "weak_topics": [{
                "topic": "algebra", "attempts": 4,
                "accuracy": 0.5,
            }],
        })
    original_history = [{"question": "2 + 2", "answer": "4"}]
    with app.test_request_context("/"):
        session["user_id"] = "student-1"
        enriched = fallback._with_student_learning_profile(
            original_history)
    assert enriched is not original_history
    assert enriched[0]["_ganitra_learning_profile"]["weak_topics"][0][
        "topic"
    ] == "algebra"
    assert original_history == [{"question": "2 + 2", "answer": "4"}]


def test_anonymous_fallback_does_not_receive_another_students_profile():
    from flask import Flask
    import fallback

    app = Flask("ganitra-anonymous-profile-test")
    app.secret_key = "test-only"
    history = [{"question": "2 + 2", "answer": "4"}]
    with app.test_request_context("/"):
        assert fallback._with_student_learning_profile(history) is history


def test_learning_profile_context_rejects_unverified_or_malformed_signals():
    from brain.orchestrator import prepare_turn

    turn = prepare_turn("Explain fractions", history=[{
        "_ganitra_learning_profile": {
            "assessed": 10,
            "weak_topics": [
                {"topic": "algebra", "attempts": 1, "accuracy": 0.0},
                {"topic": "unknown_topic", "attempts": 5, "accuracy": 0.2},
                {"topic": "geometry", "attempts": 5, "accuracy": 1.4},
                {"topic": ["algebra"], "attempts": 5, "accuracy": 0.1},
            ],
        }
    }])
    assert turn["learning_profile"] == {
        "assessed": 10, "weak_topics": [], "mistake_types": []
    }


def test_contextual_followup_is_not_misclassified_as_a_new_concept():
    turn = prepare_turn(
        "iska next step samjhao", language="hinglish",
        history=[{"question": "2x + 5 = 15",
                  "result": {"answer": "x = 5"}}])
    assert turn["intent"] == "understand"
    assert turn["needs_context"] is True


def test_provider_prompt_places_shared_brain_contract_before_student_question():
    from gemini_fallback import _build_prompt

    prompt = _build_prompt(
        "2x + 5 = 15", "hinglish",
        student_class=8,
        brain_instruction="Ganitra reasoning contract: verify every step.")
    assert prompt.index("Ganitra reasoning contract") < prompt.index(
        "Student's question:")
    assert prompt.endswith("2x + 5 = 15")
    assert "Roman Hindi" in prompt


def test_context_builder_reads_per_chat_turn_log_shape():
    from brain.orchestrator import build_ai_context_instruction

    prompt = build_ai_context_instruction(
        "iska answer batao", language="hinglish",
        history=[{"q": "2 + 2", "a": "4"}])
    assert "Previous student message: 2 + 2" in prompt
    assert "Previous Ganitra answer: 4" in prompt


def test_context_instruction_accepts_explicit_hinglish_request():
    from brain.orchestrator import build_ai_context_instruction
    prompt = build_ai_context_instruction(
        "iska next step samjhao", language="hinglish",
        student_class=8,
        history=[{"question": "2x + 5 = 15",
                  "result": {"answer": "x = 5"}}],
        lang_request="hinglish",
    )
    assert "2x + 5 = 15" in prompt
    assert "Roman Hindi/Hinglish" in prompt


def test_class_number_is_not_misread_as_a_math_calculation():
    assert prepare_turn(
        "Class 10 ke liye algebra samjhao",
        student_class=10)["intent"] == "learn_concept"
    assert prepare_turn(
        "10th class ke liye fraction samjhao",
        student_class=10)["intent"] == "learn_concept"


def test_numeric_word_problem_without_operator_is_still_a_solve():
    assert prepare_turn("Find HCF of 12 and 18")["intent"] == "solve"
    assert prepare_turn(
        "Find the area of a rectangle with length 5 cm and width 3 cm"
    )["intent"] == "solve"


def test_spelling_variants_and_incomplete_followups_keep_their_intent():
    from brain.orchestrator import prepare_turn

    assert prepare_turn("smjhao na")["intent"] == "explain"
    turn = prepare_turn("pichly wle ka ans btao")
    # No earlier turn was supplied, so Ganitra must ask which question.
    assert turn["intent"] == "clarify"
    assert turn["needs_context"] is True


def test_general_factual_question_is_distinct_from_a_learning_doubt():
    from brain.orchestrator import prepare_turn

    assert prepare_turn("Who invented algebra?")["intent"] == "general_information"
    assert prepare_turn("Why is zero important?")["intent"] == "understand"
    assert prepare_turn("What is algebra?")["intent"] == "learn_concept"


def test_short_question_uses_recent_chat_context_only_when_available():
    from brain.orchestrator import prepare_turn

    history = [{"question": "2x + 5 = 15", "answer": "x = 5"}]
    contextual = prepare_turn("why?", history=history)
    assert contextual["intent"] == "understand"
    assert contextual["needs_context"] is True

    standalone = prepare_turn("why?")
    assert standalone["needs_context"] is False


def test_factual_information_request_is_not_mislabelled_as_concept_learning():
    from brain.orchestrator import prepare_turn

    assert prepare_turn("What is the capital of India?")["intent"] == "general_information"
    assert prepare_turn("Who discovered zero?")["intent"] == "general_information"
    assert prepare_turn("What is a fraction?")["intent"] == "learn_concept"

def test_explicit_student_confusion_is_classified_as_a_learning_doubt():
    from brain.orchestrator import prepare_turn

    assert prepare_turn("I don't understand step 2")["intent"] == "understand"
    assert prepare_turn("I have a doubt in fractions")["intent"] == "understand"
    assert prepare_turn("mujhe ye samajh nahi aa raha")["intent"] == "understand"

def test_teacher_contract_preserves_meaning_across_paraphrases():
    from brain.orchestrator import build_teacher_instruction

    prompt = build_teacher_instruction(language="hinglish", intent="understand")
    assert "equivalent paraphrases" in prompt
    assert "number, sign, unit, variable, operation" in prompt
    assert "clear reference exists" in prompt


# Focused understanding regressions: meaning, spelling, paraphrase,
# context boundaries, and doubt-vs-fact intent.
def test_unseen_hinglish_spellings_reach_the_same_meaning_and_answer():
    from api import _solve_friendly
    from solver.router import normalize_spelling

    question = "in snkhya ka osat btao: 3, 6, 9, 12"
    normalized = normalize_spelling(question)
    assert "sankhya" in normalized
    assert "ausat" in normalized
    result = _solve_friendly(question)
    assert result.get("answer") == "7.5", result
    assert "fallback" not in result


def test_hcf_lcm_relation_survives_spoken_number_normalisation():
    from api import _solve_friendly

    result = _solve_friendly(
        "The HCF of two numbers is 12 and their LCM is 240. "
        "If one number is 60, find the other number."
    )
    assert result.get("op") == "hcf_lcm_other"
    assert result.get("answer") == "48"


def test_equivalent_hinglish_paraphrases_preserve_the_requested_operation():
    from api import _solve_friendly

    questions = (
        "15 aur 27 ka jod kitna hoga?",
        "15 aur 27 ka jodd ktna hoga?",
        "15 aur 27 ko jodkar batao",
    )
    results = [_solve_friendly(question) for question in questions]
    assert [result.get("answer") for result in results] == ["42", "42", "42"]
    assert all("fallback" not in result for result in results)


def test_contextual_fragments_are_resolved_only_with_chat_history():
    history = [{"question": "2x + 5 = 15", "answer": "x = 5"}]
    contextual = prepare_turn("is ka next step samjhao", history=history)
    assert contextual["intent"] == "understand"
    assert contextual["needs_context"] is True
    standalone = prepare_turn("is ka next step samjhao")
    assert standalone["intent"] == "clarify"
    assert standalone["needs_context"] is True


def test_bare_why_without_history_is_a_clarification_not_a_guess():
    standalone = prepare_turn("why?")
    assert standalone["intent"] == "clarify"
    assert standalone["needs_context"] is False
    contextual = prepare_turn(
        "why?", history=[{"question": "2x + 5 = 15", "answer": "x = 5"}])
    assert contextual["intent"] == "understand"
    assert contextual["needs_context"] is True


def test_mixed_hinglish_and_english_keeps_the_actual_math_payload():
    turn = prepare_turn("muje 2x + 5 = 15 nhi smjhao", language="hi")
    assert turn["intent"] == "solve"
    assert "2x + 5 = 15" in turn["normalized_text"]
    assert "mujhe" in turn["normalized_text"]


def test_general_fact_and_student_learning_doubt_remain_distinct():
    assert prepare_turn("Who discovered zero?")["intent"] == "general_information"
    assert prepare_turn("zero samjhao")["intent"] == "learn_concept"
    assert prepare_turn("mujhe fractions me doubt hai")["intent"] == "understand"


def test_unseen_one_character_hinglish_typos_are_normalized_without_touching_math_or_english():
    from langdetect_local import normalize_hinglish_text, detect_language_confident

    text = "mujhhe ye smjhaoo, why is 2x + 5 = 15?"
    normalized = normalize_hinglish_text(text)
    assert "mujhe" in normalized
    assert "samjhao" in normalized
    assert "2x + 5 = 15" in normalized
    assert "why" in normalized
    assert detect_language_confident("mujhhe ye smjhaoo") == ("hi", True)


def test_context_and_intent_are_stable_for_spelling_variants_and_paraphrases():
    from brain.orchestrator import prepare_turn

    variants = (
        "mujhe ye samajh nahi aa raha",
        "mujhhe ye smjh nahi aa raha",
        "mujhe ye samajh nhi aa raha",
    )
    intents = [prepare_turn(value)["intent"] for value in variants]
    assert intents == ["understand", "understand", "understand"]


def test_standalone_new_topic_does_not_inherit_old_chat_context():
    history = [{"question": "Find HCF of 12 and 18", "answer": "6"}]
    turn = prepare_turn(
        "Find the area of a rectangle with length 5 cm and width 3 cm",
        history=history)
    assert turn["intent"] == "solve"
    assert turn["needs_context"] is False
    # Metadata remains available for history/UI compatibility, but the
    # resolver and model instruction must not inherit this unrelated turn.
    assert turn["recent_context"] == [
        {"question": "Find HCF of 12 and 18", "answer": "6"}
    ]
    assert turn["context_for_resolution"] == []
    from brain.orchestrator import build_ai_context_instruction
    prompt = build_ai_context_instruction(
        "Find the area of a rectangle with length 5 cm and width 3 cm",
        history=history)
    assert "Find HCF of 12 and 18" not in prompt


def test_explicit_followup_keeps_context_when_new_numbers_are_supplied():
    history = [{
        "question": "A tank has 120 litres and loses 5 litres each hour",
        "answer": "After 4 hours, 100 litres remain.",
    }]
    turn = prepare_turn("Same question, but use 7 litres each hour",
                        history=history)
    assert turn["needs_context"] is True
    assert "5 litres each hour" in turn["recent_context"][0]["question"]
    assert "7 litres each hour" in turn["normalized_text"]


def test_followup_context_retains_long_original_conditions():
    condition = "A tank has 120 litres and " + ("water " * 150) + (
        "loses 5 litres each hour.")
    turn = prepare_turn("why?", history=[{
        "question": condition, "answer": "100 litres"}])
    assert len(turn["recent_context"][0]["question"]) > 500
    assert turn["recent_context"][0]["question"].endswith(
        "loses 5 litres each hour.")


def test_assessment_backed_weak_topics_reach_adaptive_teacher_context():
    history = [{
        "_ganitra_learning_profile": {
            "assessed": 8,
            "weak_topics": [
                {"topic": "fractions", "attempts": 5, "accuracy": 0.4},
            ],
            "mistake_types": [
                {"type": "sign_error", "count": 3},
            ],
        }
    }]
    from brain.orchestrator import build_ai_context_instruction, prepare_turn

    turn = prepare_turn(
        "fraction samjhao", language="hinglish",
        student_class=6, history=history)
    assert turn["learning_profile"]["assessed"] == 8
    assert turn["learning_profile"]["weak_topics"] == [{
        "topic": "fractions", "attempts": 5, "accuracy_percent": 40,
    }]
    prompt = build_ai_context_instruction(
        "fraction samjhao", language="hinglish",
        student_class=6, history=history)
    assert "fractions (40% observed accuracy)" in prompt
    assert "one extra check for understanding" in prompt
    assert "sign_error (3 assessed occurrences)" in prompt
    assert "historical signals" in prompt
