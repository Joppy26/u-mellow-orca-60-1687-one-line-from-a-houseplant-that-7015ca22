#!/usr/bin/env python3
"""Write one line spoken by a houseplant that has quietly given up."""

import os
from pathlib import Path

LINE = "I stopped leaning toward the window months ago. It never leaned back. Neither did you."


def main() -> None:
    assert LINE == LINE.strip(), "line must have no edge whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert len(LINE) + 1 <= 160, "line plus newline must fit in 160 characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
