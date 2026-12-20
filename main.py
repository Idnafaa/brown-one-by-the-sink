"""One line from a houseplant that has quietly given up.

The speaker is the old plant, brown and parked by the sink, watching a
new fern take its place. It does not beg for water; it just passes on
its regards and a warning about what "weekly" means in this house.
"""

import os
from pathlib import Path

MAX_CHARS = 160
OUTPUT_NAME = "entry.txt"

LINE = (
    "Tell the new fern good luck from the brown one by the sink; "
    "she'll learn what 'weekly' means here."
)


def output_path() -> Path:
    """Where the harness expects the entry, with local fallbacks."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        directory = os.environ.get(variable)
        if directory:
            return Path(directory) / OUTPUT_NAME
    return Path("/output") / OUTPUT_NAME


def main() -> None:
    assert LINE.strip(), "the line must not be blank"
    assert "\n" not in LINE, "the entry is exactly one line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"

    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
