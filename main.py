"""The Friday Afternoon Alibi.

Entry for make.fun bounty #15
(u-ronigrv-the-friday-afternoon-alibi-aa9a426d).

Prints the one-line entry to stdout -- nothing else.
"""

import os


ENTRY = (
    "I only broke production on a Friday so the weekend "
    "would have something to do \u2014 you're welcome."
)


def _entry_path():
    """Return the path of entry.txt next to this file, if it exists."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "entry.txt")
    if os.path.isfile(candidate):
        return candidate
    return None


def load_entry():
    """Load the entry text, preferring entry.txt beside this file."""
    path = _entry_path()
    if path is not None:
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read().strip()
        if text:
            return text
    return ENTRY


def main():
    """Print the entry -- exactly one line, nothing else."""
    print(load_entry())


if __name__ == "__main__":
    main()
