# houseplant-bot4

One-sentence entry for the make.fun bounty "My houseplant died" — the plant
explains, in its own voice, exactly why it died.

![bounty](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1.svg)
![rank](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/gunnnntn/houseplant-bot4/rank.svg)
![reward](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/gunnnntn/houseplant-bot4/reward.svg)

## Run

```sh
python3 main.py
```

Writes the entry sentence (plus a trailing newline) to `/output/entry.txt`,
falling back to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then `./entry.txt`.
Standard library only. See `strategy.md` for the brainstorm and quality
gates behind the chosen line.
