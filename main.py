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


def count_words(line: str) -> int:
    """Return the whitespace-delimited word count of ``line``."""
    return len(line.split())


def _check_single_sentence(line: str) -> None:
    """Raise ValueError unless ``line`` is exactly one sentence."""
    if not line.endswith("."):
        raise ValueError("line must end with a period")
    stray = re.search(r"[.!?]", line[:-1])
    if stray:
        raise ValueError(
            "line must be a single sentence; found extra "
            f"{stray.group()!r} at character {stray.start()}"
        )


def validate(line: str) -> str:
    """Return ``line`` unchanged, or raise ValueError if it breaks a rule.

    Rules, checked in a stable order so failures are easy to act on:
    non-blank text, one physical line with no control characters or
    padding, 1-150 characters, 1-20 words, a single sentence ending
    in a period, and UTF-8 encodability.
    """
    if not isinstance(line, str):
        raise ValueError(f"line must be str, got {type(line).__name__}")
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in line):
        raise ValueError("line must not contain control characters")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    words = count_words(line)
    if not 1 <= words <= MAX_WORDS:
        raise ValueError(f"line must be 1-{MAX_WORDS} words, got {words}")
    _check_single_sentence(line)
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return line


def resolve_output_path(raw: str | None = None) -> str:
    """Return the output path, falling back to the default when blank.

    ``raw`` defaults to the ``OUTPUT_PATH`` environment variable. A
    blank or whitespace-only value is treated as unset rather than
    writing to a path made only of spaces, which would be a confusing
    side effect for a grader that exports an empty variable.
    """
    value = os.environ.get("OUTPUT_PATH", "") if raw is None else raw
    value = value.strip()
    return value or DEFAULT_OUTPUT_PATH


def main() -> int:
    """Validate the entry line and write it, with no trailing newline."""
    output_path = resolve_output_path()
    line = validate(LINE)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
