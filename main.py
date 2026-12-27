"""Two Drops Left (r3): one passive-aggressive coffee-machine note.

The line turns the two drops into a "rumor of coffee" -- the polite sting is
that whoever left them did not leave coffee, only gossip about coffee -- and
closes by assigning the rumor's author the next pot. 138 of 180 characters.
"""

import os

NOTE = (
    "Two drops is not 'some left,' it's a rumor of coffee — so I brewed "
    "a fresh pot. Whoever started the rumor, please also start the next pot."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
