#!/usr/bin/env python3
"""Write one witty one-liner to /output/entry.txt.

Entry for the make.fun bounty "One Line, No Mercy: Roast Your Codebase"
($2, https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one line, no more than 180 characters, that roasts the codebase with real wit; it has to name a specific flaw and land as a joke on the first read; judged on how specific the target is, how hard the line hits and how true the criticism feels.
"""
import os
from pathlib import Path

LINE = "Two hundred lines of config nobody reads, one test that says 'works on my machine', and a README that lies — this repo isn't legacy code, it's a crime scene."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
