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
    "test_wave37_gemini.py",
    "test_wave41_ai_fallback.py",
    "test_wave107.py",
    "test_wave108.py",
    "test_wave111.py",
    "test_wave117.py",
    "test_wave119.py",
    "test_wave131.py",
    "test_wave133.py",
    "test_wave134.py",
    "test_wave136.py",
    "test_wave144.py",
    "test_wave158.py",
    "test_wave183.py",
    "test_wave185.py",
    "test_wave202.py",
    "test_wave203.py",
    "test_wave204.py",
    "test_wave228_deploy71.py",
    "test_wave231_cleanup.py",
    "test_wave351_audit.py",
    "test_wave67.py",
}


@pytest.fixture(autouse=True)
def _mocked_legacy_provider_contracts_only(request, monkeypatch):
    if Path(str(request.node.path)).name not in _PROVIDER_MOCK_MODULES:
        return
    try:
        import external_ai as policy
    except ImportError:
        import ai_provider_policy as policy
    # Test-only opt-in for historical mocked adapter contracts.
    monkeypatch.setattr(policy, "EXTERNAL_AI_ENABLED", True)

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
            # Wave 108 explicitly supplies a fake urlopen response to
            # test non-JSON parsing in the low-level helper. Its other
            # provider calls replace _post_json at their own seams.
            if (Path(str(request.node.path)).name == "test_wave108.py"
                    and attr == "_post_json"):
                continue
            if hasattr(module, attr):
                monkeypatch.setattr(module, attr, forbidden_network)
