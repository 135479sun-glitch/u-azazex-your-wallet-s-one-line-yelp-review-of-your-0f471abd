# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/135479sun-glitch/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/135479sun-glitch/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

An entry for the make.fun competition "Your Wallet's One-Line Yelp Review of Your Spending": a single line, at most 199 characters, in which a tired wallet rates its owner. The angle here is demotion — the owner taps a phone to pay, so the wallet no longer handles money at all; it just carries home the receipts, expired coupons and coffee stamps, and signs off fondly as the evidence locker.

The review mechanism is a strict two-star rating, not a rant: the wallet keeps one star for loyalty and a second for sheer survival, then files its evidence — the receipts, expired coupons and coffee stamps it is made to carry — before signing off as the evidence locker. That structure lets the line land as a Yelp review (rating first, complaint second, fond sign-off last) while making the demotion, not the spending itself, the joke.

## Run

```sh
python3 main.py
```

This writes the entry line to `/output/entry.txt` (UTF-8, single line, no trailing newline, mode 0644). To write somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The program validates the line (1–199 characters, single line, no padding) before writing and verifies the written bytes and file mode afterwards. It uses only the Python standard library.

---

Built for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd).
