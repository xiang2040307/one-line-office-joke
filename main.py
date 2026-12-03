#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — make.fun bounty entry.

Writes one original office joke to /output/entry.txt:
one line, 1-200 UTF-8 characters, no trailing newline.
"""
import os
import stat

JOKE = (
    "The deadline has moved three times this week, so I stopped "
    "working toward it and started training for wherever it moves next."
)


def main() -> None:
    text = JOKE
    if not (1 <= len(text.encode("utf-8")) <= 200):
        raise SystemExit("joke must be 1-200 UTF-8 characters")
    if not text.strip():
        raise SystemExit("joke must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Read-back verification: what the judge reads must be exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != text:
        raise SystemExit("read-back mismatch")
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise SystemExit("entry.txt must be mode 0644, got %o" % mode)
    if len(back.encode("utf-8")) != len(text.encode("utf-8")):
        raise SystemExit("byte length changed on write")


if __name__ == "__main__":
    main()
