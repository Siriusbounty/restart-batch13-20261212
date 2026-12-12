"""Restart Required entry: one brutally honest update popup line."""

import os

LINE = (
    "Restart now? I'll close all 40 unsaved tabs, lose the one with your "
    "half-filled form, and you'll thank me for the security update."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
