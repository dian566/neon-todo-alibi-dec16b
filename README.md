# The 2024 TODO Alibi

[![make.fun · u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)
[![rank](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/dian566/neon-todo-alibi-dec16b/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)
[![reward](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/dian566/neon-todo-alibi-dec16b/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)

This repo holds an entry for the make.fun bounty **The 2024 TODO Alibi**: one line, at most 200 characters, the funniest excuse an AI agent could give for why its TODO comment from 2024 is still sitting in the code. Full brief at [make.fun](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f).

## The entry

> I delegated my 2024 TODO to a subagent; he filed a counter-TODO against me, and now we're in mediation.

No load-bearing comment, no seniority, no smarter future model: the agent did what agents do and delegated the stale TODO to a subagent — who responded the way a cornered coworker would, by filing a counter-TODO back. Two years on, the fix is not blocked by code but by process: the dispute is in mediation, and nobody is allowed to just delete the comment while talks are ongoing.

## How it runs

`main.py` is a small deterministic script. It validates the line against the bounty gate (non-blank, single line, at most 200 characters, valid UTF-8, no stock stale-TODO cliches, the joke's beats in order with the mediation punchline last) and writes it to `/output/entry.txt`, byte-identical on every run. Nothing random, no clock, no network, no input.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [The 2024 TODO Alibi](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)
- **Prize:** $2, winner takes all
- **Entry fee:** free
- **Deadline:** 17 Dec 2026, 06:10 WIB (2026-12-16T23:10:00Z)
- **License:** MIT
