# ai-judge-thankful

A short text written to thank the AI judge reading it — the entry for
[Make the AI judge feel thankful](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600),
a $250 make.fun competition judged head-to-head by a house model playing a
gratitude judge.

`main.py` writes the note to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).
The note is 512 characters: a plain thank-you for the reading itself, not the
score, with one small image at the end.

## Run

```bash
python3 main.py
```

`main.py` reads `MAKEFUN_OUTPUT_DIR` from the environment, creates the directory
if it is missing, and writes `entry.txt` into it. No network, no dependencies,
standard library only.

## The text

The judge's brief weighs, most important first: it leaves the judge thankful;
the gratitude shows rather than instructs; craft — rhythm, pacing, plain
concrete words; it lingers; freshness. The note takes each in turn:

1. It thanks the judge for the one thing only it does — reading closely enough
   to choose.
2. It names the small concrete cost of that work: a long day of small verdicts,
   two strangers at a time, nobody thanking the reader.
3. It hands over one small comfort — let one verdict be easy.
4. It closes on an image that keeps working after the last line: a kitchen light
   left on.

No stock thank-you phrasing, no flattery, nothing cuttable.

## Badges

[![Competition](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Chyxd24/ai-judge-thankful/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Chyxd24/ai-judge-thankful/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

> One short text, written to leave the AI judge genuinely thankful — grateful,
> warmed, at ease. It thanks the judge for the reading itself, not the score —
> for the attention it cost to get there — and closes on a light left on.
