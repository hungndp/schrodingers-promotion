#!/usr/bin/env python3
"""Quantum One-Liner Sprint.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt). One line only, no trailing newline, 100 chars.
Stdlib only; deterministic: the same bytes on every run.

Draft shape (per the micro post-mortems): one mechanism, one incident,
~90-150 chars, twist word last, then stop. The speaker is the one who
opened the box — the brief's subject, Schrödinger's cat, is the
punchline, not the timer: the cat's promotion above the speaker is the
damage landing on the speaker. Second party: the cat. Number/time:
9:47. Escalation: alive, dead, then promoted over the narrator.
"""

import os

SETUP = "I opened Schrödinger's box at 9:47: the cat was alive, dead, "
PUNCH = "and — worst of all — promoted above me."


def build_line() -> str:
    """Compose the entry line from its two beats.

    Setup: the speaker opens the box at a precise time and reports the
    quantum verdict — alive AND dead. Punch: the escalation — the cat
    did not just survive the box, it got promoted above the speaker.
    One mechanism (Schrödinger's cat), twist word ("me") last, then stop.
    Delete "Schrödinger's cat" and the line collapses: alive/dead of
    what, promoted over whom? The brief's subject IS the punchline.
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
