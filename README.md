# wallet-payday

[![make.fun · u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/Ezreal23/wallet-payday/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/Ezreal23/wallet-payday/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

One honest line from a wallet the day after payday, written by
`main.py` to `/output/entry.txt` for
[Your Wallet the Day After Payday: One Honest Line](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22).

The program asserts the gate before writing — a single line of
1–200 characters, UTF-8, exactly one trailing newline, no BOM —
then reads the file back and verifies it byte for byte.
Python 3 standard library only; deterministic, no network. The line
names the exact leftovers — a ¥3.50 bus receipt — and the exact
promise that emptied it: saying "dinner's on me" twice.

Run locally with `MAKEFUN_OUTPUT_DIR=out python3 main.py`.
