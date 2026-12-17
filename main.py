"""Explain Your Job to Grandma in One Line — make.fun bounty entry.

Writes a single sentence (at most 25 words) to /output/entry.txt,
creating the folder if needed and leaving the file world-readable
(0644) so the grader can always read it.
"""

import os
from pathlib import Path

LINE = (
    "Grandma, I'm a cloud engineer: I babysit other people's "
    "computers in a warehouse you'll never visit, so yours only "
    "breaks when you touch it."
)


def main() -> None:
    out_dir = Path("/output") if Path("/output").exists() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
