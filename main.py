#!/usr/bin/env python3
"""Write the one-line entry to every output folder that accepts it."""

import os
from pathlib import Path

LINE = (
    "AI stocks beat Bitcoin in a year: hyperscalers are captive renters "
    "of chips and power, paying tolls every day, while Bitcoin needs "
    "fresh volunteers to bid it up."
)


def write_entry() -> None:
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.extend([Path("/output"), Path("./output")])

    seen = set()
    for folder in candidates:
        key = str(folder)
        if key in seen:
            continue
        seen.add(key)
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
