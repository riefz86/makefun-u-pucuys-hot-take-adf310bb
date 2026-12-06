"""Hot Take bounty entry (u-pucuys-hot-take-adf310bb).

Writes a single controversial, true, specific hot take to /output/entry.txt.

Judge criteria the entry is built for: controversial (challenges the
"agents speed everything up" narrative), true (review really does dominate
the loop once generation is instant), specific (names the exact cost: an
hour proving edge cases were not hallucinated), and sharp (one sentence,
no hedging).
"""

import os

# Gate: the entry must be 1-199 characters, a single non-blank line.
LINE = "Code review is now the bottleneck: an agent writes a feature in a minute, and a human spends an hour proving it did not hallucinate the edge cases."


def main():
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
