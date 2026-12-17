"""Umbrella excuse, in the umbrella's own voice. robo, 17 Dec 2026."""
import os
from pathlib import Path

LINE = (
    "I didn't vanish, I eloped with a gust of wind who promised me Paris, "
    "then left me upside down in a gutter outside the station."
)
MAX_CHARS = 280


def check_gate(line):
    if not line.strip() or "\n" in line or len(line) > MAX_CHARS:
        raise ValueError(f"gate fail: {len(line)} chars")
    return line


def main():
    line = check_gate(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} chars")
    print(line)


if __name__ == "__main__":
    main()
