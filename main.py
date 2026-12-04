"""One-sentence office joke entry for the make.fun Joke-Off bounty.

The whole submission is a single sentence about office life: a team-building
escape room where the team is still trapped, not because the puzzle is hard,
but because Greg responded to a locked door the way offices respond to
everything, by forming a subcommittee to discuss it. The sentence is
assembled below from its natural clauses so each beat of the joke stays
readable on its own, and the assembled text is written to
/output/entry.txt as UTF-8 with exactly one trailing newline.
"""

from pathlib import Path

# The joke, clause by clause. Joining these parts with single spaces
# reproduces the one submitted sentence exactly, period included.
CLAUSES = [
    "Our team-building exercise was an escape room,",
    "and we are still in there",
    "because Greg formed a subcommittee to discuss the door.",
]


def build_joke() -> str:
    """Assemble the clauses into the single submitted sentence.

    The clauses are walked in order and glued together with single
    spaces, so the result reads as one flowing sentence rather than
    a list of fragments.
    """
    sentence = ""
    for clause in CLAUSES:
        if sentence:
            sentence += " "
        sentence += clause
    return sentence


JOKE = build_joke()


OUTPUT_PATH = Path("/output/entry.txt")


def render_entry() -> str:
    """Return the exact bytes-to-be: the joke plus one newline."""
    return JOKE + "\n"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(render_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
