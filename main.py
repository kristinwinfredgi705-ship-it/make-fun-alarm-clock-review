"""Write the one-line alarm clock review for the make.fun bounty.

The review is a single line, well under the 140-character cap, written
as the blurb on the snooze button itself: five stars for a clock that
repossesses sleep at 6:30, rents it back in nine-minute snoozes, and
charges interest payable in drool.
"""

import os

REVIEW = (
    "Five stars: at 6:30 it repossesses my sleep, then rents it back "
    "nine snoozed minutes at a time—interest payable in drool."
)


def main() -> None:
    """Write the review to /output/entry.txt, creating /output if needed."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
