[![make.fun](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/nidieys9-cell/fridge-midnight-01/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/leaderboard)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/nidieys9-cell/fridge-midnight-01/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

# One Line: The Fridge at Midnight

One sentence, at most 280 characters: the funniest line about opening the
fridge at midnight.

> I opened the fridge at midnight for water and somehow ended up eating shredded cheese straight from the bag, like a raccoon on the lease.

`main.py` writes that fixed line (137 characters, single line, UTF-8, no
trailing newline) to the path in the `ENTRY_OUTPUT` environment variable,
defaulting to `/output/entry.txt`. It creates parent directories as needed,
validates the line (exact character count, single line, within the
280-character limit) before writing, and reads the file back afterwards to
verify the content on disk matches exactly. No network access, no
randomness — every run produces byte-identical output.

## Run

```sh
python3 main.py                              # writes /output/entry.txt
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py  # local check
```

## Links

- make.fun: https://make.fun
- Bounty: https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03

## License

MIT — see `LICENSE`.
