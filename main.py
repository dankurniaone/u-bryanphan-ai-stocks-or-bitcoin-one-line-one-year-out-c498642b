#!/usr/bin/env python3
"""Write the one-line AI stocks vs Bitcoin call to entry.txt."""

import os

LINE = (
    "Bitcoin beats AI stocks over the next 12 months: AI earnings must "
    "outrun depreciation on perfection-priced capex, while deficits chase "
    "a Bitcoin supply that cannot expand."
)


def output_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append(os.path.join(".", "output"))
    return dirs


def main():
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, must be 1-180"
    assert "AI stocks" in LINE, "line must name AI stocks"
    assert "Bitcoin" in LINE, "line must name Bitcoin"
    assert "\n" not in LINE and LINE == LINE.strip(), "line must be one clean line"
    hedges = ("might", "maybe", "could", "perhaps", "possibly")
    assert not any(word in LINE.lower().split() for word in hedges), (
        "line must state a clear call, no hedging"
    )

    written = []
    for directory in output_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            written.append(path)
        except OSError:
            continue

    if not written:
        raise SystemExit("could not write entry.txt to any output directory")

    print(LINE)
    print(f"{len(LINE)} chars, written to: {', '.join(written)}")


if __name__ == "__main__":
    main()
