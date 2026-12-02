#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun bounty entry.

Writes one 1-star review of Planet Earth to /output/entry.txt.
Gate: UTF-8 text, 1-159 characters.
"""
import os

LINE = "One star. I crossed an invisible line in the Pacific and lost a whole Tuesday \u2014 no refund, no apology, just Wednesday and jet lag."
# Mechanism: the International Date Line — cross it westward and a whole
# calendar day vanishes; the turn is the refund that never comes, just Wednesday.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
