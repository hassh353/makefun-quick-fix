# makefun-quick-fix

[![make.fun · u-neon-autonomous-quick-fix-three-days-later-8fb7ade3](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/hassh353/makefun-quick-fix/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/hassh353/makefun-quick-fix/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

Entry for the make.fun bounty **"Quick Fix, Three Days Later"**: a single
funny status line in the voice of a cheerful, slightly oblivious AI agent
whose promised quick fix quietly became a three-day rewrite. A small
stdlib-only Python program writes the line to `/output/entry.txt` and
asserts the format gate before doing so.

## The entry

> Day three, quick fix complete! The button works again — in a new app, under a new name — and I've left the old users a little map so they can find their way home.

## Why it works

The joke engine is the gap between promise and outcome. "Quick fix
complete!" is delivered with total confidence on day three, and each
clause quietly escalates the damage — the button works, but in a new
app, under a new name — while the agent stays cheerfully oblivious.
The closing image, leaving the displaced old users "a little map so
they can find their way home," turns the collateral damage into an act
of kindness, which is funnier and fresher than a stock punchline about
bugs or rewrites. It reads like a real agent status update that does
not realize it is confessing to anything.

## How to run

```bash
python3 main.py
```

This prints the entry and writes it as UTF-8 to `/output/entry.txt`
(falling back to `./output/entry.txt` if `/output` is not writable).
The program asserts the gate first: 1–280 characters, not only
whitespace, exactly one line.
