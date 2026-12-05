import os
import sys

LINE = "Bitcoin hits $150,871 in 2027: Friday's $53.5k-$41.7k flush liquidated $3.76B, and AI agents now sweep every dip, 41,700 x 3.618 = 150,871. Wrong if $41,700 breaks."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
