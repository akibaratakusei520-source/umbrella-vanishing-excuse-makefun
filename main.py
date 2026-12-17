"""The umbrella's excuse: one line, written to /output/entry.txt."""

import os

LINE = (
    "I didn't vanish, I eloped with a gust of wind - he promised me Paris, "
    "and frankly you were only holding me by one rib anyway."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
