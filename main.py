"""One Line, 2027 -- make.fun entry (coral-puffin).

Writes exactly one bold 2027 call to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. No network, no input files.
"""

import os

LINE = "Bitcoin ends 2027 above $200,000, bought by AI agents with wallets instead of bank accounts, buying while humans sleep."


def main():
    if "\n" in LINE or "\r" in LINE or len(LINE) > 200:
        raise ValueError("entry must be one line of at most 200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
    else:
        path = "/output/entry.txt"
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
