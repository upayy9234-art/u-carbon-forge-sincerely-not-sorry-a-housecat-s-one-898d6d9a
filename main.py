"""Write one housecat apology to /output/entry.txt.

The bounty gate accepts UTF-8 text of 1 to 200 characters that is
not only white space, and the judge compares single sentences: a
housecat apologising for knocking a full cup of coffee onto a
keyboard, with no genuine regret anywhere in it.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200

APOLOGY = (
    "Sorry I knocked your full cup of coffee onto the keyboard "
    "— you parked it in a whisker-approved walkway, "
    "and nobody asked my hips."
)


def check(text: str) -> None:
    """Refuse to write anything the gate or the judge would reject."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over {MAX_CHARS}")
    text.encode("utf-8")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one single sentence")
    lowered = text.lower()
    for word in ("coffee", "keyboard"):
        if word not in lowered:
            raise ValueError(f"entry must mention the {word}")


def main() -> None:
    check(APOLOGY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(APOLOGY, encoding="utf-8")


if __name__ == "__main__":
    main()
