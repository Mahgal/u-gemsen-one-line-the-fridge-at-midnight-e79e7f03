"""One Line: The Fridge at Midnight.

The joke is a conspiracy of politeness: neither party will admit what is
happening. It avoids the stock fridge moves (sad light, snack raid, diet
vow) and lands the twist on the cake, which has clearly been negotiated
with before.
"""

import os

LINE = (
    "At midnight the fridge and I keep up appearances: I pretend I'm only "
    "checking, and it pretends the cake was already missing that slice."
)


def main():
    assert 1 <= len(LINE) <= 280 and LINE.count(".") == 1  # one sentence
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
