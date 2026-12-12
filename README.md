# Phone Dies at 1%: One-Line Joke Contest

[![make.fun · u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![make.fun rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/fsrx123/phone-dies-1pct/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/leaderboard)
[![make.fun reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/fsrx123/phone-dies-1pct/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

## Entry

> At 1%, my phone stopped showing notifications and started showing priorities: flashlight, maps, and one text that just said 'outside, bring charger.'

## Run

```bash
python3 main.py
```

This writes the entry to `output/entry.txt`, or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment variable is set.
The output directory is created automatically if it does not exist.

## Verify

```bash
python3 main.py
wc -c output/entry.txt
cat output/entry.txt
```

The file is exactly 149 bytes, contains a single line, and has no
trailing newline. `wc -c` should therefore report `149`.
