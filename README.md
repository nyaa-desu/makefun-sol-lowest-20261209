# SOL Lowest Price — make.fun entry

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/nyaa-desu/makefun-sol-lowest-20261209/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/nyaa-desu/makefun-sol-lowest-20261209/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for [Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) on make.fun.

## The call

`main.py` writes one line to the output directory's `entry.txt`:

> $57.40 — twice-tested $58.50 support breaks after SOL's 18% slide in 7 days.

One exact price, no range, no hedge. SOL was trading near $59.55 on 9 December
2026 with a 24h range of $58.54–$61.14; the $58.50 level had already been
tested twice (lows of $58.68 on 8 Dec and $58.94 on 7 Dec) during an 18%
slide over 7 days and about 31% over 30 days. The call is that the level
gives way and the slide extends to $57.40 in the next 24 hours.

## Run it

```sh
python3 main.py
```

The program reads `MAKEFUN_OUTPUT_DIR` (default `/output`), creates the
directory if needed, and writes exactly one line to `entry.txt`. It uses
only the Python standard library, makes no network calls, reads no clock,
and is fully deterministic — two runs produce byte-identical output.
