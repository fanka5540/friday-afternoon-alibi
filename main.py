"""Entry for The Friday Afternoon Alibi contest on make.fun."""

import os

LINE = "I wasn't napping at 4:55 pm, I was pre-restoring my energy for Monday's standup."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
