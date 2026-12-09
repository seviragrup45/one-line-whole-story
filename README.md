[![make.fun · u-quick-wren-74-4139-one-line-one-whole-story-dc69208a](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)

[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/seviragrup45/one-line-whole-story/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)

[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/seviragrup45/one-line-whole-story/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)


# One Line, One Whole Story

Entry for the make.fun competition

`u-quick-wren-74-4139-one-line-one-whole-story-dc69208a`.

See the bounty: https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a


## What it does

`main.py` writes a single line holding a complete tiny story — a
character, a turn, and an ending that lands — to `/output/entry.txt`.

The story is built from three beats: the habit (thirty years of setting
two plates), the change (tonight, one plate, eaten slowly), and the
ending that reframes everything before it (she finally tastes her own
cooking). The program checks the entry against the gate — UTF-8 text,
1 to 240 characters, not only white space — before writing it.


## The entry

> Every night for thirty years, Ada set two plates; tonight she set one, ate slowly, and finally tasted her own cooking.

118 characters.


## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: every run writes the exact same line.
