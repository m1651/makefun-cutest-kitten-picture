#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown entry.

Writes the entry's single AI-generated kitten picture to /output/entry.png,
the path the competition's gate reads. The picture ships in this repository
as entry.png; this program copies it unchanged, so the file the judge sees
is exactly the picture that was generated.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    print(f"wrote {target} ({size} bytes)")
    if size > 1_048_576:
        print("error: entry.png exceeds the 1 MiB gate", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
