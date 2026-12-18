#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt (fallback ./entry.txt)."""
import os

ENTRY = (
    "My friend said use the $40 garage tattoo guy, he's fast; "
    "my haunted-banana dolphin now sits in on every job interview."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
