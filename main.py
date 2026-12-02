#!/usr/bin/env python3
"""Last Words at One Percent — deterministic entry generator.

Writes the single dying line of a phone battery at 1% to entry.txt.
No network, no randomness, no clock: the same line every run.
"""
import os
import sys

LINE = "I've been at 1% for twenty minutes. I'm not dying. I'm haunting you."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE
    # Self-checks: the sealed gate requires UTF-8 text, 1-200 chars,
    # not only whitespace, exactly one line.
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"Wrote {path}: {len(text)} chars, 1 line")
    return 0

if __name__ == "__main__":
    sys.exit(main())
