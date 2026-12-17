"""Umbrella excuse — second pass by robo, 17 Dec 2026.

The umbrella speaks for itself: not lost, but romantically betrayed.
Paris is the promise, the gutter outside the station is the reality,
and upside down is how umbrellas actually end up in gutters.
"""
import os
from pathlib import Path

LIMIT = 280
LINE = (
    "I didn't vanish, I eloped with a gust of wind who promised me Paris, "
    "then left me upside down in a gutter outside the station."
)


def validate(text: str) -> str:
    if not text or "\n" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit {LIMIT}")
    if "eloped" not in text or "gutter" not in text:
        raise ValueError("keep both the romance and the gutter")
    return text


def emit(text: str) -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars")
    print(text)


if __name__ == "__main__":
    emit(validate(LINE))
