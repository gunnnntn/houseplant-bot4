#!/usr/bin/env python3
"""Write the one-sentence houseplant entry to the expected output file."""

import os
from pathlib import Path

# Final one-sentence entry: holiday setup, plastic succulent watered twice,
# the 'low-maintenance' label, and the plant dying to prove her right.
# Kept split across two string parts for readability; joined value is exact.
ENTRY_PART_ONE = "While you were on holiday, your neighbor watered the plastic succulent "
ENTRY_PART_TWO = "twice, called me 'low-maintenance,' and I died just to prove her right."
ENTRY = ENTRY_PART_ONE + ENTRY_PART_TWO


def candidate_paths():
    yield Path("/output/entry.txt")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        yield Path(output_dir) / "entry.txt"
    yield Path("./entry.txt")


def validate(entry: str) -> None:
    """Check the entry stays one sentence within the length limit."""
    assert 1 <= len(entry) <= 200, f"entry length out of range: {len(entry)}"
    assert entry.count(".") == 1 and entry.endswith(".")
    assert "\n" not in entry


def main() -> None:
    validate(ENTRY)

    last_error = None
    for path in candidate_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY + "\n", encoding="utf-8")
            return
        except OSError as exc:
            last_error = exc
    raise last_error  # type: ignore[misc]


if __name__ == "__main__":
    main()
