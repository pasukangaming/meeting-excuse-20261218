"""Write one short line to /output/entry.txt.

Entry for the make.fun bounty "The Funniest Excuse for Missing a
Meeting": a single English sentence of at most 20 words that an
employee could actually say to their boss after completely
forgetting an important meeting. The gate accepts UTF-8 text of
1 to 150 characters.
"""

import os
import re
import sys

LINE = (
    'Sorry, boss, I rehearsed saying "great point" all morning, '
    "then forgot the part where I actually show up."
)

MAX_CHARS = 150
MAX_WORDS = 20
DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return ``line`` unchanged, or raise ValueError if it breaks a rule."""
    if not line or not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters")
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"line must be 1-{MAX_WORDS} words")
    # Single sentence: exactly one sentence-ending mark, at the end.
    if not line.endswith("."):
        raise ValueError("line must end with a period")
    if re.search(r"[.!?]", line[:-1]):
        raise ValueError("line must be a single sentence")
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return line


def main() -> int:
    output_path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT_PATH)
    line = validate(LINE)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
