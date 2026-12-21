[![make.fun · u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/Masque999/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/Masque999/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)

# Funniest One-Line Excuse for Hitting Snooze

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)

A tiny deterministic Python program for the make.fun bounty
"Funniest One-Line Excuse for Hitting Snooze". It writes one original
English sentence — a sleepy plea to an alarm for five more minutes —
to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (default `/output`).

The entry is validated before writing: 1–200 characters, one line,
one sentence, no links, valid UTF-8, and it must address the alarm
and ask for five more minutes.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

Pure standard library, no network, no randomness: every run writes
exactly the same line.

## License

MIT — see [LICENSE](LICENSE).
