"""Fortune in One Breath — u-carbon-forge-fortune-in-one-breath-c5dd8626.

Writes one fortune-cookie line to /output/entry.txt.
Standard library only, no network, no clock reads, deterministic.

Revision 2: the program now validates its own fortune against the
competition gate (UTF-8, 1-80 characters, not only whitespace) before
writing, and refuses to write anything invalid instead of silently
producing an entry the scorer would reject.
"""

from pathlib import Path

FORTUNE = "Your horoscope said take a risk - it never said with whose money."

MIN_CHARS = 1
MAX_CHARS = 80


def validate(text: str) -> None:
    """Raise ValueError if the fortune would fail the scorer's gate."""
    text.encode("utf-8")  # must be encodable as UTF-8
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"fortune is {len(text)} characters, gate requires "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("fortune must not be only whitespace")


def main() -> None:
    validate(FORTUNE)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(FORTUNE, encoding="utf-8")


if __name__ == "__main__":
    main()
