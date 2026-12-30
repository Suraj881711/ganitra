"""Product policy for external AI providers.

Ganitra runs in fully internal mode. Provider adapters remain in the
repository only as isolated legacy/test seams; production code must never
send prompts, images, chat content, or student data to an external AI API.
The constant is intentionally code-controlled, not environment-controlled.
"""
EXTERNAL_AI_ENABLED = False
