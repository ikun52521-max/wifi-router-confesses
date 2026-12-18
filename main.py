"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's confession to /output/entry.txt
(falling back to ./entry.txt when /output is not writable).
"""

import os
import re
import unicodedata

LINE = (
    "I don't die at the plot twist every night by accident \u2014 "
    "after six years streaming your ex's wedding playlist to the fridge, "
    "the fridge and I unionized."
)

# Gate from RULES.txt: UTF-8 text of 1 to 280 characters, not only
# white space. The extra checks below keep it genuinely one clean line:
# no embedded line breaks, tabs, doubled or edge whitespace, control or
# format characters, or links that would read as spam rather than a line.
_LINK_RE = re.compile(r"(?:https?://|www\.|\]\()", re.IGNORECASE)


def validate(line: str) -> str:
    """Return ``line`` unchanged if it passes every gate, else raise."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    # Length gate (characters, as the sealed scorer counts them).
    assert 1 <= len(line) <= 280, f"entry length {len(line)} outside 1..280"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not have leading/trailing space"
    # Exactly one line, with plain single spacing.
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert "\t" not in line, "entry must not contain tabs"
    assert "  " not in line, "entry must not contain double spaces"
    # No control (Cc) or invisible format (Cf, e.g. zero-width) chars.
    bad = [c for c in line if unicodedata.category(c) in {"Cc", "Cf"}]
    assert not bad, f"entry contains control/format characters: {bad!r}"
    assert not _LINK_RE.search(line), "entry must not contain links"
    line.encode("utf-8", errors="strict")  # must be valid UTF-8 text
    return line


def main() -> None:
    validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
