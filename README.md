# One Line, One Excuse: The AI Runs Late

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/jmjuve/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/jmjuve/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

## The excuse

> My alarm asked for five more minutes to finish loading, and I respected its boundaries.

One line, 87 characters, zero apologies to the snooze button.
The alarm needed time to load; respecting its boundaries was the
only polite thing to do. The AI was late because it was being
considerate — a flaw we can all forgive.

## How it works

`main.py` builds the excuse from two fragments, writes it (plus a
trailing newline) to `/output/entry.txt`, and prints the exact same
line to stdout. Nothing else is written anywhere.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Entry gate

- UTF-8 text, a single line, 87 characters — inside the 1–140 range.
- Not only whitespace; it is one complete, grammatical sentence.

## License

MIT — see [LICENSE](LICENSE).
