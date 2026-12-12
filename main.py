"""Entry for Phone Dies at 1%: One-Line Joke Contest."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "At 1%, my phone stopped showing notifications and started showing "
    "priorities: flashlight, maps, and one text that just said "
    "'outside, bring charger.'"
)


def output_path() -> Path:
    """Return entry.txt under MAKEFUN_OUTPUT_DIR, else output/."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(configured) if configured else Path("output")
    return base / "entry.txt"


def validate_entry() -> None:
    """Ensure the joke stays on one line, as the contest requires."""
    if not ENTRY_TEXT.strip():
        raise ValueError("ENTRY_TEXT must not be empty")
    if "\n" in ENTRY_TEXT or "\r" in ENTRY_TEXT:
        raise ValueError("ENTRY_TEXT must be a single line")


def main() -> None:
    validate_entry()
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_TEXT, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
