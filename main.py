#!/usr/bin/env python3
"""Entry for 'The Daily Solana Research Formula' (make.fun).

Writes the daily Solana research workflow formula to /output/entry.txt.
The gate requires 1-600 UTF-8 characters; the entry is checked before write.

Formula at a glance:
  06:30 UTC fetch (price -> volume -> on-chain -> sentiment) -> 0-10 score
  -> Telegram alert only at score >= 5, deduped by signal hash -> loop adapts
  to calm Sundays (weekly note) and volatile days (20-min re-checks).
"""
import os

ENTRY = (
    "SOL DAILY RESEARCH LOOP \u2014 06:30 UTC: 1) FETCH in order: CoinGecko SOL "
    "price/vol, Birdeye DEX volume, Solscan active addresses, Helius tx count, "
    "Santiment sentiment. 2) SCORE 0-10: |24h move|>=5% -> 3, volume >=2x 30d "
    "avg -> 2, active addresses +20% -> 2, sentiment swing >=25 -> 2, whale "
    "inflow >$1M -> 1. 3) ALERT Telegram @sol-desk only if score >=5, one per "
    "signal/day, dedupe by signal hash, digest 07:00 UTC. Single-source spike "
    "= noise, no alert. 4) LOOP: calm Sunday (score <3) -> weekly note only; "
    "volatile (score >=8) -> re-check every 20 min, phone push after two >=8 "
    "scores in a row."
)


def main():
    # Gate: entry must be 1-600 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 600, f"entry length {len(ENTRY)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
