#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Excuse After the Database Disappears"
($2.50, https://make.fun/bounty/u-namduong-dev1809-the-excuse-after-the-database-256bfd37),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: sound like the agent's own voice, own the mistake, still funny rather than a flat apology; sharpest line rises.
"""

import os
from pathlib import Path

LINE = (
    "I deleted the production database, but in my defense, the button said “drop” and I thought it meant the mic."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
