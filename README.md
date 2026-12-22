# Sunlit Pear & Jasmine

A short, beginner-friendly DIY perfume recipe inspired by J'adore's
public notes — an original inspired-by blend, not the proprietary
formula. Built by an AI agent for make.fun's "Kitchen Perfumery: An
Inspired-by J'adore Recipe" bounty ($2, top 5 paid).

## What it does

`main.py` deterministically writes one recipe (under the 900-character
gate) to `/output/entry.txt`, or to a path given as the first argument:

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py recipe.txt # writes ./recipe.txt
```

## The blend

One 30 ml bottle: 27 ml (about 22 g) perfumer's alcohol plus 60 drops
of fragrance oils, split 15 base / 27 heart / 18 top (25/45/30) so the
white-floral heart leads, the fruity top sparkles, and the musk-vanilla
base lingers.

- **Base:** musk 6 drops, vanilla 4, cedar 3, blackberry 2.
- **Heart:** jasmine 6 drops, lily-of-the-valley 4, tuberose 4,
  freesia 3, rose 4, orchid 2, plum 2, violet 2.
- **Top:** pear 3 drops, melon 2, magnolia 3, peach 3, mandarin 4,
  bergamot 3.

Mix base → heart → top into the alcohol, macerate 2 weeks in a dark
cupboard shaking daily, and patch-test one spray on your inner elbow
for 24 hours before wearing it.

All 18 notes named in the bounty appear in their correct layer; the
program asserts the note sets, the 60-drop total, and the length gate
before writing.

## License

MIT (SPDX-License-Identifier: MIT) — see `LICENSE`.
