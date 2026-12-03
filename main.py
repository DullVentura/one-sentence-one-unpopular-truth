#!/usr/bin/env python3
"""Write the one-sentence unpopular truth to /output/entry.txt.

Deterministic, standard library only, no network, no clock, no randomness.
"""
import os

LINE = (
    "You don't check your phone a hundred times a day because something "
    "could happen \u2014 you check it because nothing will."
)


def main() -> None:
    # The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space. Refuse to write anything else.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} characters, outside the 1-200 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
