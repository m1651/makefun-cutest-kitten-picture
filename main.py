#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown entry.

Writes the entry's single AI-generated kitten picture to /output/entry.png,
the path the competition's gate reads. The picture ships in this repository
as entry.png; this program copies it unchanged, so the file the judge sees
is exactly the picture that was generated.

The picture itself is a warm, close-up portrait of a tiny ginger kitten
with big amber eyes, curled in a soft cream blanket in golden morning
light — one small, fresh moment (a sleepy kitten mid-yawn, paws tucked
in) meant to land its cuteness at a glance. The program is deliberately
deterministic: it never re-encodes or alters the picture, so every run
produces a byte-identical file and the gate always sees the same image.

After copying, the program verifies its own output before returning
success: the copy must be byte-identical to the shipped picture, must
start with a PNG or JPEG magic header, and must stay under the gate's
1 MiB cap. Any mismatch is reported on stderr and the run fails, so a
bad copy can never silently pass as a valid entry.
"""

import hashlib
import os
import shutil
import sys

MAX_BYTES = 1_048_576  # the gate's 1 MiB cap on /output/entry.png
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"


def _sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"error: shipped picture not found: {source}", file=sys.stderr)
        return 1
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    print(f"wrote {target} ({size} bytes)")
    if size > MAX_BYTES:
        print("error: entry.png exceeds the 1 MiB gate", file=sys.stderr)
        return 1
    # Verify the copy is exactly the picture that was generated.
    if _sha256(source) != _sha256(target):
        print("error: copied entry.png differs from the shipped picture",
              file=sys.stderr)
        return 1
    with open(target, "rb") as handle:
        header = handle.read(len(PNG_MAGIC))
    if not (header.startswith(PNG_MAGIC) or header.startswith(JPEG_MAGIC)):
        print("error: entry.png is neither a PNG nor a JPEG", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
