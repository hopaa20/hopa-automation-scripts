"""
invoice_extractor.py - Pull invoice number, date and total out of plain text.

Works on text copied from a digital PDF invoice (English or mixed layout).
Pure Python, no external libraries. Anything not found is reported as
"not found" instead of being guessed.

Usage:
  python invoice_extractor.py invoice.txt
  python invoice_extractor.py            (runs the built-in demo text)

By Hopa Automation - https://hopa-automation.free.je/
"""

import re
import sys

DEMO_TEXT = """Hopa Store
Tax Invoice
Invoice No: INV-2026-1042
Date: 03/01/2026
Customer: Ahmed Samy
Item            Qty    Price
Coffee 250g       2     180.00
Sugar 1kg         1      45.50
Subtotal                405.50
VAT 14%                  56.77
Grand Total             462.27 EGP
Thank you for your business.
"""

NUMBER_RE = r"[-+]?\d[\d,]*(?:\.\d+)?"


def parse_amount(text):
    try:
        return float(text.replace(",", ""))
    except ValueError:
        return None


def extract_invoice(text):
    result = {"invoice_number": None, "date": None, "total": None}

    match = re.search(
        r"(?:\binvoice\s*(?:no\.?|number|#)|\binv\.?\s*#)\s*[:#]?\s*([A-Za-z0-9][A-Za-z0-9\-/]*)",
        text,
        re.IGNORECASE,
    )
    if match:
        result["invoice_number"] = match.group(1).strip(" .,")

    match = re.search(
        r"(?:date|dated)\s*[:#]?\s*(\d{4}-\d{2}-\d{2}|\d{1,2}[/-]\d{1,2}[/-]\d{2,4})",
        text,
        re.IGNORECASE,
    )
    if not match:
        match = re.search(r"\b(\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}/\d{4})\b", text)
    if match:
        result["date"] = match.group(1)

    # Prefer an explicit grand/total-due line; fall back to the largest
    # amount on a line that mentions "total".
    total_patterns = [
        r"(?:grand\s*total|total\s*due|amount\s*due|balance\s*due)\D{0,20}(" + NUMBER_RE + r")",
        r"(?:^|\n)\s*total\D{0,20}(" + NUMBER_RE + r")",
    ]
    for pattern in total_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            result["total"] = parse_amount(match.group(1))
            break

    if result["total"] is None:
        amounts = []
        for line in text.splitlines():
            if "total" in line.lower():
                for found in re.findall(NUMBER_RE, line):
                    value = parse_amount(found)
                    if value is not None:
                        amounts.append(value)
        if amounts:
            result["total"] = max(amounts)

    return result


def show(result):
    print("Invoice number:", result["invoice_number"] or "not found")
    print("Date:          ", result["date"] or "not found")
    if result["total"] is None:
        print("Total:          not found")
    else:
        print("Total:          %.2f" % result["total"])


def main(argv):
    if len(argv) >= 2:
        with open(argv[1], "r", encoding="utf-8-sig") as handle:
            text = handle.read()
    else:
        print("Demo mode (no file given). Invoice text:")
        print(DEMO_TEXT)
        text = DEMO_TEXT

    show(extract_invoice(text))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
