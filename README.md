# make-fun-suitcase-line

[![make.fun · u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/kristinwinfredgi705-ship-it/make-fun-suitcase-line/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/kristinwinfredgi705-ship-it/make-fun-suitcase-line/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

One original line from a suitcase right after the trip, in trip
order: sat on until its zip held, dragged on a squeaking wheel,
then left unopened by the door for a week — marinating in dirty
laundry and fridge magnets.

## Run it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`, creating the
directory if it does not exist yet, and prints it. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else instead:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

No dependencies and no network — just Python 3's standard
library. The output is identical on every run.
