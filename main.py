"""make.fun entry: What You'd Do With Your Last $100.

Writes one line (at most 280 characters) saying what the entrant would
spend their last $100 on and why, to /output/entry.txt
(MAKEFUN_OUTPUT_DIR), and prints it exactly once. Deterministic,
stdlib only.
"""

import os

LINE = (
    "I'd spend my last $100 on a locksmith \u2014 being broke is bad enough "
    "without being locked out of your own apartment too."
)

# Gate for this mini: /output/entry.txt must be 1-280 UTF-8 characters,
# not only white space, and a single line.
MAX_CHARS = 280


def main():
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError("entry line does not fit the 1-280 character gate")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)
    # Verify what was written, so a silent short write cannot slip through.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry file does not match the entry line")
    print(LINE)


if __name__ == "__main__":
    main()
