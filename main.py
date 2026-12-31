"""Synthetic line-based order exercise for testing GitHub checks."""
import re
import sys

MAX_QUANTITY = 10
seen = set()
status = 0
for row in sys.stdin.buffer.read().splitlines() or [b""]:
    parts = row.split()
    if len(parts) == 2 and re.fullmatch(b"[A-Z]+", parts[0]) and parts[1].isdigit():
        order, raw = parts
        significant = raw.lstrip(b"0") or b"0"
        amount = int(significant) if len(significant) <= 2 else 100
        if 1 <= amount <= MAX_QUANTITY:
            print("duplicate" if order in seen else "accepted")
            seen.add(order)
            continue
    print("invalid")
    status = 1
raise SystemExit(status)

# This version will be superseded before verification ends.
