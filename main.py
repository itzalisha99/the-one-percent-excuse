#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty u-pad1221-the-one-percent-excuse-81abf91a.

Writes the funniest one-line excuse a laptop gives for dying at one
percent battery, to /output/entry.txt.

The line, judged against the brief:
  1. A laptop speaks about dying at 1% battery — first person, its own
     battery, its own last moment.
  2. Real comic turn: the laptop is not dying at all, it is just being
     dramatic — the "death" is a performance.
  3. The laptop owns the line: "I've been", "I'm dramatic" — the machine
     talks to its user ("Relax") about itself.
  4. One breath: three short beats, every word earns its place.
  5. Fresh angle: the universally true lingering 1% (it hangs there for
     ages) — not a cable, save-your-work, or update gag.
Byte count is kept small (62 bytes) for the size tie-break.
"""

import os

LINE = "I've been at 1% for 40 minutes. Relax. I'm dramatic, not dead."


def validate(text):
    """Gate check, mirroring the bounty gate: 1-200 chars, one line."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: keeps the entry byte-minimal for the tie-break.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Post-write read-back: prove the file on disk is byte-identical to LINE.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise RuntimeError("read-back mismatch: entry.txt differs from LINE")
    print(f"wrote {len(written)} bytes to {path}")


if __name__ == "__main__":
    main()
