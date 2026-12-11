#!/usr/bin/env python3
"""Write the winning one-liner to /output/entry.txt.

Entry for make.fun bounty u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658:
the funniest last words of a laptop dying at 1% battery.
Deterministic, stdlib only, no network, writes exactly one file.
"""

import os

LINE = "I died the way I lived: overheating and full of tabs."

# The line is a dying declaration in the laptop's own voice: "the way I
# lived" frames overheating and a tab hoard as a whole laptop lifetime,
# so it reads as last words rather than a complaint about the moment.
# It avoids every stock angle in the brief (chargers, restarts, updates,
# saving work, the light at the end of the tunnel).


def main() -> None:
    # Gate: the bounty requires 1-120 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 120 and LINE.strip(), "line fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
