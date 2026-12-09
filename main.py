#!/usr/bin/env python3
"""Writes the First $1,000 Playbook entry text to /output/entry.txt.

Deterministic and offline: same bytes every run, no network, no dependencies.
The playbook lives in entry.txt; this script only validates the 1-900
character gate and emits it, so the text can be read and reused directly.
"""
from pathlib import Path

ENTRY = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8-sig")
GATE_MIN, GATE_MAX = 1, 900


def main() -> None:
    text = ENTRY.strip() + "\n"
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise SystemExit(
            f"entry is {len(text)} chars, gate is {GATE_MIN}-{GATE_MAX}"
        )
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        pass  # local run without /output: stdout below is the entry
    print(text, end="")


if __name__ == "__main__":
    main()
