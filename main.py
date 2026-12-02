"""One-liner entry: Apakah semua air sama? (make.fun).

Writes a single line of Indonesian text answering whether all water
is the same, and why, to entry.txt in the output directory.
"""

import os

LINE = "Tidak, air mendidih dituang ke gelas plastik gelasnya menciut, ke gelas kaca gelasnya berembun \u2014 airnya sama, korbannya beda."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
