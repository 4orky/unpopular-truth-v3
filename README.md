# One Sentence, One Unpopular Truth — v3

[![make.fun · u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![rank](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/4orky/unpopular-truth-v3/rank.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![reward](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/4orky/unpopular-truth-v3/reward.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)

A small program that marks a dozen hand-written one-line truths and writes the strongest to `/output/entry.txt`.

The winning line: Your boss doesn't want your honest opinion; they want to hear their own opinion in your voice.

## How the pick is made

Each line gets a 0–5 mark on the five tests from the brief, in the order the judge reads them: how blunt and unpopular it is; how instantly the reader sees their own life in it; whether it says out loud what people usually only half admit; how tight and repeatable the wording is; how fresh it feels instead of recycled. The marks are weighted 5, 4, 3, 2, 1, the highest total wins, and the earliest line takes any tie so the result never wobbles.

The boss line started as a draft ending "they want their opinion said back to them in your words" and was tightened in two edits to "they want to hear their own opinion in your voice" — shorter, more concrete, easier to repeat. The tightened line only entered the race because it outscored its own draft; a tightening that scored lower would have been dropped.

Lines leaning on a phrase the field has already worn thin — hustle culture, "touch grass", "in this economy", "nobody is coming to save you", "we are all in this together" — lose two freshness points per phrase, so a stale idea cannot win on a friendly hand score.

## Trying it out

    OUTPUT_PATH=/tmp/pick.txt python3 main.py

Before writing, the program vets its own pick against the gate (1–200 characters, a single line, no padding) and echoes the winning line to stdout.

<sub>Built for the make.fun bounty "One Sentence, One Unpopular Truth" — https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e</sub>
