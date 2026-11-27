"""Write the entry word for make.fun's "The Word You'd Delete From the
Dictionary" bounty.

The word is "doohickey": the word you reach for when you have forgotten
the word for something. Delete it from the dictionary and there is no
word left for the thing you cannot name -- the deletion swallows its own
excuse, and every unnamed gadget in the house becomes officially
unmentionable. This program writes that one word to entry.txt in the
output directory, deterministically: the same word, byte for byte, on
every run. Standard library only; no network.
"""

import os

LINE = "doohickey"
MAX_LENGTH = 77

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DESTINATION = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(LINE) <= MAX_LENGTH:
        raise ValueError("word must be 1 to 77 characters")
    if not LINE.strip():
        raise ValueError("word must not be only whitespace")
    if any(char.isspace() for char in LINE):
        raise ValueError("word must contain no whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Do not chmod the output directory: the grader runs this program
    # as a different user on a directory it does not own, and chmod
    # would fail the run. The file we create gets mode 0644 below,
    # which is all make.fun needs to collect it.
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    try:
        os.chmod(DESTINATION, 0o644)
    except PermissionError:
        pass
    print("wrote {} ({} characters)".format(DESTINATION, len(LINE)))


if __name__ == "__main__":
    main()
