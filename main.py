"""Why the README only says it works on my machine.

Because the fix never made it into the repository: it lives as a
quiet patch inside node_modules on one laptop, uncommitted and
undocumented. The confession below is kept in a single constant
and written out verbatim — reproducing it is, admittedly, the
whole problem.
"""

import os

EXCUSE = (
    "It works on my machine because I quietly patched the library "
    "inside node_modules, committed none of it, and now even I "
    "can't reproduce me."
)


assert len(EXCUSE) <= 280, "the excuse must fit the 280-character cap"


def main():
    """Write the excuse to /output/entry.txt as UTF-8, nothing added."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
