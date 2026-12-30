"""
sales_report.py - Quick sales summary from a CSV file.

Expected header (case-insensitive): Product, Quantity, Price
  - Quantity column is optional (defaults to 1 per row).
  - "Amount" or "Total" can be used instead of Price (row amount).

Prints: total revenue, number of orders/rows, average order value,
best-selling product by revenue, and revenue per product.
Pure Python, no external libraries.

Usage:
  python sales_report.py sales.csv
  python sales_report.py             (runs the built-in demo data)

By Hopa Automation - https://hopa-automation.free.je/
"""

import csv
import io
import sys
from collections import defaultdict

DEMO_CSV = """Product,Quantity,Price
Coffee 250g,2,180
Sugar 1kg,1,45.5
Coffee 250g,1,180
Tea 50 bags,3,70
Honey 500g,1,320
Sugar 1kg,2,45.5
Coffee 250g,3,180
"""


def find_column(header, names):
    lowered = [cell.strip().lower() for cell in header]
    for name in names:
        if name in lowered:
            return lowered.index(name)
    return None


def to_number(text, default=None):
    try:
        return float(str(text).strip().replace(",", ""))
    except (ValueError, AttributeError):
        return default


def build_report(rows):
    if not rows:
        return None
    header = rows[0]
    product_col = find_column(header, ["product", "title", "name", "item"])
    qty_col = find_column(header, ["quantity", "qty", "units"])
    price_col = find_column(header, ["price", "unit price"])
    amount_col = find_column(header, ["amount", "total", "revenue"])

    if product_col is None or (price_col is None and amount_col is None):
        return None

    total = 0.0
    orders = 0
    units = 0.0
    revenue_by_product = defaultdict(float)
    units_by_product = defaultdict(float)
    skipped = 0

    for row in rows[1:]:
        if not any(cell.strip() for cell in row):
            continue

        def cell(col):
            if col is None or col >= len(row):
                return ""
            return row[col].strip()

        product = cell(product_col) or "(unnamed)"
        qty = to_number(cell(qty_col), 1.0) if qty_col is not None else 1.0
        if qty is None:
            qty = 1.0

        if amount_col is not None and cell(amount_col) != "":
            amount = to_number(cell(amount_col))
        else:
            price = to_number(cell(price_col))
            amount = None if price is None else price * qty

        if amount is None:
            skipped += 1
            continue

        orders += 1
        units += qty
        total += amount
        revenue_by_product[product] += amount
        units_by_product[product] += qty

    best_product = None
    if revenue_by_product:
        best_product = max(revenue_by_product, key=revenue_by_product.get)

    return {
        "total": total,
        "orders": orders,
        "units": units,
        "average_order": (total / orders) if orders else 0.0,
        "best_product": best_product,
        "best_revenue": revenue_by_product[best_product] if best_product else 0.0,
        "revenue_by_product": dict(revenue_by_product),
        "units_by_product": dict(units_by_product),
        "skipped": skipped,
    }


def main(argv):
    if len(argv) >= 2:
        with open(argv[1], "r", encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.reader(handle))
    else:
        print("Demo mode (no file given). Input:")
        print(DEMO_CSV)
        rows = list(csv.reader(io.StringIO(DEMO_CSV)))

    report = build_report(rows)
    if report is None:
        print("Could not find Product + Price/Amount columns in this CSV.")
        return 1

    print("Total revenue:    %.2f" % report["total"])
    print("Orders (rows):    %d" % report["orders"])
    print("Units sold:       %g" % report["units"])
    print("Average order:    %.2f" % report["average_order"])
    if report["best_product"]:
        print(
            "Best product:     %s (%.2f)"
            % (report["best_product"], report["best_revenue"])
        )
    if report["skipped"]:
        print("Rows skipped:     %d (missing price/amount)" % report["skipped"])

    print("\nRevenue by product:")
    ranked = sorted(
        report["revenue_by_product"].items(), key=lambda item: -item[1]
    )
    for product, revenue in ranked:
        print(
            "  %-20s %10.2f   (%g units)"
            % (product, revenue, report["units_by_product"][product])
        )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
