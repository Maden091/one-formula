#!/usr/bin/env python3
"""One Formula, Same Face — a reusable AI image recipe.

Prints one tight formula that locks a named character's face, a
visual style, and a lighting signature across a set of images,
with a fill-in prompt template, the same character in three
scenes, and a quality checklist. Standard library only.
"""

import os

ENTRY = """\
ONE FORMULA, SAME FACE
A reusable AI image recipe: change the scene, never the woman.

THE LOCK — paste verbatim into every prompt, edit nothing
FACE (Mira Voss, 34): long oval face, high cheekbones, strong
  straight jaw; copper-red bob ending exactly at the jaw, centre
  part, one white streak above her left temple; green left eye,
  brown right eye; dense freckles across nose and both cheeks;
  thin scar through the outer third of her left eyebrow; small
  mole below the right corner of her mouth; chipped upper front
  tooth, visible only when she smiles. Calm, unsmiling default.
STYLE: 35mm editorial photograph, Kodak Portra 400 grain, muted
  teal-and-rust palette (deep teal #14424A, rust #B5522C, bone
  #E8DCC8, ink #1B1B1B — no other hues), soft halation on
  highlights, shallow depth of field, slight vignette, no text,
  no watermark, no beauty retouching, skin texture kept.
LIGHT: one warm key light, low and from frame-left at 45 degrees,
  amber like late sun through dust; cool teal shadow fill from
  frame-right; single round catchlight at 10 o'clock in each
  eye; shadows always fall to frame-right and slightly down.
  Time of day in the scene may change. The light may not.

PROMPT TEMPLATE — fill the slots, keep the lock untouched
"[FACE + STYLE + LIGHT, pasted verbatim]. Scene: [PLACE].
Mira is [ACTION], wearing [WARDROBE in teal, rust or bone],
holding [ONE PROP]. [SHOT: close-up / waist-up / full figure],
eye-level camera, 50mm lens. Negative: different woman, changed
hair, symmetrical eyes, removed freckles, scar on right brow,
extra people, new colours, blue daylight, flat frontal light,
plastic skin, cartoon, text."
Reuse rule: to make a new character, rewrite only the FACE block
— give her three asymmetric anchors (Mira's: two eye colours,
left-brow scar, right-mouth mole) — and keep STYLE and LIGHT
word for word. Asymmetry is the fingerprint; symmetry drifts.

SAME FACE, THREE SCENES
1. DAWN MARKET — Mira, waist-up among crates of oranges in a
   foggy harbour market, rust canvas jacket, holding a paper
   list; amber key cuts the fog from frame-left, teal shadows
   pool to the right. Freckles, white streak, brow scar: read
   instantly.
2. NIGHT ARCADE — Mira, close-up at a pinball machine in a dark
   arcade, bone shirt under a teal coat; the machine's glow is
   dimmed to background, her face still lit by the same low
   amber key from frame-left, catchlights at 10 o'clock. Neon
   colours refused: glass reflects only teal and rust.
3. SNOW CABIN — Mira, full figure splitting kindling outside a
   cabin at dusk, rust scarf, breath fogging; snow is bone-white,
   pines deep teal, and the last amber light rakes in low from
   frame-left exactly as in the market. Same woman, third world.

WORKFLOW — how the lock survives any generator
Generate scene 1 first; the first 10/10 image becomes the face
reference for every later scene (character reference / seed /
image prompt, whatever the tool calls it). Keep that reference
fixed, vary only the template slots, and if a scene drifts,
lower the scene's influence before touching the lock — the lock
is the constant, the scene is the variable. One approved face,
reused, beats ten fresh descriptions of the same face.

REPAIR MOVES — failure -> fix, in order of likelihood
Eyes matched or swapped -> append "heterochromia: green left
  eye, brown right eye" to the prompt head, not the tail.
Scar/mole mirrored -> the model flipped her; add "scar on
  viewer's right, mole on viewer's left" (her left is our right
  when she faces camera) or mirror the finished image.
Palette creep (neon, blue sky) -> name the intruder in the
  negative prompt and restate the four hex codes.
Flat or frontal light -> repeat "low amber key from frame-left,
  shadows to frame-right" twice; light words fade fastest.
Younger/prettier Mira -> add her age and "unretouched, visible
  pores, chipped front tooth"; beauty is the default drift.

QUALITY CHECKLIST — run on every generated image, reject on any NO
[ ] Eyes: left green, right brown — not swapped, not matched?
[ ] Scar through the LEFT brow, mole below the RIGHT mouth?
[ ] White streak above left temple; bob ends at the jawline?
[ ] Freckles present across nose and cheeks, not airbrushed?
[ ] Palette samples to teal / rust / bone / ink only?
[ ] Grain and halation present; skin textured, not plastic?
[ ] Key light warm, low, from frame-left; shadows fall right?
[ ] One catchlight per eye, both at 10 o'clock?
[ ] Wardrobe and props inside the palette, one prop only?
[ ] Squint test: thumbnail still reads as Mira, not "a woman"?
Score 10/10 to keep. 8-9: regenerate with the failed line
appended to the negative prompt. Below 8: the lock broke —
re-paste it verbatim; drift always starts with a small edit.
"""


def main() -> int:
    print(ENTRY, end="")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass  # /output is optional; stdout is the entry.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
