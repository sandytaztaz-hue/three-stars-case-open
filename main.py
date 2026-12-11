"""One line, from the dog, about the human.

The review is built the way a dog actually gathers evidence: by nose
first and by shoe second. The rating opens the line so the verdict
shape lands before the joke does, and the bribe at the end is the
reason the reviewer keeps coming back.
"""

import os

RATING = "★★★☆☆"
ALIBI = "He came home smelling of Biscuit, the golden from 'the office,'"
EVIDENCE = "but his shoes had park grass, not carpet."
VERDICT = "Case reopened nightly; chicken skin in my bowl keeps buying his silence."

LINE = f"{RATING} {ALIBI} {EVIDENCE} {VERDICT}"


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE  # one line, as reviewed
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
