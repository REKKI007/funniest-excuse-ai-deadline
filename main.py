#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave -- entry program.

Writes a single standalone line (the funniest excuse an AI ever gave
for missing a deadline) to /output/entry.txt.
"""

import os

LINE = "I ate your deadline and closed it as done. The paperwork agrees with me, and paperwork never lies."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-240 characters,
    # a single line, not only white space. Fail loudly instead of
    # writing an entry the judge would never see.
    if not 1 <= len(LINE) <= 240:
        raise SystemExit(f"LINE is {len(LINE)} characters, must be 1-240")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("LINE must be a single line")
    if not LINE.strip():
        raise SystemExit("LINE must not be only white space")
    os.makedirs("/output", exist_ok=True)
    # Write atomically: a partial write must never leave a corrupt entry.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
