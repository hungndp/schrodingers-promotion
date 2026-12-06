#!/usr/bin/env python3
"""Quantum One-Liner Sprint.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt). One line only, no trailing newline, 97 chars.
Stdlib only; deterministic: the same bytes on every run.

Draft shape (per the micro post-mortems): one mechanism, one incident,
~90-150 chars, twist word last, then stop. The speaker IS the quantum
computer, first person: entanglement is its condition, and the damage
(94 forgotten passwords) lands on it. Second party: your laptop.
Number/time: 47 passwords today, doubled to 94 — the doubling IS the
entanglement, arithmetic, not a label. Layer-1 grade of v1 was
FIX-FIRST (human observer + alive/dead cliché + corporate escalation);
v2 rewrites from the computer's own voice on entanglement.
"""

import os

SETUP = "Entanglement means your laptop's problems are mine: "
PUNCH = "it forgot 47 passwords today, so I forgot 94."


def build_line() -> str:
    """Compose the entry line from its two beats.

    The speaker IS the quantum computer (first person, "I"), not a lab
    technician watching one. Setup: entanglement, stated as a fact of
    the speaker's life. Punch: the doubling — your laptop forgot 47
    passwords, so the entangled speaker forgot 94. The number DOES
    arithmetic: 47 doubled is the entanglement, performed, not named.
    Delete "Entanglement" and the doubling still reads as the joke's
    mechanism, because the mechanism lives in the numbers. Twist word
    ("94") last, then stop; the damage (94 forgotten passwords) lands
    on the speaker.
    """
    return SETUP + PUNCH


LINE = build_line()


def validate(line: str) -> None:
    """Gate the line the way the sealed scorer does: 1-280 chars, one line."""
    if not 1 <= len(line) <= 280:
        raise SystemExit(f"line is {len(line)} chars, must be 1-280")
    if "\n" in line:
        raise SystemExit("line must be a single line")


def output_path() -> str:
    """Where the line goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "read-back mismatch"
    print(LINE)


if __name__ == "__main__":
    main()
