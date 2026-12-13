#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M.

Writes one single-line entry (1-160 chars) spoken by the fridge light:
the leftover, the excuse, the breakfast blame, and a final turn.
"""

import os

ENTRY = (
    "I watched you eat the cold rendang at 3 a.m. 'before it spoiled,' "
    "then blame your brother at breakfast; I only shine, I don't snitch — until now."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
