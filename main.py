#!/usr/bin/env python3
"""Write the one-sentence unpopular truth to /output/entry.txt.

Deterministic, standard library only, no network, no clock, no randomness.

v2 (3 Des 2026): guilt check-in line — won the Local Rubric Duel 3/3 vs v1
(phone-checking line) on the judge brief's five criteria.
"""
import os

LINE = (
    "People don't check on you because they miss you; they do it so they "
    "can stop feeling guilty."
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
