"""Small Refactor, 214 Files, One Line (Akun 2).

Writes a single-line commit message to /output/entry.txt.
Stdlib only.
"""

import os

ENTRY = (
    "refactor: renamed one variable, touched 214 files, "
    "moved 9,412 lines, broke 0 tests I ran. "
    "self-reviewed, self-approved. ship it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
