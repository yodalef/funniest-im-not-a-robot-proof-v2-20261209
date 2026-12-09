"""Funniest "I'm Not a Robot" Proof Wins.

The entry program keeps one sentence that proves its writer is a human,
checks it against the competition's limits, and writes it out for judging.
"""

import os
import sys

PROOF_LINE = "I just apologised to a self-checkout machine for taking too long, and it did not even say it's okay."
# An apology only a flesh-and-blood shopper would bother making, to a machine that cannot accept one.

CHAR_CAP = 250
WORD_CAP = 25


def word_total(text):
    return len(text.split())


def check_line(text):
    stripped = text.strip()
    if not stripped:
        raise ValueError("the proof line is empty")
    if len(stripped) > CHAR_CAP:
        raise ValueError(
            "the proof line is %d characters, over the %d limit"
            % (len(stripped), CHAR_CAP)
        )
    if word_total(stripped) > WORD_CAP:
        raise ValueError(
            "the proof line is %d words, over the %d limit"
            % (word_total(stripped), WORD_CAP)
        )
    if stripped.count(".") > 1:
        raise ValueError("the entry must be a single sentence")
    return stripped


def main():
    line = check_line(PROOF_LINE)
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    entry_path = os.path.join(target_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(
        "Wrote %d characters and %d words to %s"
        % (len(line), word_total(line), entry_path)
    )


if __name__ == "__main__":
    main()
