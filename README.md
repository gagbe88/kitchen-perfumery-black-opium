# Kitchen Perfumery: a beginner recipe inspired by Black Opium

This repository is an entry for the make.fun contest, slug
`u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135`. It is a short beginner
DIY perfume recipe built only from the publicly known notes of Black Opium: black
coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli and cedar.
It is inspired by those notes and it is not the real product formula, and no other
notes are added.

`main.py` uses the Python standard library only and writes the recipe text to
`/output/entry.txt`, creating `/output` when needed. The batch is 30 g, about 36 ml,
at 20 percent fragrance oil, and every material is weighed in grams on an ordinary
0.1 g kitchen scale. The coffee and vanilla heart is the largest share, the white
flowers come next, pear and pink pepper open the scent, and patchouli and cedar
close the base. The recipe asks for four weeks of maceration with daily shaking in
the first week, one week of rest, and a 24 hour patch test before wear.

[![make.fun contest](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![contest rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/gagbe88/kitchen-perfumery-black-opium/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![contest reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/gagbe88/kitchen-perfumery-black-opium/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

## Run

```
python3 main.py
```

The script prints the recipe, then a pass or fail line for each self check: the
character gate including the trailing newline, the target length, the ingredient
gram sum against the stated total, the smallest weighed line against the 0.1 g
floor, every line landing on a 0.1 g scale step, the fragrance share against 20
percent, and coverage of the eight notes. It exits nonzero if any check fails.
