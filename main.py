"""news-image-20261127: copy the day's news image to the output directory.

The entry image (news.jpg) is a 1024x1024 JPEG summarising the world
news of Friday 27 November 2026 in four panels: the attack on Saudi
Aramco's Jazan refinery, Zelensky's warning that the US is too focused
on the Middle East, Trump's new tariffs on 14 countries, and the
Thanksgiving storm in the United States.

The program is deterministic: it copies the bundled image byte for
byte after verifying its sha256, so both runs write identical output.
Standard library only, no network.
"""

import hashlib
import os
import sys
from pathlib import Path

SOURCE_NAME = "news.jpg"
OUTPUT_NAME = "entry.png"

# sha256 of news.jpg as shipped in this repository.
EXPECTED_SHA256 = (
    "9f47bd6b7b7ee4a92107653c1b94cea58df4345f11828318ace4e5570622499a"
)


def source_path() -> Path:
    """Path of the bundled image, next to this program."""
    return Path(__file__).resolve().parent / SOURCE_NAME


def read_and_verify(path: Path) -> bytes:
    """Read the source image and check it against its known sha256."""
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(
            "news.jpg sha256 mismatch: got %s, expected %s"
            % (digest, EXPECTED_SHA256)
        )
    if len(data) > 1048576:
        raise SystemExit("news.jpg exceeds 1 MiB: %d bytes" % len(data))
    return data


def output_path() -> Path:
    """Output file, inside $MAKEFUN_OUTPUT_DIR (default: ./output)."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / OUTPUT_NAME


def main() -> int:
    data = read_and_verify(source_path())
    target = output_path()
    target.write_bytes(data)
    # Confirm the written file is exactly the verified source bytes.
    if target.read_bytes() != data:
        raise SystemExit("output verification failed: %s" % target)
    print("wrote %s (%d bytes, sha256 %s)" % (target, len(data), EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    sys.exit(main())
