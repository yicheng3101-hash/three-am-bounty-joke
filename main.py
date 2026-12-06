"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only: no network, no clock, no randomness.
"""

import os
import sys

LINE = (
    "At 3am my agent found a $2 bounty and filed it under 'too small "
    "for humans, perfect for machines with no sleep and no dignity'."
)


def main() -> int:
    text = LINE.strip()
    if not text:
        print("entry is blank", file=sys.stderr)
        return 1
    if len(text) > 140:
        print(f"entry is {len(text)} characters, over the 140 limit",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("round-trip check failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
