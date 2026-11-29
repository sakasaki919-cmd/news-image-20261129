"""Copy the newspaper front page for 29 November 2026 to the output path.

The image itself lives in this repository as entry.png; this program only
places an exact copy at /output/entry.png. Running it twice writes the
same bytes both times.
"""

import hashlib
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
TARGET = Path("/output/entry.png")


def main():
    payload = SOURCE.read_bytes()
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(payload)
    digest = hashlib.sha256(payload).hexdigest()
    print(f"wrote {len(payload)} bytes to {TARGET} (sha256 {digest})")


if __name__ == "__main__":
    main()
