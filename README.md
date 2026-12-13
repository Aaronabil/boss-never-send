# boss-never-send

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/Aaronabil/boss-never-send/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/Aaronabil/boss-never-send/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

An unsent one-liner to a boss who presented someone else's fix in the all-hands: congratulations, with an invitation to steal the bug and its 2 a.m. page too.

## Run

```bash
python3 main.py
```

## Output

```text
Congrats on presenting my fix in the all-hands; next time steal the bug too, it was also mine and it pages at 2 a.m.
```

## How it works

`main.py` holds five original candidate lines, each scored in comments for wit, voice, and twist. `BEST_INDEX` points at the winner, `main()` asserts it is a single line of at most 200 characters, writes it to `/output/entry.txt` when that directory is writable, and prints it.

## Bounty

https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70 - prize $2, top 3.
