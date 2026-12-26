"""Write a single-line McDonald's-style cheeseburger recipe to entry.txt."""

import os
from pathlib import Path

MAX_CHARS = 160
RECIPE = (
    "Sizzle thin salt-pepper beef, melt glossy American cheese; "
    "add ketchup, a dab of mustard, rehydrated minced onion, tangy dill pickles; "
    "steam-wrap a plain bun."
)


def validate_recipe(line: str) -> str:
    if not isinstance(line, str):
        raise ValueError("Recipe line must be a string.")
    if not line or not line.strip():
        raise ValueError("Recipe line must not be empty or whitespace-only.")
    if "\n" in line or "\r" in line or len(line.splitlines()) != 1:
        raise ValueError("Recipe must be a single line with no newline characters.")
    if line != line.strip():
        raise ValueError("Recipe line must not have leading or trailing whitespace.")
    if any(not ch.isprintable() for ch in line):
        raise ValueError("Recipe line must contain only printable characters.")
    if len(line) > MAX_CHARS:
        raise ValueError(f"Recipe line exceeds {MAX_CHARS} characters (got {len(line)}).")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"Recipe line is not valid UTF-8: {exc}") from exc
    return line


def main() -> None:
    line = validate_recipe(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
