"""Shared pytest fixtures.

Legacy provider-adapter tests are transport-contract tests, not production
runtime tests. They may opt into the dormant adapter gate only inside the
listed test modules; every default transport is replaced with a hard failure,
so even these tests can never make a real network request. The dedicated
API-free tests remain outside this allowlist and assert the production flag
stays false.
"""
import importlib
from pathlib import Path

import pytest


_PROVIDER_MOCK_MODULES = {
    "test_wave37_gemini.py", "test_wave41_ai_fallback.py",
    "test_wave107.py", "test_wave108.py", "test_wave111.py",
    "test_wave117.py", "test_wave119.py", "test_wave131.py",
    "test_wave133.py", "test_wave134.py", "test_wave136.py",
    "test_wave144.py", "test_wave158.py", "test_wave183.py",
    "test_wave185.py", "test_wave202.py", "test_wave203.py",
    "test_wave204.py", "test_wave228_deploy71.py",
    "test_wave231_cleanup.py", "test_wave351_audit.py",
    "test_wave67.py",
}


@pytest.fixture(autouse=True)
def _mocked_legacy_provider_contracts_only(request, monkeypatch):
    if Path(str(request.node.path)).name not in _PROVIDER_MOCK_MODULES:
        return
    import external_ai
    # Test-only opt-in for mocked adapter contract tests.
    monkeypatch.setattr(external_ai, "EXTERNAL_AI_ENABLED", True)
    # Patch the gate itself as well: modules may have imported the
    # callable before this per-test fixture is applied. This is test-only;
    # all HTTP transports below remain hard-blocked.
    monkeypatch.setattr(external_ai, "external_ai_enabled", lambda: True)
    # Historical tests that explicitly assert the provider-chain seam must
    # reach their mocked provider rather than being satisfied by today's
    # curated local layer. API-free local behavior is covered separately.
    module_name = Path(str(request.node.path)).name
    bypass_local = module_name in {
        "test_wave107.py", "test_wave108.py", "test_wave111.py",
        "test_wave117.py", "test_wave119.py", "test_wave131.py",
        "test_wave133.py", "test_wave134.py", "test_wave136.py",
        "test_wave158.py", "test_wave183.py", "test_wave185.py",
        "test_wave202.py", "test_wave228_deploy71.py",
        "test_wave351_audit.py", "test_wave37_gemini.py",
        "test_wave41_ai_fallback.py", "test_wave67.py",
    }
    if (module_name == "test_wave204.py"
            and request.node.name in {
                "test_last_resort_single_leg",
                "test_last_resort_majority_beats_first_leg",
                "test_knowledge_miss_reaches_the_ai_legs",
            }):
        bypass_local = True
    if bypass_local:
        import local_intelligence
        monkeypatch.setattr(local_intelligence, "answer_local",
                            lambda *a, **k: None)

    def forbidden_network(*args, **kwargs):
        raise AssertionError("real external AI network transport is forbidden in tests")

    for module_name in (
        "gemini_fallback", "groq_fallback", "openrouter_fallback",
        "gemini_vision", "ai_stream",
    ):
        try:
            module = importlib.import_module(module_name)
        except Exception:
            continue
        for attr in ("_post_json", "_post_sse"):
            # Wave 108 directly tests OpenRouter's JSON decoder by
            # patching urllib.request.urlopen. Leave that one transport
            # seam intact; its test supplies a fake response and never
            # reaches the network. All provider call paths stay blocked.
            if (Path(str(request.node.path)).name == "test_wave108.py"
                    and module_name == "openrouter_fallback"
                    and attr == "_post_json"
                    and request.node.name ==
                    "test_openrouter_post_json_rejects_non_json_body"):
                continue
            if hasattr(module, attr):
                monkeypatch.setattr(module, attr, forbidden_network)
