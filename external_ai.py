"""Hard runtime policy: Ganitra runs without external AI APIs."""
EXTERNAL_AI_ENABLED = False

def external_ai_enabled():
    """No environment variable or credential can enable provider traffic."""
    return EXTERNAL_AI_ENABLED
