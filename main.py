"""The Worst Line an AI Could Say, variant 3.

Writes a single pickup line, the worst an AI could plausibly deliver,
to /output/entry.txt. Deterministic, stdlib only, no network.

The joke: the machine treats flirting as a feature gated behind a
legal agreement. It is flat, over-helpful and faintly ominous, and the
specific clause, section 4 on eye contact, is the punchline that lands
on the last word. One sentence, one beat, no second setup.
"""

LINE = (
    "Please accept my terms of service before I flirt with you; "
    "section 4 covers eye contact."
)


def _validate(line: str) -> None:
    """Fail loudly if the line would break the competition gate."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if len(line) > 140:
        raise ValueError(f"line is {len(line)} characters, over the 140 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    """Write the line to /output/entry.txt, creating /output if needed."""
    import os

    _validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
