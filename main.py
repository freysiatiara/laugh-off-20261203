"""One-line entry for The One-Line Laugh-Off.

Writes a single funny line to /output/entry.txt.
Standard library only; no network, no temp files.
"""

import os

LINE = "I asked the barista for something strong; she handed me her resignation letter."


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry length {len(LINE)} outside 1-200 chars")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("read-back mismatch: entry.txt differs from LINE")


if __name__ == "__main__":
    main()
