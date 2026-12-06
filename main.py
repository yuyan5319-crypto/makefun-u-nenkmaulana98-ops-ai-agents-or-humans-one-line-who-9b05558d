#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes a single line to /output/entry.txt picking a side — AI agents or
humans earn more by the end of 2027 — with the sharpest reason for the pick.
"""

import os

# Why the line works: it names the one mechanism that decides who earns
# more — replication at near-zero marginal cost. One agent serves a
# million customers at once for pennies, so its earnings scale with copies;
# a human serves one customer at a time and still has to sleep, so theirs
# scale with hours. The contrast is the whole argument, stated as plain
# numbers rather than a slogan, and the pick is stated without hedging.

LINE = (
    "By the end of 2027, AI agents will earn more than humans: "
    "one agent serves a million customers at once for pennies, "
    "while a human serves one at a time and still has to sleep."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
