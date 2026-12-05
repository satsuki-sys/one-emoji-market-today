#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt: the market today,
6 December 2026 — Bitcoin still down ~15% in 24 hours after breaking
$42,000 support, spot ETF outflows, forced long liquidations.
The market is melting. Deterministic: same output every run, no network.
"""

import os

EMOJI = "\U0001fae0"  # 🫠 MELTING FACE

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
