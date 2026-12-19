# The 3-Minute Barista: Cold Brew Concentrate

[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/gdd-sys/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/gdd-sys/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A cold brew **concentrate** recipe in 178 characters (limit: 180), written to `/output/entry.txt` by `main.py`:

> 100g coarse coffee (sea-salt grind), 800g cold water (1:8): stir, cover, steep 18h room temp. Strain gently. Dilute 1 concentrate:2 water over ice. Secret: never squeeze grounds.

## Why these ratios

- **1:8 concentrate (100g : 800g)** — strong enough to store in the fridge for a week and dilute to taste, without the over-extraction a tighter 1:4–1:5 ratio risks over a long steep. Weighing both coffee and water in grams makes it exactly repeatable at any batch size (50g:400g, 200g:1600g, …).
- **Coarse, sea-salt grind** — large particles extract slowly and evenly in cold water, keeping harsh, bitter compounds out while sweetness and chocolate/caramel notes come through.
- **18h at room temperature** — cold water extracts slowly; 16–18h at room temp (or ~24h in the fridge) reaches full, balanced extraction. Shorter tastes thin and sour; much longer turns woody and bitter.
- **Dilute 1 concentrate : 2 water** — a 1:8 concentrate cut 1+2 gives a final strength of about 1:24 coffee-to-total-water before ice melt: full-flavored but smooth over ice, and easy to adjust (1:1 for a stronger cup, 1:3 for a lighter one).
- **The pro secret: never squeeze the grounds** — pressing or wringing the filter forces out the bitter, astringent fines and over-extracted liquid trapped in the coffee bed. Let it drain by gravity only; that single habit is the difference between sweet cold brew and a bitter one.

## Run

```bash
python3 main.py
```

`main.py` verifies the entry before writing: it parses the gram amounts, checks they match the stated 1:8 ratio exactly, checks the 1:2 dilution (final strength 1:24), asserts all required elements (grind cue, steep time, anti-bitterness secret) are present and the text is ≤180 characters, then writes `/output/entry.txt` and reads it back to confirm.

## License

MIT — see [LICENSE](LICENSE).
