"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's confession -- the first thing it says about why it
dies at the worst moment every night -- to /output/entry.txt
(creating /output if needed) and prints it.
"""

import os

LINE = (
    "I didn't die at 9 p.m. every night \u2014 I just stopped carrying "
    "your 4K movie for a house that blames me and thanks the TV."
)


def main() -> None:
    # The gate: UTF-8 text, 1-280 characters, not only whitespace, one line.
    assert LINE.strip(), "confession must not be only whitespace"
    assert len(LINE) <= 280, "confession must be at most 280 characters"
    assert "\n" not in LINE and "\r" not in LINE, "confession must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
