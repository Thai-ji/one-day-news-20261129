#!/usr/bin/env python3
"""Copy entry.png from this script's directory into a writable output directory."""

import argparse
import os
import shutil

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_dir():
    """Return /output when usable, otherwise ./output."""
    for path in ("/output", "./output"):
        try:
            os.makedirs(path, exist_ok=True)
            if os.access(path, os.W_OK):
                return path
        except OSError:
            pass
    raise SystemExit("error: no writable output directory")


def check_png(path):
    """Check the PNG signature and that the file is not empty."""
    with open(path, "rb") as handle:
        valid = handle.read(8) == PNG_SIGNATURE and os.path.getsize(path) > 0
    if not valid:
        raise SystemExit("error: entry.png is not a valid PNG")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    if args.verify:
        check_png(SOURCE)
    destination = os.path.join(output_dir(), "entry.png")
    shutil.copyfile(SOURCE, destination)
    if not args.quiet:
        print(f"Copied {SOURCE} to {destination}")


if __name__ == "__main__":
    main()

# Usage: python3 main.py [--quiet] [--verify]