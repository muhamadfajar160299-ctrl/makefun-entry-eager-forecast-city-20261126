#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't -- make.fun one-liner entry.

Writes a single-line weather forecast for the invented city of Zorpville
to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, standard library only,
no network access, no files written anywhere else.
"""

import os

ENTRY = "Zorpville: sunny, 24\u00b0C, with scattered gravity outages this afternoon. Residents are advised to nail down their houses."
# The joke is the weather itself: a flat official bulletin, then gravity --
# the one thing a forecast never warns about -- starts failing in places.


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # World-readable: the grader reads entry.txt as another user, and a
    # plain open() under umask 0007 would leave mode 0660 (unreadable).
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
