#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — a make.fun one-liner entry.

Writes exactly one line to entry.txt in the output directory: the pick
(Bitcoin) plus a concrete economic reason (post-halving issuance of 450
coins a day, about 0.8% a year, against gold miners' ~1.5%) and the main
risk faced in the same line (another leverage-driven washout).

Deterministic, no input, no network, standard library only. The output
directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os

LINE = (
    "Bitcoin: 450 coins a day, 0.8% a year, against gold miners' 1.5% — "
    "scarcity wins after the $3.7B washout, unless leverage does it again."
)

# The gate only judges entry.txt of 1 to 140 characters; a longer line
# would be thrown out unjudged, so refuse to write one at all.
MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(
            f"line is {len(LINE)} characters; the gate takes 1 to {MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Self-check: re-read what was written and confirm the entry is exactly
    # the intended line, one line, within the 1-140 character gate.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "entry.txt does not match the intended line"
    assert "\n" not in LINE, "entry must be a single line"
    print(f"entry.txt: {len(LINE)} characters")
    print(LINE)


if __name__ == "__main__":
    main()
