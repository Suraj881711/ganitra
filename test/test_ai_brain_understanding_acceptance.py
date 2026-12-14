"""Acceptance regressions for student-language and intent understanding."""
from brain.orchestrator import prepare_turn
from langdetect_local import detect_language_confident, normalize_hinglish_text


def test_devanagari_confusion_is_a_learning_doubt():
    assert prepare_turn("मुझे यह समझ नहीं आ रहा")[ "intent"] == "understand"
    assert prepare_turn("यह बात स्पष्ट नहीं है")[ "intent"] == "understand"


def test_devanagari_concept_requests_are_not_generic_questions():
    assert prepare_turn("भिन्न समझाओ")[ "intent"] == "learn_concept"
    assert prepare_turn("क्षेत्रफल क्या होता है?")[ "intent"] == "learn_concept"


def test_devanagari_factual_questions_are_general_information():
    assert prepare_turn("शून्य की खोज किसने की?")[ "intent"] == "general_information"
    assert prepare_turn("भारत की राजधानी कहाँ है?")[ "intent"] == "general_information"


def test_devanagari_math_command_with_numbers_is_a_solve_request():
    turn = prepare_turn("12 और 18 का जोड़ बताओ")
    assert turn["intent"] == "solve"


def test_math_payload_is_not_misclassified_as_general_information():
    assert prepare_turn("How many sides does a polygon with 7 sides have?")["intent"] == "solve"
    assert prepare_turn("What is 15% of 200?")["intent"] == "solve"

    
def test_numeric_power_and_root_questions_are_routed_to_math_solver():
    for question in (
        "What is 3 squared?",
        "Calculate 2 raised to power 5",
        "Find the square root of 144",
        "What is the cube root of 125?",
        "Find 5 factorial",
    ):
        assert prepare_turn(question)["intent"] == "solve", question


def test_roman_hinglish_spelling_variants_keep_the_same_doubt_intent():
    messages = (
        "mujhe ye samajh nahi aa raha",
        "mujhe ye samajh nhi aa raha",
        "mujhhe ye smjh nahi aa raha",
        "muje ye smjh nhi aa raha",
    )
    assert [prepare_turn(message)["intent"] for message in messages] == [
        "understand", "understand", "understand", "understand"
    ]


def test_mixed_hindi_english_concept_and_fact_are_distinguished():
    assert prepare_turn("fractions ko simple language me samjhao")["intent"] == "learn_concept"
    assert prepare_turn("Who discovered zero?").get("intent") == "general_information"
    assert prepare_turn("zero kyu important hai?")["intent"] == "understand"


def test_equivalent_math_paraphrases_keep_the_solve_intent():
    messages = (
        "15 aur 27 ka jod kitna hoga?",
        "15 aur 27 ko jodkar batao",
        "What is the sum of 15 and 27?",
    )
    assert [prepare_turn(message)["intent"] for message in messages] == [
        "solve", "solve", "solve"
    ]


def test_contextual_followup_uses_only_the_relevant_prior_turn():
    history = [{"question": "2x + 5 = 15", "answer": "x = 5"}]
    turn = prepare_turn("iska next step samjhao", history=history)
    assert turn["intent"] == "understand"
    assert turn["needs_context"] is True
    assert "2x + 5 = 15" in turn["recent_context"][0]["question"]


def test_ambiguous_followup_without_history_requests_clarification():
    turn = prepare_turn("iska next step samjhao")
    assert turn["intent"] == "clarify"
    assert turn["needs_context"] is True


def test_short_why_requires_context_instead_of_guessing():
    assert prepare_turn("why?")["intent"] == "clarify"
    assert prepare_turn(
        "why?", history=[{"question": "2 + 2", "answer": "4"}]
    )["intent"] == "understand"


def test_hinglish_normalization_preserves_math_and_english_words():
    raw = "mujhhe smjhaoo why is 2x + 5 = 15?"
    normalized = normalize_hinglish_text(raw)
    assert "mujhe" in normalized
    assert "samjhao" in normalized
    assert "why" in normalized
    assert "2x + 5 = 15" in normalized


def test_confident_language_detection_handles_mixed_hinglish_variants():
    assert detect_language_confident("mujhhe ye smjhaoo") == ("hi", True)
    assert detect_language_confident("please solve this equation") == ("en", True)
    assert detect_language_confident("x^2 - 5x + 6 = 0") == ("en", False)


def test_doubt_followups_accept_common_hinglish_spelling_variants():
    from doubt import parse_followup

    for message in (
        "samajh nahi aaya",
        "samajh nhi aaya",
        "samjh nhi aaya",
        "mujhhe ye smjh nahi aa raha",
    ):
        assert parse_followup(message) is not None, message


def test_doubt_followup_normalization_does_not_change_math_payload():
    from doubt import parse_followup

    assert parse_followup("samajh nhi aaya, step 2 samjhao")["index"] == 1


def test_bare_confusion_belongs_to_doubt_not_generic_reexplanation():
    from human_brain import parse_human_followup
    from doubt import parse_followup

    for message in ("samajh nahi aaya", "mujhe samajh nahi aaya",
                    "samajh me nahi aaya", "nahi samjha"):
        assert parse_human_followup(message) is None, message
        assert parse_followup(message) is not None, message

    assert parse_human_followup("samjhao na") == "explain"


def test_confusion_phrases_are_not_claimed_by_whole_answer_context_router():
    from context_ref import parse_context_ref

    assert parse_context_ref("samajh nahi aaya") is None
    assert parse_context_ref("mujhe samajh nahi aaya") is None
    assert parse_context_ref("समझ नहीं आया") is None
    assert parse_context_ref("samajh nahi aaya, easy me batao") is None
    assert parse_context_ref("samajh nahi aaya, ye wala") is not None
