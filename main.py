"""Hot Take entry for make.fun bounty u-pucuys-hot-take-adf310bb.

The bounty asks for one line, 1 to 199 characters: the most controversial
but true take on AI coding agents, stated as a single unhedged sentence.
An AI judge compares lines two at a time in private blind rounds, weighing
how controversial the claim is, whether it holds up as true, how specific
it is, and how sharply it is phrased.

Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters, not
only whitespace. This program asserts those conditions before writing.
"""

import os

LINE = (
    "Code review is now the bottleneck: an agent writes a feature in a "
    "minute, and a human spends an hour proving it did not hallucinate "
    "the edge cases."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry must be 1 to 199 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
