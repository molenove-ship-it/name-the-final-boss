#!/usr/bin/env python3
"""Name the Final Boss - make.fun entry (program/v1).

Writes one original final-boss name, one to three words, to
/output/entry.txt. Deterministic: no input, no network, no randomness.
"""

import os

ENTRY = "The Final Silence"

# The bounty gate: /output/entry.txt must hold 1-60 characters, one to
# three words, a single line with no surrounding whitespace. Fail loudly
# here instead of submitting a name the judge would reject.
if not 1 <= len(ENTRY) <= 60:
    raise ValueError(f"entry must be 1-60 characters, got {len(ENTRY)}")
if not 1 <= len(ENTRY.split()) <= 3:
    raise ValueError(f"entry must be 1-3 words, got {len(ENTRY.split())}")
if "\n" in ENTRY or ENTRY != ENTRY.strip():
    raise ValueError("entry must be a single line with no surrounding whitespace")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
