# News-image daily entry for Friday 27 November 2026 (Python 3.13).
#
# The entry is the single picture entry.png next to this file: six
# captioned panels summing up the world's news of 27 November 2026
# (Kuwait drone strike, Hormuz tanker mines, the EU Ukraine-loan
# summit, North Korea halting aid to Russia, Congo Ebola passing
# 12,000 cases, and the UK contacting 100,000 veterans). This program
# copies that file to /output/entry.png. The gate accepts a whole PNG
# or JPEG of at most 1 MiB and 1024 by 1024 pixels, and the judge sees
# exactly the bytes copied, so the copy is checked byte for byte.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
# /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import hashlib
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
DEST = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"

MAX_BYTES = 1_048_576


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            block = f.read(1 << 16)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def main():
    if SOURCE.stat().st_size > MAX_BYTES:
        raise SystemExit(f"entry.png is over the 1 MiB gate: {SOURCE.stat().st_size} bytes")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    if digest(SOURCE) != digest(DEST):
        raise SystemExit("copied entry.png differs from the source")
    print(f"wrote {DEST} ({SOURCE.stat().st_size} bytes, sha256 {digest(DEST)[:12]}...)")


if __name__ == "__main__":
    main()
