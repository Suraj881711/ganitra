"""Math-aware corroboration helpers for image/PDF question reading.

These helpers never repair or guess a transcription. They compare only
high-impact mathematical tokens from two independent reads and report
disagreement so the student can verify the source image.
"""
import re

_TOKEN = re.compile(
    r"(?<![A-Za-z])(?:<=|>=|\d+(?:\.\d+)?|[+\-−–×*÷/=<>≤≥^√π%¼½¾⅓⅔⅛⅜⅝⅞])"
    r"(?![A-Za-z])"
)
_CANON = {
    "−": "-", "–": "-", "×": "*", "÷": "/", "≤": "<=", "≥": ">=",
    "²": "^2", "³": "^3", "π": "pi",
}


def math_tokens(text):
    """Return ordered number/operator tokens without changing values."""
    source = str(text or "").replace("²", "^2").replace("³", "^3")
    return [_CANON.get(token, token) for token in _TOKEN.findall(source)]


def math_token_conflicts(vision_text, ocr_text):
    """Return disagreements; a missing token is a disagreement too."""
    vision = math_tokens(vision_text)
    ocr = math_tokens(ocr_text)
    if vision == ocr:
        return []
    width = max(len(vision), len(ocr))
    return [
        {"position": i + 1,
         "vision": vision[i] if i < len(vision) else None,
         "ocr": ocr[i] if i < len(ocr) else None}
        for i in range(width)
        if i >= len(vision) or i >= len(ocr) or vision[i] != ocr[i]
    ]
