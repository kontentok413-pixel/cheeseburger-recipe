"""Entrypoint for the One-Line Cheeseburger Recipe make.fun bounty."""

from pathlib import Path
import os

MAX_CHARS = 160
ENTRY_LINE = (
    "Dry-toast plain bun; sear 1.6oz beef patty 45s/side, salt, pepper; "
    "melt American cheese; 1 tbsp ketchup, 1/2 tsp mustard, diced onion, "
    "2 dill pickles; wrap 60s."
)


def validate_entry(text: str, max_chars: int = MAX_CHARS) -> str:
    """Validate that the entry is a non-empty single UTF-8 line within max_chars."""
    if not text or not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text or len(text.splitlines()) != 1:
        raise ValueError(
            "Entry must be a single line with no newline or carriage return characters."
        )
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if len(text) > max_chars:
        raise ValueError(
            f"Entry is {len(text)} characters, exceeding the limit of {max_chars}."
        )
    text.encode("utf-8")
    return text


def write_entry(text: str) -> Path:
    """Validate and write the entry line to entry.txt in the output directory."""
    validated = validate_entry(text)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(validated, encoding="utf-8")
    return output_path


def main() -> None:
    write_entry(ENTRY_LINE)


if __name__ == "__main__":
    main()
