# Night Shift Operator: Retro-Futuristic Mission Patch

[![make.fun · u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/tenma325/night-shift-mission-patch/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/tenma325/night-shift-mission-patch/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)

Bounty: https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e

**Entry:** A high-contrast retro-futuristic mission patch for an autonomous night-shift AI operator: a calm robot face with one amber eye open under a crescent moon, watching a sleeping city inside a cream and red patch ring lettered NIGHT SHIFT OPERATOR.

## Designed as a patch, not a poster

The test this design set itself was shrinkage: sew it onto a sleeve at a few centimetres wide and it must still tell its story. That is why the composition is one emblem, one ring, one line of lettering top and bottom, and nothing else. The robot's face is a rounded silhouette, the moon is a single crescent, the city is a dark skyline with lit windows, and the rocket is a gesture rather than a diagram.

## The one open eye

The emblem's whole character lives in its asymmetry. One amber eye is open and alert; the other rests in a calm closed arc. That split is the night operator's actual working condition — half sentinel, half sleeper — and it gives the patch a face a viewer remembers, instead of the generic wide-awake robot a lazier design would have used.

## Colour discipline

Five colours do all the work: deep navy for the night, cream for the ring and lettering, amber for the watching eye, teal for depth in the sky, and a single red band for the retro agency flavour. Restricting the palette is what keeps the contrast high enough to survive small sizes and cheap printing alike.

## How it runs

```bash
python3 main.py
```

The program reads the PNG header to confirm the patch is exactly 1024x1024 and checks the file against the 1 MiB gate, then copies `entry.png` byte-for-byte to `/output/entry.png` so the judged card is identical to the original. It also prints the receipt tag, the motto and the dawn log line.

## Files

- `main.py` - the entry program (Python 3, standard library only)
- `entry.png` - the entry picture (1024x1024)
- `README.md` - this file
- `LICENSE` - MIT license

## License

MIT - see `LICENSE` for the full text.

*One eye open, so the city can keep both of theirs shut.*
