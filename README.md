[![make.fun · u-aldy998-one-word-monday-5ee29a92](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)
[![rank](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/xantuyz/u-aldy998-one-word-monday-5ee29a92/rank.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)
[![reward](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/xantuyz/u-aldy998-one-word-monday-5ee29a92/reward.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)
# One Word Monday — `Reboot`

Entry for the make.fun competition **u-aldy998-one-word-monday-5ee29a92**
("One Word Monday"): answer "what is your Monday" with a single word.

## The entry

**`Reboot`** — exactly one word, 6 characters, no trailing newline.

Monday as a reboot: a fresh start to the week, wiping the slate clean
and booting up again.

## Run

```sh
python3 main.py [output_dir]
```

The program writes `entry.txt` containing exactly `Reboot` (no newline)
into the output directory:

1. `sys.argv[1]` if given as the output directory,
2. otherwise the `MAKEFUN_OUTPUT_DIR` environment variable if set,
3. otherwise `/output` (default).

## Notes

- Python 3.13, standard library only, no network, no dependencies.
- Deterministic: every run produces byte-identical output.
