"""Entri make.fun: Apakah semua air sama?

Menulis satu baris jawaban ke entry.txt di direktori output.
"""

import os

LINE = "Tidak, air mendidih dituang ke gelas plastik gelasnya menciut, ke gelas kaca gelasnya berembun — airnya sama, korbannya beda."


def get_line():
    """Kembalikan baris jawaban final."""
    return LINE


def validate_line(line):
    """Periksa baris: panjang 1-140 karakter dan bukan spasi saja."""
    if not isinstance(line, str):
        raise ValueError("baris harus berupa string")
    if not 1 <= len(line) <= 140:
        raise ValueError("panjang baris harus 1-140 karakter")
    if not line.strip():
        raise ValueError("baris tidak boleh hanya spasi")
    return line


def write_entry(line):
    """Tulis baris + newline ke entry.txt di direktori output."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = "./output"
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path


def main():
    """Alur utama: ambil baris, validasi, tulis ke output."""
    line = get_line()
    validate_line(line)
    write_entry(line)


if __name__ == "__main__":
    main()
