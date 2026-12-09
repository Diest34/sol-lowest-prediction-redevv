#!/usr/bin/env python3
"""SOL 24-hour lowest-price call — make.fun bounty entry.

Program: writes one line to /output/entry.txt — a single predicted lowest
SOL price in USD for the next 24 hours, plus a short reason why.

The call (researched 9 Dec 2026, ~15:16 WIB, from CoinGecko):
  SOL $60.02, 24h range $58.63-$61.09 (+0.9%), 7d -17.5% from $70.46
  (3 Dec) with the 7d low $56.57 (6 Dec), 30d -29.8%, BTC $48,098,
  SOL 24h volume ~$2.65B. The call breaks the Dec 6 weekly low: the
  -17.5% weekly slide resumes and prints a new weekly low under it.

Runs offline: the prediction is baked in as a constant, no network.
Python 3.13 stdlib only. Default output dir is /output (override with
MAKEFUN_OUTPUT_DIR for local runs).
"""

import os
import sys

# The entry line: one exact price (2 decimals) + one concrete reason.
# 115 characters, one line, one $-price — inside the 1-180 char gate.
PREDICTION = (
    "SOL's 24h low: $55.47 \u2014 the -17.5% weekly slide breaks the Dec 6 "
    "low as BTC weakness drags SOL to a new weekly low."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")
    print(PREDICTION)
    return 0


if __name__ == "__main__":
    sys.exit(main())
