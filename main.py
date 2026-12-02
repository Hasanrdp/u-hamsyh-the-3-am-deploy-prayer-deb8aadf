#!/usr/bin/env python3
"""The 3 AM Deploy Prayer — make.fun u-hamsyh-the-3-am-deploy-prayer-deb8aadf.

Writes one single-line prayer, whispered by a developer before merging
to production at 3 AM, to /output/entry.txt.

The prayer is a fixed string. Before writing it, the program checks it
against the pinned sha256 and byte count below, so a changed line can
never slip out silently: if either check fails the run exits non-zero
and writes nothing.

The run is deterministic: the same bytes go out every time, with no
input, no network and no clock involved. The gate wants UTF-8 text of
1 to 180 characters; this line is 140. OUTPUT_DIR exists only so the
entry can be tried locally; the grader mounts /output itself, and the
program only ever creates that directory, never removes it.
"""

import hashlib
import os
import sys

PRAYER = (
    "Dear Lord, bless this merge, keep the pager asleep, "
    "and forgive the diff I never read \u2014 amen, and if it breaks, "
    "let it break after my shift."
)

EXPECTED_SHA256 = "22a8b8bfcb32a69d590808a74ab8d21246b94d0c4440b91d50ff0068389f9df2"
EXPECTED_BYTES = 142
EXPECTED_CHARS = 140


def main() -> int:
    data = PRAYER.encode("utf-8")
    if len(PRAYER) != EXPECTED_CHARS:
        print(f"char count mismatch: got {len(PRAYER)}, want {EXPECTED_CHARS}",
              file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(f"byte count mismatch: got {len(data)}, want {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 mismatch: got {digest}, want {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    print(f"wrote {out_path}: {len(PRAYER)} chars, {len(data)} bytes, "
          f"sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
