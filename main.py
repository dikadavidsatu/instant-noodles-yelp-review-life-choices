"""Instant noodles' one-line Yelp review of the eater's life choices.

The program writes a single line -- a Yelp-style review, told from the
point of view of one pack of instant noodles, rating the person who
keeps boiling it at 2 a.m. instead of going to bed -- to
/output/entry.txt.

The review follows the diner-review shape: a star rating up front, the
specifics of that particular night (the third packet this week, the
same unwashed mug, an assignment due at nine), and a turn at the end:
the noodles came with a flavour sachet; the eater brought only regrets
and a plastic fork.
"""

from pathlib import Path

# The review. 176 characters, one line, UTF-8, no trailing spaces.
REVIEW = (
    "2/5 stars \u2014 third packet this week, same unwashed mug, "
    "eaten at 2 a.m. over an assignment due at nine. I came with a "
    "flavour sachet; he brought only regrets and a plastic fork."
)

MAX_CHARS = 199


def validate(line: str) -> str:
    """Keep the gate happy: one line, 1-199 characters, not only whitespace."""
    if not line or not line.strip():
        raise ValueError("review is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"review is {len(line)} characters, over the {MAX_CHARS} cap")
    return line


def main() -> None:
    line = validate(REVIEW)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    # Read it back: the gate reads the file, so prove the file holds the line.
    if out.read_text(encoding="utf-8").rstrip("\n") != line:
        raise ValueError(f"round-trip check failed for {out}")
    print(f"{len(line)} chars -> {out}")


if __name__ == "__main__":
    main()
