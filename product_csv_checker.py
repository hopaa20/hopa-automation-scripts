"""
product_csv_checker.py - Check a store product CSV before import.

Flags, row by row:
  - duplicate SKU
  - missing SKU or title
  - missing, zero, negative or non-numeric price

Expected header (case-insensitive): SKU, Title (or Name), Price
Pure Python, no external libraries. Missing data is flagged, never invented.

Usage:
  python product_csv_checker.py products.csv
  python product_csv_checker.py          (runs the built-in demo data)

By Hopa Automation - https://hopa-automation.free.je/
"""

import csv
import io
import sys

DEMO_CSV = """SKU,Title,Price
CF-250,Coffee 250g,180
SG-100,Sugar 1kg,45.5
CF-250,Coffee 250g (copy),180
TE-050,Tea 50 bags,
HN-500,Honey 500g,0
,No SKU product,99
OL-750,Olive Oil 750ml,abc
RC-100,Rice 1kg,60
"""


def find_column(header, names):
    lowered = [cell.strip().lower() for cell in header]
    for name in names:
        if name in lowered:
            return lowered.index(name)
    return None


def check_products(rows):
    """rows includes the header row. Returns (issues, stats).

    issues is a list of (row_number, sku, [problem, ...]); row_number is
    1-based counting the header as row 1, like a spreadsheet.
    """
    if not rows:
        return [], {"products": 0, "flagged": 0, "duplicate_skus": 0}

    header = rows[0]
    sku_col = find_column(header, ["sku", "code", "product code"])
    title_col = find_column(header, ["title", "name", "product name"])
    price_col = find_column(header, ["price", "regular price", "sale price"])

    issues = []
    seen_skus = {}
    duplicate_skus = 0
    products = 0

    for index, row in enumerate(rows[1:], start=2):
        if not any(cell.strip() for cell in row):
            continue
        products += 1
        problems = []

        def cell(col):
            if col is None or col >= len(row):
                return ""
            return row[col].strip()

        sku = cell(sku_col)
        title = cell(title_col)
        price_text = cell(price_col)

        if not sku:
            problems.append("missing SKU")
        elif sku in seen_skus:
            problems.append("duplicate SKU (first seen on row %d)" % seen_skus[sku])
            duplicate_skus += 1
        else:
            seen_skus[sku] = index

        if title_col is not None and not title:
            problems.append("missing title")

        if price_col is None or price_text == "":
            problems.append("missing price")
        else:
            try:
                price = float(price_text.replace(",", ""))
            except ValueError:
                problems.append("price is not a number: %r" % price_text)
            else:
                if price == 0:
                    problems.append("price is zero")
                elif price < 0:
                    problems.append("price is negative")

        if problems:
            issues.append((index, sku or "-", problems))

    stats = {
        "products": products,
        "flagged": len(issues),
        "duplicate_skus": duplicate_skus,
    }
    return issues, stats


def main(argv):
    if len(argv) >= 2:
        with open(argv[1], "r", encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.reader(handle))
    else:
        print("Demo mode (no file given). Input:")
        print(DEMO_CSV)
        rows = list(csv.reader(io.StringIO(DEMO_CSV)))

    issues, stats = check_products(rows)
    if issues:
        print("Problems found:")
        for row_number, sku, problems in issues:
            print("  Row %d [%s]: %s" % (row_number, sku, "; ".join(problems)))
    else:
        print("No problems found. This file looks ready to import.")

    print("Products checked:", stats["products"])
    print("Rows flagged:    ", stats["flagged"])
    print("Duplicate SKUs:  ", stats["duplicate_skus"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
