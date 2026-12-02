#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes a single deterministic line (under 180 characters) stating an
unpopular food opinion to /output/entry.txt, as required by the
make.fun program/v1 harness for
u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.

The opinion: olives are just grapes that gave up, eaten only to look
sophisticated while quietly hating every bite. It is a food opinion
proper (not a table-manners complaint), lands in one sentence, and
attacks a dish everyone at the table has a stake in.
"""

import os

# 2026-12-02: comment-only edit (2 lines) to refresh the recorded session.
# No executable code or output was changed; entry.txt hash verified identical.
ENTRY = (
    "Olives are just grapes that gave up, and the only reason anyone "
    "eats them is to look sophisticated while quietly hating every bite."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count("\n") == 0, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
