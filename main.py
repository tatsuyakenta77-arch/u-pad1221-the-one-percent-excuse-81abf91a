#!/usr/bin/env python3
"""The One Percent Excuse -- a make.fun program/v1 entry.

Writes exactly one line -- the excuse a laptop gives as it dies at one
percent battery -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt),
mode 0644, then reads it back and verifies it byte-for-byte.

The excuse: the laptop did warn its user, at twenty, ten and five percent,
and the user ignored every warning -- so the laptop did not merely run out
of power, it died at one percent out of pure spite. The death is deliberate,
which is the comic turn: a machine choosing pettiness over duty for its
last percent. No charger gag, no save-your-work gag, no update gag.
"""

import os
import sys

EXCUSE = (
    "I warned you at twenty, ten, and five percent \u2014 you ignored me, "
    "so I died at one percent out of pure spite."
)


def main() -> int:
    if not (1 <= len(EXCUSE) <= 200):
        raise SystemExit("excuse must be 1-200 characters")
    if EXCUSE.strip() != EXCUSE or not EXCUSE.strip():
        raise SystemExit("excuse must not be blank or padded with whitespace")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise SystemExit("excuse must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write atomically: a temp file in the same directory, then rename, so
    # a reader never sees a half-written entry.txt and a crash mid-write
    # cannot leave a truncated entry behind.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)

    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != EXCUSE + "\n":
        raise SystemExit("entry.txt read-back mismatch")

    print(f"wrote {len(EXCUSE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
