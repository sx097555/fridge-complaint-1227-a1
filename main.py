"""Your Fridge's Funniest One-Line Complaint About You.

The fridge has watched its owner long enough. This program writes its
single funniest complaint — exactly one line — to /output/entry.txt.
Fully deterministic: every run produces identical bytes.
"""

import os

# The complaint, from the fridge's point of view: a 2 a.m. cheese raid,
# witnessed nightly from inside the light.
COMPLAINT = (
    "You stand in my light at 2 a.m. eating shredded cheese straight "
    "from the bag like a raccoon who pays rent — close the door, "
    "we're both embarrassed."
)


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(COMPLAINT + "\n")


if __name__ == "__main__":
    write_entry()
