[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/kiko719/coco-recipe-kiko/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/kiko719/coco-recipe-kiko/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

# coco-recipe-kiko — Sunlit Rose, an inspired-by Coco Mademoiselle DIY perfume

Entry for [The Coco Mademoiselle Copycat Perfume Recipe Contest](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186) on make.fun.

`main.py` (Python standard library only) writes one short DIY perfume recipe to `/output/entry.txt` — 771 characters, inside the 1–800 limit, no trailing newline. The blend is built base → heart → top in drops for a 30 ml bottle, with a late-citrus twist: part of the orange and bergamot goes in the next day so the opening stays bright over the rose-jasmine heart.

## Output

```text
Sunlit Rose (inspired by Coco Mademoiselle) - 30 ml spray
Need: 30 ml dark spray bottle, funnel, 27 ml perfumer's alcohol (or jojoba roll-on), essential oils; lychee/white-musk fragrance oils.
1) 60 drops total (about 3 ml). Base first: 7 drops patchouli, 3 vetiver, 6 vanilla, 7 white musk. Heart: 9 May rose, 7 jasmine, 4 lychee. Top: 6 Sicilian/sweet orange, 5 bergamot FCF; save 3 orange + 3 bergamot for step 3.
2) Add the alcohol slowly, cap, shake 30 seconds, label it. Rest overnight in the dark; smoother after 3 days.
3) Next day add the saved citrus and shake: this late sparkle keeps the opening bright over the rose-jasmine heart and warm patchouli-vanilla base.
Patch-test inner elbow first; keep away from eyes and flame. Spray wrists and neck; do not rub.
```

## Run

```sh
python3 -P -s main.py
```

Writes `/output/entry.txt` and verifies it by reading it back.
