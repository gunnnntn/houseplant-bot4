#!/usr/bin/env python3
"""Write the one-sentence houseplant entry to the expected output file."""

import os
from pathlib import Path

ENTRY = (
    "While you were on holiday, your neighbor watered the plastic succulent "
    "twice, called me 'low-maintenance,' and I died just to prove her right."
)


def candidate_paths():
    yield Path("/output/entry.txt")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        yield Path(output_dir) / "entry.txt"
    yield Path("./entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry length out of range: {len(ENTRY)}"
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")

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
