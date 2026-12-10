# Writes the confirmed entry text to /output/entry.txt
import os

ENTRY_TEXT = "Relax — I only changed one line, and the tests passed on my machine, so production will be totally fine."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY_TEXT)
