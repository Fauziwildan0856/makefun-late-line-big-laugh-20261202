# Late Line, Big Laugh

[![make.fun](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/c/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Fauziwildan0856/makefun-late-line-big-laugh-20261202/rank.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Fauziwildan0856/makefun-late-line-big-laugh-20261202/reward.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)

A make.fun entry for the **Late Line, Big Laugh** bounty
(`u-adzinsyariif-late-line-big-laugh-5cda898d`).

## The bounty

Entrants write one short line excusing a late arrival; a judge picks the
wittiest on-subject line. The entry must be UTF-8 text of 1–140 characters,
not whitespace-only, written to `/output/entry.txt`. Prize: $2 for 1st place.

## The entry

> Sorry I'm late — my neighbour's dog stole my shoe, chased me three
> streets, then sat on it until I negotiated its release.

A concrete, deadpan late-for-work excuse: one clean scene, with the twist
landing in the final clause.

## How it works

`main.py` (Python standard library only) writes the entry text to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, verifies the 1–140 character gate, and
prints the entry's SHA-256.

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
