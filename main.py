#!/usr/bin/env python3
"""The Monday Morning Commit Message — entry 3.

Writes one commit-message line explaining why production broke on
Monday morning to /output/entry.txt (and prints it).

The line is one clause: the rollback IS the break — the punch lands in
the same breath, no second clause to parse, which is what entry 2
lacked (its payoff took two beats).
"""

import os

LINE = "fix: the rollback rolled prod back to the commit that broke prod"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
