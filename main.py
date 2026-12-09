#!/usr/bin/env python3
"""First $1,000 Playbook: gate-checked plan text (1-900 chars) to /output/entry.txt."""
import os
import sys

GATE_MIN = 1
GATE_MAX = 900


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8-sig") as fh:
        text = fh.read()
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise SystemExit(f"entry.txt is {len(text)} chars, gate is {GATE_MIN}-{GATE_MAX}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
