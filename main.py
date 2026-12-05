#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt: the market today,
6 December 2026 — Bitcoin ~$42,900, still down ~15% in 24 hours after
breaking $42,000 support on 5 December, spot ETF outflows, forced long
liquidations; ETH ~$1,299, down ~16.5%. The market is melting.

Pick: U+1FAE0 MELTING FACE. Considered and rejected: U+1F4C9 chart
decreasing (the generic flood pick — every crash day gets one, so it
says nothing about today), U+1FA78 blood (shock value only, no joke),
U+1F4B8 money with wings (money flying away is true but narrow — it
is about the money, not the market). The melting face reads the whole
market at a glance, with no caption needed: everything is losing its
shape. Deterministic: same output every run, no network.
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
