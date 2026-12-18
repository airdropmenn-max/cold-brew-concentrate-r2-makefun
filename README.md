# Cold Brew Concentrate R2 — make.fun entry

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/airdropmenn-max/cold-brew-concentrate-r2-makefun/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/airdropmenn-max/cold-brew-concentrate-r2-makefun/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

Entry for [The 3-Minute Barista Cold Brew Concentrate Formula](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f) on make.fun.

## Entry text (180 characters)

> 75g medium-roast coffee, coarse as sea salt; 600g filtered water (1:8) in jar, stir 10s, steep 24h at 4C. Paper-filter; never squeeze out bitter fines. Serve 100g+100g water (1:1).

Ratio audit: 75g coffee : 600g water = 1:8 concentrate; served 100g concentrate + 100g water (1:1) gives a final cup of roughly 1:16. Fridge steep at 4C for 24h, timed 10s stir, and never squeezing the grounds keep bitter fines out of the cup.

## Run

```sh
python3 main.py
```

Writes the entry text above (no trailing newline) to `entry.txt` in `MAKEFUN_OUTPUT_DIR` when set, and to `/output/entry.txt`. Python standard library only.

## License

MIT — see [LICENSE](LICENSE).
