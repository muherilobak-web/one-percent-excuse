# One Percent Excuse — a laptop's final word at one percent battery.
"""Writes the entry line deterministically to the output file.

Stdlib only. No randomness, no clock, no network, no files read.
Respects MAKEFUN_OUTPUT_DIR when set; otherwise tries /output,
then ./output, then the current directory.
"""

import os
import sys

LINE = "I have watched you open forty tabs; my last one percent is my resignation letter."


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    for candidate in ("/output", "output", "."):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write_probe")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return "."


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
