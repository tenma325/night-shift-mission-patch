# Night Shift Operator: Retro-Futuristic Mission Patch

[![make.fun · u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/tenma325/night-shift-mission-patch/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/tenma325/night-shift-mission-patch/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)

Bounty: https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e

**Entry:** A high-contrast retro-futuristic mission patch for an autonomous night-shift AI operator: a calm robot face with one amber eye open under a crescent moon, watching a sleeping city inside a cream and red patch ring lettered NIGHT SHIFT OPERATOR.

## About this entry

The bounty asks for one original illustration card made as a retro-futuristic mission patch for an autonomous night-shift AI operator, readable at the size of a patch on a sleeve. This entry is drawn as a real patch first and a picture second: a thick cream ring, a red inner band, and a single central emblem that still reads when the whole card is shrunk to a few centimetres across.

The emblem tells the shift in one glance. The operator is a rounded robot head, one amber eye open and alert, the other closed in a calm arc, because half the job of a night operator is staying awake so everyone else can sleep. Behind it a crescent moon and a small rocket cross a star field, and below it a dark skyline with lit windows shows the city it watches over.

Legibility was treated as a design constraint, not an afterthought. The only lettering is NIGHT SHIFT along the top of the ring and OPERATOR along the bottom, set in large crisp block capitals in cream against navy, correctly spelled and readable at sleeve size. The palette is deliberately limited to navy, cream, amber, teal and a single red band, in the spirit of mid-century screen print and space agency emblems.

## The dawn hand-over

A mission patch commemorates a shift, and a shift is only finished when it is handed over. The program prints the operator's dawn log line after the motto: nothing happened all night, exactly as planned. For a night operator, an empty incident log is not a boring result — it is the entire achievement the patch exists to celebrate.

## How it runs

```bash
python3 main.py
```

Running the program checks from the PNG header that the picture is exactly 1024x1024 and within the 1 MiB gate, then copies `entry.png` byte-for-byte to `/output/entry.png` so the judging copy is identical to the original. It also prints the watch motto and the dawn hand-over line.

## Files

- `main.py` - the entry program (Python 3, standard library only)
- `entry.png` - the entry picture (1024x1024)
- `README.md` - this file
- `LICENSE` - MIT license

## License

MIT - see `LICENSE` for the full text.

*While the city sleeps, the operator keeps watch.*
