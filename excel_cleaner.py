"""
excel_cleaner.py - Clean a CSV file with pure Python (no external libraries).

What it does:
  - trims extra spaces from every cell
  - removes fully empty rows
  - removes duplicate rows (keeps the first copy)

Usage:
  python excel_cleaner.py input.csv output.csv
  python excel_cleaner.py            (runs the built-in demo data)

By Hopa Automation - https://hopa-automation.free.je/
"""

import csv
import io
import sys

DEMO_CSV = """name , city , amount
 Ahmed , Cairo , 150
Sara,Alex,200

Ahmed,Cairo,150
 Mona , Giza , 300
Sara,Alex,200
"""


def clean_rows(rows):
    """Return (cleaned_rows, stats) from a list of row lists."""
    cleaned = []
    seen = set()
    empty_removed = 0
    duplicates_removed = 0
    cells_trimmed = 0

    for row in rows:
        trimmed = []
        for cell in row:
            new_cell = cell.strip()
            if new_cell != cell:
                cells_trimmed += 1
            trimmed.append(new_cell)

        if not any(trimmed):
            empty_removed += 1
            continue

        key = tuple(trimmed)
        if key in seen:
            duplicates_removed += 1
            continue
        seen.add(key)
        cleaned.append(trimmed)

    stats = {
        "rows_in": len(rows),
        "rows_out": len(cleaned),
        "empty_removed": empty_removed,
        "duplicates_removed": duplicates_removed,
        "cells_trimmed": cells_trimmed,
    }
    return cleaned, stats


def clean_csv_text(text):
    rows = list(csv.reader(io.StringIO(text)))
    return clean_rows(rows)


def rows_to_csv_text(rows):
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerows(rows)
    return buffer.getvalue()


def main(argv):
    if len(argv) >= 3:
        with open(argv[1], "r", encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.reader(handle))
        cleaned, stats = clean_rows(rows)
        with open(argv[2], "w", encoding="utf-8", newline="") as handle:
            csv.writer(handle, lineterminator="\n").writerows(cleaned)
        print("Cleaned file written to:", argv[2])
    else:
        print("Demo mode (no file given). Input:")
        print(DEMO_CSV)
        cleaned, stats = clean_csv_text(DEMO_CSV)
        print("Cleaned output:")
        print(rows_to_csv_text(cleaned))

    print("Rows in:            ", stats["rows_in"])
    print("Rows out:           ", stats["rows_out"])
    print("Empty rows removed: ", stats["empty_removed"])
    print("Duplicates removed: ", stats["duplicates_removed"])
    print("Cells trimmed:      ", stats["cells_trimmed"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
