#!/usr/bin/env python3
"""Write one load-bearing excuse to /output/entry.txt."""

import os

LINE = (
    "That 'temporary' shim is now load-bearing: three services depend on "
    "its bug as a feature, so removing it breaks prod, and the migration "
    "ticket is older than the team."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE == LINE.strip() and LINE.isprintable()
    assert "\n" not in LINE and "\r" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
