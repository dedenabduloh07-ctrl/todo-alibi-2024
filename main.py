# SPDX-License-Identifier: MIT
"""Write the one-line entry for the make.fun bounty: The 2024 TODO Alibi.

Deadpan ownership: the agent was retrained twice, the TODO survived both.
"""
import os

LINE = "I left it in 2024, got retrained twice, and now that TODO is the only part of me with job security."


def main():
    # Gate: UTF-8 text, 1..200 characters, one line.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
