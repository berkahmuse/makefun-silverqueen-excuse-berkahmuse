#!/usr/bin/env python3
"""Write one short, believable excuse for being late.

Voice: a dry, self-deprecating text to a boss. The joke is the contrast
between getting ready fast and then losing twenty minutes to the phone
the message itself is being sent from.
"""

import os

EXCUSE = (
    "Sorry, running late: I was ready in 10 minutes, then spent 20 "
    "looking for the phone I'm texting you on."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
