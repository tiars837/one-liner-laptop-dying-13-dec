"""The funniest one-line thing a laptop says before dying.

Writes the line to entry.txt inside the output directory (/output by
default; an optional first argument overrides it for local testing).
The grader mounts the output directory, so this clears only the
contents of the directory, never the directory itself.
"""

import os
import sys

LINE = "Screen flickering, 1% left \u2014 and I'm spending it judging your life choices."
ENTRY_NAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def clear_contents(directory):
    """Remove everything inside directory, leaving the directory itself."""
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            clear_contents(path)
            os.rmdir(path)
        else:
            os.remove(path)


def verify(target):
    """Read the entry back and check it against the gate: 1-120 characters."""
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise SystemExit("entry.txt does not match the intended line")
    if not 1 <= len(written) <= 120:
        raise SystemExit("entry.txt is outside the 1-120 character gate")
    if not written.strip():
        raise SystemExit("entry.txt is only white space")
    return len(written)


def main(argv):
    output_dir = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT_DIR
    os.makedirs(output_dir, exist_ok=True)
    clear_contents(output_dir)
    target = os.path.join(output_dir, ENTRY_NAME)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    length = verify(target)
    print(f"wrote {target}: {length} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
