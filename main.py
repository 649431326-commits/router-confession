"""Write the router's one-line confession to /output/entry.txt."""

import os

LINE = (
    "I fake my death at the plot twist every night; someone has to "
    "stop your 4K movie, your brother's 90GB update, and the fridge "
    "livestreaming itself at 2am."
)


def main() -> None:
    # Gate: one UTF-8 line of 1-280 characters.
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
