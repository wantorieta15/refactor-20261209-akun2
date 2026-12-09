"""Refactor entry, Akun 2: one commit line after touching 214 files."""

import os

# One line, 129 chars: the joke is the understatement.
COMMIT = (
    "refactor: renamed one variable, touched "
    "214 files, moved 9,412 lines, broke 0 "
    "tests I ran. self-reviewed, self-approved. ship it."
)


def write_entry():
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    entry_path = os.path.join(target_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(COMMIT + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    write_entry()
