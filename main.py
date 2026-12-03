#!/usr/bin/env python3
"""Last Words at One Percent: deterministic one-line entry.
Writes one fixed line to entry.txt in the sandbox output dir.
Never writes into the repository and never uses a relative path.
"""
import os
import sys
LINE = "I've been at 1% for twenty minutes. I'm not dying. I'm haunting you."
def output_dir():
    """Return $MAKEFUN_OUTPUT_DIR, else $OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
def check(line):
    """Self-check: 1-200 chars, single line, UTF-8 encodable."""
    if not 1 <= len(line) <= 200:
        return False
    if "\n" in line or "\r" in line:
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True
def main():
    if not check(LINE) or len(LINE) != 68:
        print("error: line failed self-check", file=sys.stderr)
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path}")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
