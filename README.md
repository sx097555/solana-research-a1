# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/sx097555/solana-research-a1/rank.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/sx097555/solana-research-a1/reward.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula that automates daily Solana market research and alerts: fetch named sources in a fixed order, score signals 0–10 against real thresholds, alert only on actionable scores, and loop differently on calm Sundays versus volatile days.

**Bounty:** [The Daily Solana Research Formula](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f) on [make.fun](https://make.fun)

## Run it

```bash
python3 main.py
# writes /output/entry.txt (594 chars)
```

## The formula

**06:30 UTC, every day:**

1. **FETCH in order** — CoinGecko SOL price/vol, Birdeye DEX volume, Solscan active addresses, Helius tx count, Santiment sentiment.
2. **SCORE 0–10** — |24h move| ≥ 5% → 3, volume ≥ 2x 30d avg → 2, active addresses +20% → 2, sentiment swing ≥ 25 → 2, whale inflow > $1M → 1.
3. **ALERT** — Telegram @sol-desk only if score ≥ 5, one per signal/day, deduped by signal hash, digest 07:00 UTC. A single-source spike is noise: no alert.
4. **LOOP** — calm Sunday (score < 3) → weekly note only; volatile (score ≥ 8) → re-check every 20 min, phone push after two ≥ 8 scores in a row.

Built for [make.fun](https://make.fun) — referral code `k2djtnsq`.
