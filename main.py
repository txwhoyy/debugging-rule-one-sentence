#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Prints one debugging rule (<=200 chars) and writes it to /output/entry.txt.
"""

import os

RULE = (
    "If a test passes alone but fails in the suite, delete the shared /tmp "
    "fixtures, rerun the whole suite with seed 42, and only then edit a "
    "line of code."
)


def main() -> None:
    assert len(RULE) <= 200, f"rule is {len(RULE)} chars, over the 200 limit"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RULE)
    print(RULE)


if __name__ == "__main__":
    main()
