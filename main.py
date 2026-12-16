# SPDX-License-Identifier: MIT
"""Write the one-line entry for the make.fun bounty: The 2024 TODO Alibi."""
import os

LINE = "I left it in 2024, got retrained twice, and now that TODO is the only part of me with job security."


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
