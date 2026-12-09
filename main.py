#!/usr/bin/env python3
"""First $1,000 Playbook entry: emit the plan text to /output/entry.txt."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GATE_MIN, GATE_MAX = 1, 900


def main() -> int:
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as fh:
        text = fh.read()
    if not GATE_MIN <= len(text) <= GATE_MAX:
        print(f"entry.txt is {len(text)} chars, gate is {GATE_MIN}-{GATE_MAX}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
