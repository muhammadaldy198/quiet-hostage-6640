"""Alarm clock, hostage mechanism.

Counting paw-on-bell guards round one at 604/5782.
This changes the joke class: the cat does not
muffle the alarm, it takes it hostage over the
fishbowl while the goldfish screams. Victim,
transgression, second cat covering its ears.
"""

import os
import shutil


def main() -> None:
    """Copy the gated image to the output path."""
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")


if __name__ == "__main__":
    main()
