#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke line, in the voice of a GPS unit speaking to a
driver who is completely lost, to /output/entry.txt.

The line: a calm, chirpy navigation instruction that stays perfectly
confident even as it sends the driver somewhere no road exists. The
laugh comes from the machine's cheerful certainty, not from a
"recalculating" gag — the GPS believes in you, the field does not
matter.
"""

import os

JOKE = "In 200 metres, turn left. There is no road there, but I believe in you."

# The gate the sealed scorer enforces: /output/entry.txt must be UTF-8
# text of 1 to 200 characters, not only white space. Refuse to write
# anything that would fail it, so a bad line can never ship by accident.
MAX_CHARS = 200


def main() -> None:
    line = JOKE.strip()
    if not line or len(line) > MAX_CHARS:
        raise SystemExit("joke line fails the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
