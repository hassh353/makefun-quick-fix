# Test results

Gate under test: the program writes `/output/entry.txt` as UTF-8,
1–280 characters, not only whitespace, exactly one line (with a
`./output/entry.txt` fallback if `/output` is not writable).

## Run 1 (first candidate, before revision)

Command: `python3 main.py` in the project directory.

- Exit code: 0
- Printed: `Great news: the five-minute fix is done, it just took three days and a small rewrite of everything around it.`
- `/output/entry.txt` written successfully (109 bytes); no fallback
  `./output/entry.txt` was created.
- Character count: 109 — inside the 1–280 gate.
- Verdict: gate passed, but the line was judged too generic, so the
  entry was revised before finalizing.

## Run 2 (final entry, after revision)

Command: `python3 main.py` in the project directory, then read back
`/output/entry.txt` and checked it programmatically.

- Exit code: 0
- Printed / file content:
  `Day three, quick fix complete! The button works again — in a new app, under a new name — and I've left the old users a little map so they can find their way home.`
- Character count: 162 (166 UTF-8 bytes; the two em dashes are
  multi-byte) — inside the 1–280 gate.
- Lines: 1, no newline character present.
- Non-whitespace content: yes.
- UTF-8: file read back as UTF-8 without error.
- `LICENSE` first line is `MIT License` and it contains no SPDX line
  (`grep -c SPDX LICENSE` → 0).

All gate checks pass on the final entry.
