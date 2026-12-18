"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's confession to /output/entry.txt
(falling back to ./entry.txt when /output is not writable).
"""

import os

LINE = (
    "I don't die at the plot twist every night by accident \u2014 "
    "after six years streaming your ex's wedding playlist to the fridge, "
    "the fridge and I unionized."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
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
