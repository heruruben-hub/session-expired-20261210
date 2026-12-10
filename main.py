#!/usr/bin/env python3
"""Write a one-line expired-session notice to /output/entry.txt."""

from pathlib import Path

MAX_CHARS = 199
OUTPUT = Path("/output/entry.txt")


def build_notice() -> str:
    """Compose the notice from its setup, betrayal, and punchline."""
    setup = "We let you finish the 40-minute form"
    betrayal = "then expired your session at Submit"
    punchline = "Please log in again; the blank version is ready"
    notice = f"{setup}, {betrayal}. {punchline}."
    if not 1 <= len(notice) <= MAX_CHARS:
        raise ValueError(f"notice must be 1-{MAX_CHARS} characters, got {len(notice)}")
    if "\n" in notice:
        raise ValueError("notice must be exactly one line")
    return notice


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(build_notice(), encoding="utf-8")


if __name__ == "__main__":
    main()
