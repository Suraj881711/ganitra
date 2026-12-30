"""Regression tests for Ganitra's deterministic, API-free intelligence."""
import external_ai
import fallback
import groups
from local_intelligence import answer_local


def test_external_ai_remains_disabled():
    assert external_ai.external_ai_enabled() is False


def test_local_square_root_handles_common_hinglish_typo():
    result = answer_local("wat is the squar root of 144")
    assert result["answer"] == "√144 = 12"
    assert result["verified"] is True


def test_local_train_speed_word_problem():
    result = answer_local("train ki speed 60 hai aur 3 ghante chali toh kitni dur gayi")
    assert result["answer"] == "180 km"
    assert result["steps"]


def test_local_father_son_age_relation_is_exact_and_verified():
    result = answer_local(
        "Ten years ago, a father was twelve times as old as his son "
        "and ten years hence, he will be twice as old as his son. "
        "Find their present ages.")
    assert result["answer"] == (
        "Father is 34 years old and son is 12 years old.")
    assert result["verified"] is True
    assert "Check:" in result["steps"][-1]


def test_local_unit_price_word_problem():
    result = answer_local("ek kilo aalu 40 rupay hai 2.5 kilo kitne ka hoga")
    assert result["answer"] == "₹100"


def test_local_purchase_balance_word_problem():
    result = answer_local("ek ladke ke paas 50 rupaye hai usne 3 chocolate 10 rupaye ki kharidi kitne bache")
    assert result["answer"] == "₹20 remain"


def test_local_percentage_balance_word_problem():
    result = answer_local("240 rupees hai 35% kharch kar diye kitne bache")
    assert result["answer"] == "156 remain"


def test_local_fraction_remaining_word_problem():
    result = answer_local("meri copy me 48 pages the 12 use ho gaye fraction me batao kitne bache")
    assert "3/4" in result["answer"]


def test_local_math_history_knowledge_without_provider(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("external AI path must not be entered")
    monkeypatch.setattr(fallback, "_verified_ai_answer", forbidden)
    result = fallback.fallback_answer("Euler kaun the?")
    assert "Swiss mathematician" in result["answer"]
    assert result["fallback_kind"] == "local_intelligence"


def test_group_name_call_uses_local_knowledge_without_provider(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("group name-call must not enter provider chain")
    monkeypatch.setattr(fallback, "_verified_ai_answer", forbidden)
    result = groups._named_answer("Ganitra, what is the capital of India?")
    assert result is not None
    assert "New Delhi" in result["answer"]


def test_local_general_school_knowledge_works_without_provider(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("external provider path must stay closed")
    monkeypatch.setattr(fallback, "_verified_ai_answer", forbidden)
    result = fallback.fallback_answer("What is the capital of India?")
    assert result["fallback_kind"] == "local_intelligence"
    assert "New Delhi" in result["answer"]


def test_local_general_knowledge_supports_hinglish_and_devanagari():
    roman = answer_local("Gravity kya hoti hai?", lang="hinglish",
                         include_general=True)
    devanagari = answer_local("गुरुत्वाकर्षण क्या है?", lang="hi",
                              include_general=True)
    assert "Gravity" in roman["answer"]
    assert "गुरुत्वाकर्षण" in devanagari["answer"]


def test_unknown_general_question_declines_instead_of_inventing():
    assert answer_local("Who won a local school contest yesterday?",
                        include_general=True) is None
