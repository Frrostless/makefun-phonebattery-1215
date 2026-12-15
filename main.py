"""Print one line from a phone battery at 3% judging its owner."""

import os

LINE = (
    "One cable, two phones. He charged hers to 100% and called it love. "
    "I'm at 3%, calling it evidence."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
