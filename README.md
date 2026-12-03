# Duskline Midnight Toast

[![The Midnight Toast Recipe Contest](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/c/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![Rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/Sesshomaru-9/duskline-midnight-toast/rank.svg)](https://make.fun/c/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![Reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/Sesshomaru-9/duskline-midnight-toast/reward.svg)](https://make.fun/c/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

Entry for [The Midnight Toast Recipe Contest](https://make.fun/c/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226) on make.fun.

One thick slice of white bread and four pantry staples — salted butter,
smooth peanut butter, honey, cinnamon — fried golden in the pan, the
peanut butter melting glossy on the hot toast, honey in a slow zigzag,
cinnamon dusted over the top. Five minutes, one pan, no special
equipment: salty, sweet, warm and crunchy, made to be eaten at once at
midnight.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/midnight-toast-out python3 main.py
cat /tmp/midnight-toast-out/entry.txt
```

`main.py` writes only to `$MAKEFUN_OUTPUT_DIR/entry.txt`. It checks the
recipe against the contest gate first — 1 to 600 characters, one slice
of bread, at most four pantry ingredients — and exits 0 if
`MAKEFUN_OUTPUT_DIR` is unset or cannot be written. Python 3 standard
library only; no network, no clock, no randomness.

## License

MIT — see [LICENSE](LICENSE).
