"""The Funniest Excuse You Overslept With: one line to /output/entry.txt."""

import os

LINE = (
    "I woke at 6, checked the time like a responsible adult, "
    "then my pillow negotiated a two-hour extension."
)


def validate(line: str) -> None:
    """Gate checks: one line, 1-120 chars, pillow negotiation intact."""
    assert 1 <= len(line) <= 120, len(line)
    assert "checked the time like a responsible adult" in line
    assert "pillow negotiated a two-hour extension" in line
    assert "\n" not in line and line.strip() == line
    assert line.startswith("I woke at 6,") and line.endswith("extension.")
    assert line.count(".") == 1 and len(line.split()) >= 15


def main() -> None:
    """Validate the excuse, then write it as the whole entry."""
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
