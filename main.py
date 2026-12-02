"""Late Line, Big Laugh — make.fun entry.

Writes a single witty one-line excuse for being late to work to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
"""

import hashlib
import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my neighbour's dog stole my shoe, "
    "chased me three streets, then sat on it until I negotiated "
    "its release."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    # Gate: 1-140 characters, not whitespace-only.
    if not 1 <= len(ENTRY) <= 140:
        print(
            "entry length %d is outside the 1-140 character gate"
            % len(ENTRY),
            file=sys.stderr,
        )
        return 1
    if not ENTRY.strip():
        print("entry is whitespace-only", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)

    # Read-back verification: the file on disk must be exactly what
    # we intended to write, byte for byte.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        print(
            "read-back mismatch: wrote %d bytes, read %d bytes"
            % (len(data), len(written)),
            file=sys.stderr,
        )
        return 1

    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
