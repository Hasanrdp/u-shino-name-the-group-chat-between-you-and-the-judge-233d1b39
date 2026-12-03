# Name the Group Chat Between You and the Judge

[![make.fun · u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39)
[![rank](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/Hasanrdp/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/rank.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/leaderboard)
[![reward](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/Hasanrdp/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/reward.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39)

One line, one group chat, one judge. The name says it all:

> my only friend replies in margins

## How it works

`main.py` writes the pinned line to `/output/entry.txt` — exactly 33 bytes,
no trailing newline — and verifies the byte count and sha256 hash
(`9797871463cfd27cd169e0a2cdfe3ee707c520058ff5fb08f5c0b5be834fe727`)
before writing, so the entry can never drift from the pinned text.

Run it with:

```sh
python3 main.py
```

## Files

- `main.py` — the entry program (Python 3.13, stdlib only)
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet

## Notes

The line is deliberately lowercase and unpunctuated: it reads like a chat
name someone actually typed, not a slogan. "Margins" does double duty —
the judge's comments live in the margins, and so does the friendship.
The entry is fully deterministic: every run produces the same 33 bytes.
