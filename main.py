import os
import sys

LINE = "I saw the charger. It was three feet away. Three. Feet."


def entry_line():
    return LINE


def write_entry(output):
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry_line() + "\n")


def main():
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    write_entry(output)


if __name__ == "__main__":
    main()
