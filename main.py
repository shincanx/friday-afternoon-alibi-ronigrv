"""The Friday Afternoon Alibi -- make.fun entry.

Writes a single funny line (max 160 characters) to entry.txt in the
output directory. Deterministic, no network, no randomness, no input.
"""

import os

# The entry: one line, one alibi. 144 characters, under the 160 cap.
LINE = (
    "At 4:47 p.m. I 'optimized' the deploy pipeline. It now deploys "
    "nothing, flawlessly, in under a second. The fix is scheduled for "
    "Monday. So am I."
)

MAX_CHARS = 160


# The only writable destination: $MAKEFUN_OUTPUT_DIR (default /output).
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, over the {MAX_CHARS} cap")
    if "\n" in LINE:
        raise ValueError("line must be a single line")

    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    # Round-trip check: what landed on disk is exactly the line.
    with open(path, encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    if written != LINE:
        raise ValueError("entry.txt does not match the line")

    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
