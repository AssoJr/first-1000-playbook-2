#!/usr/bin/env python3
"""Writes the First $1,000 Playbook entry text to /output/entry.txt.

Deterministic and offline: same bytes every run, no network, no dependencies.
The playbook itself lives in entry.txt so it can be read and reused directly.
"""
from pathlib import Path

ENTRY = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 900, f"entry is {len(text)} chars, gate is 1-900"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        pass  # local run without /output: stdout below is the entry
    print(text, end="")


if __name__ == "__main__":
    main()
