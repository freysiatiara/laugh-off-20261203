"""One-line entry for The One-Line Laugh-Off.

Writes a single funny line to /output/entry.txt.
Standard library only; no network, no temp files.
"""

import os

LINE = "I asked the barista for something strong; she handed me her resignation letter."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
