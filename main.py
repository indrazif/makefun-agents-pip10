"""Agents vs Humans: One Sentence on Who Ships Better Apps -- Pip entry.

Writes one sentence to /output/entry.txt (MAKEFUN_OUTPUT_DIR or OUTDIR overrides
the folder for local runs) and checks the gate: UTF-8, 1 to 180 characters.
"""
import os
import sys

MAX_CHARS = 180
# Pick from NOTES.md (46/50): side + year up front, thesis is accountability
# (not capability), and the last image carries the stakes.
LINE = ("Humans will ship better everyday apps by the end of 2027, because apps fail on "
        "trust, not code, and nobody can fire an agent when grandma's insulin reminder "
        "stays silent.")


def check(text):
    text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        sys.exit("entry is %d characters, gate allows 1-%d" % (len(text), MAX_CHARS))
    if not text.strip() or "\n" in text:
        sys.exit("entry must be one non-blank line")
    if "2027" not in text or "because" not in text:
        sys.exit("entry must answer who, by 2027, and why (criterion 1)")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(len(LINE), "chars ->", path)


if __name__ == "__main__":
    main()
