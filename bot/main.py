#!/usr/bin/env python3
"""Write the entry for Explain Your Job to Grandma in One Line (make.fun bounty u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)."""
import os
from pathlib import Path

ENTRY = "Grandma, I'm a cybersecurity analyst: I check no burglar sneaks into the computers wearing a fake moustache."
MAX_WORDS = 25
MAX_CHARS = 200


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert len(ENTRY.split()) <= MAX_WORDS, f"entry exceeds {MAX_WORDS} words"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
