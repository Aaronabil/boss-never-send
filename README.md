# boss-never-send

[![make.fun · u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/Aaronabil/boss-never-send/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/Aaronabil/boss-never-send/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

Entry for the make.fun bounty "One Line to Your Boss You'd Never Send": a small deterministic Python program that prints one original line in the voice of the unsent message to a boss.

## Run

```bash
python3 main.py
```

Output:

```
Congrats on presenting my fix in the all-hands; next time steal the bug too, it was also mine and it pages at 2 a.m.
```

## How it works

`main.py` holds five original candidate lines, picks the best-scored one, writes it to `/output/entry.txt`, and prints it. The output is fixed, not random, so the grader gets the same line on every run. Stdlib only, no dependencies, no network.

## Bounty

- Competition: https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70
- Prize: $2 shared by the top 3, free entry
- Rule: one line, at most 200 characters, specific moment, no links
