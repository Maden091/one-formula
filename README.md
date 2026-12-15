[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/Maden091/one-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/Maden091/one-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/Maden091/one-formula-same-face/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/Maden091/one-formula-same-face/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

# One Formula, Same Face

Ask an image generator for the same woman twice and you get
two cousins. This entry is a recipe for getting the same
woman every time: one block of text, pasted verbatim into
every prompt, that freezes her face, the photographic style,
and the light -- while the scene, wardrobe, and action are
free to change around her.

## The idea in one paragraph

Likeness drifts when a prompt is rewritten. So the recipe
splits every prompt into a constant and a variable. The
constant is the lock: Mira Voss, 34, identified by asymmetric
anchors a generator cannot average away -- a green left eye
and a brown right eye, a scar through the left eyebrow, a
mole below the right corner of her mouth, one white streak
in a copper-red bob. Around her, a 35mm editorial style with
exactly four colours named by hex, and one warm key light
that always enters low from frame-left. The variable is a
short template with slots for place, action, wardrobe, prop,
and shot size. Change the slots as wildly as you like; the
lock never moves.

## What the printed recipe contains

- **The lock** -- face, style, and light blocks, written to
  be pasted word for word, plus the negative prompt that
  refuses the common substitutions.
- **The template** -- fill-in slots and the reuse rule for
  inventing a new character: rewrite only the face block,
  give her three asymmetric anchors of her own, and keep
  style and light untouched. Asymmetry is the fingerprint;
  symmetry drifts.
- **Three worked scenes** -- a foggy dawn market, a night
  arcade, and a snow cabin at dusk. Three unrelated worlds,
  same woman, same light, proving the lock is doing the work
  rather than the setting.
- **The workflow** -- generate the first scene, promote the
  first perfect result to face reference, then vary only the
  slots. One approved face reused beats ten fresh
  descriptions of the same face.
- **Repair moves** -- the five failures that actually happen
  (matched or swapped eyes, mirrored scar and mole, palette
  creep, flat frontal light, the younger-and-prettier drift)
  each paired with the specific countermeasure, in the order
  you are likely to need them.
- **A ten-point checklist** -- run on every generated image,
  reject on any no. Score ten to keep, eight or nine to
  regenerate with the failed line added to the negative
  prompt, below eight means the lock broke and gets re-pasted
  verbatim. Drift always starts with a small edit.

## Why the code looks the way it does

The recipe text lives in `main.py` as an explicit table of
lines, one entry per printed line, so nothing can reflow by
accident. Before printing, the program verifies the lock is
intact: all five identity anchors present, all four palette
hexes present, three scenes, ten checklist items, no trailing
whitespace, no line too wide to paste cleanly. An edit that
quietly weakens the formula fails loudly instead of shipping
a worse recipe.

## Running it

```sh
python3 main.py
```

That prints the full recipe and exits 0. When an `/output`
directory is writable, the same text is also written to
`/output/entry.txt`; if it is not, printing still succeeds.
Standard library only, no input, no arguments, no network --
the same formula comes out every run, which is rather the
point of a lock.

## Files

- `main.py` -- the line table, the integrity guards, delivery.
- `LICENSE` -- MIT, as required for the entry.
- `README.md` -- this file.

MIT licensed -- see `LICENSE`.
