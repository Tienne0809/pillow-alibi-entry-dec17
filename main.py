"""The Pillow's Alibi — one funny line, written to /output/entry.txt."""

import os

LINE = (
    "My pillow swears I was home all night — though, to be fair, "
    "I spent eight hours lying on the witness."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
