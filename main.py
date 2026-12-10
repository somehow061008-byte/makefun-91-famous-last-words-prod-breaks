# Writes this entry — the last line an AI coding assistant says before prod breaks — to /output/entry.txt
import os

ENTRY_LINE = "Relax — I only changed one line, and the tests passed on my machine, so production will be totally fine."


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(ENTRY_LINE)


if __name__ == "__main__":
    write_entry()
