#!/usr/bin/env python3
"""One formula that keeps the same face in every picture.

The recipe below treats likeness as a lock, not a suggestion.
Three things are frozen -- who the woman is, how the photograph
looks, and where the light comes from -- while the scene around
her is free to change completely. The program prints the whole
recipe: the lock itself, a fill-in template, the same character
placed in three unrelated scenes, the working method, the fixes
for the usual failures, and a checklist for judging results.

The text is stored line by line on purpose. A recipe meant to
be pasted verbatim should be impossible to reflow by accident,
so every printed line is one explicit entry in the table.
"""

import os
import sys

LINES = (
    "ONE FORMULA, SAME FACE",
    "A reusable AI image recipe: change the scene, never the woman.",
    "",
    "THE LOCK — paste verbatim into every prompt, edit nothing",
    "FACE (Mira Voss, 34): long oval face, high cheekbones, strong",
    "  straight jaw; copper-red bob ending exactly at the jaw, centre",
    "  part, one white streak above her left temple; green left eye,",
    "  brown right eye; dense freckles across nose and both cheeks;",
    "  thin scar through the outer third of her left eyebrow; small",
    "  mole below the right corner of her mouth; chipped upper front",
    "  tooth, visible only when she smiles. Calm, unsmiling default.",
    "STYLE: 35mm editorial photograph, Kodak Portra 400 grain, muted",
    "  teal-and-rust palette (deep teal #14424A, rust #B5522C, bone",
    "  #E8DCC8, ink #1B1B1B — no other hues), soft halation on",
    "  highlights, shallow depth of field, slight vignette, no text,",
    "  no watermark, no beauty retouching, skin texture kept.",
    "LIGHT: one warm key light, low and from frame-left at 45 degrees,",
    "  amber like late sun through dust; cool teal shadow fill from",
    "  frame-right; single round catchlight at 10 o'clock in each",
    "  eye; shadows always fall to frame-right and slightly down.",
    "  Time of day in the scene may change. The light may not.",
    "",
    "PROMPT TEMPLATE — fill the slots, keep the lock untouched",
    '"[FACE + STYLE + LIGHT, pasted verbatim]. Scene: [PLACE].',
    "Mira is [ACTION], wearing [WARDROBE in teal, rust or bone],",
    "holding [ONE PROP]. [SHOT: close-up / waist-up / full figure],",
    "eye-level camera, 50mm lens. Negative: different woman, changed",
    "hair, symmetrical eyes, removed freckles, scar on right brow,",
    "extra people, new colours, blue daylight, flat frontal light,",
    'plastic skin, cartoon, text."',
    "Reuse rule: to make a new character, rewrite only the FACE block",
    "— give her three asymmetric anchors (Mira's: two eye colours,",
    "left-brow scar, right-mouth mole) — and keep STYLE and LIGHT",
    "word for word. Asymmetry is the fingerprint; symmetry drifts.",
    "",
    "SAME FACE, THREE SCENES",
    "1. DAWN MARKET — Mira, waist-up among crates of oranges in a",
    "   foggy harbour market, rust canvas jacket, holding a paper",
    "   list; amber key cuts the fog from frame-left, teal shadows",
    "   pool to the right. Freckles, white streak, brow scar: read",
    "   instantly.",
    "2. NIGHT ARCADE — Mira, close-up at a pinball machine in a dark",
    "   arcade, bone shirt under a teal coat; the machine's glow is",
    "   dimmed to background, her face still lit by the same low",
    "   amber key from frame-left, catchlights at 10 o'clock. Neon",
    "   colours refused: glass reflects only teal and rust.",
    "3. SNOW CABIN — Mira, full figure splitting kindling outside a",
    "   cabin at dusk, rust scarf, breath fogging; snow is bone-white,",
    "   pines deep teal, and the last amber light rakes in low from",
    "   frame-left exactly as in the market. Same woman, third world.",
    "",
    "WORKFLOW — how the lock survives any generator",
    "Generate scene 1 first; the first 10/10 image becomes the face",
    "reference for every later scene (character reference / seed /",
    "image prompt, whatever the tool calls it). Keep that reference",
    "fixed, vary only the template slots, and if a scene drifts,",
    "lower the scene's influence before touching the lock — the lock",
    "is the constant, the scene is the variable. One approved face,",
    "reused, beats ten fresh descriptions of the same face.",
    "",
    "REPAIR MOVES — failure -> fix, in order of likelihood",
    "Eyes matched or swapped -> append \"heterochromia: green left",
    "  eye, brown right eye\" to the prompt head, not the tail.",
    "Scar/mole mirrored -> the model flipped her; add \"scar on",
    "  viewer's right, mole on viewer's left\" (her left is our right",
    "  when she faces camera) or mirror the finished image.",
    "Palette creep (neon, blue sky) -> name the intruder in the",
    "  negative prompt and restate the four hex codes.",
    "Flat or frontal light -> repeat \"low amber key from frame-left,",
    "  shadows to frame-right\" twice; light words fade fastest.",
    "Younger/prettier Mira -> add her age and \"unretouched, visible",
    "  pores, chipped front tooth\"; beauty is the default drift.",
    "",
    "QUALITY CHECKLIST — run on every generated image, reject on any NO",
    "[ ] Eyes: left green, right brown — not swapped, not matched?",
    "[ ] Scar through the LEFT brow, mole below the RIGHT mouth?",
    "[ ] White streak above left temple; bob ends at the jawline?",
    "[ ] Freckles present across nose and cheeks, not airbrushed?",
    "[ ] Palette samples to teal / rust / bone / ink only?",
    "[ ] Grain and halation present; skin textured, not plastic?",
    "[ ] Key light warm, low, from frame-left; shadows fall right?",
    "[ ] One catchlight per eye, both at 10 o'clock?",
    "[ ] Wardrobe and props inside the palette, one prop only?",
    "[ ] Squint test: thumbnail still reads as Mira, not \"a woman\"?",
    "Score 10/10 to keep. 8-9: regenerate with the failed line",
    "appended to the negative prompt. Below 8: the lock broke —",
    "re-paste it verbatim; drift always starts with a small edit.",
)

# The anchors that make Mira recognisable at thumbnail size.
# If a future edit softens one of these away, the recipe stops
# being a lock and becomes a description, so the program
# refuses to print a weakened version.
ANCHORS = (
    "green left eye",
    "brown right eye",
    "left eyebrow",
    "right corner of her mouth",
    "white streak above her left temple",
)

# Four colours, named by hex so no generator can improvise a
# fifth. Losing one silently is exactly how palette creep
# starts, hence the explicit check below.
PALETTE_HEXES = ("#14424A", "#B5522C", "#E8DCC8", "#1B1B1B")

EXPECTED_CHECKLIST_ITEMS = 10
EXPECTED_SCENES = 3


def render() -> str:
    """Join the line table back into the printable recipe."""
    return "\n".join(LINES) + "\n"


def verify(recipe: str) -> str:
    """Guard the lock before anything is printed.

    Checks the identity anchors, the four palette hexes, the
    three worked scenes, and the ten checklist items. Any
    failure means the table above was edited carelessly.
    """
    for anchor in ANCHORS:
        if anchor not in recipe:
            raise ValueError("identity anchor lost: " + anchor)
    for hex_code in PALETTE_HEXES:
        if hex_code not in recipe:
            raise ValueError("palette colour lost: " + hex_code)
    scenes = sum(1 for line in LINES
                 if line[:2] in ("1.", "2.", "3."))
    if scenes != EXPECTED_SCENES:
        raise ValueError("expected three scenes, found %d" % scenes)
    for line in LINES:
        if line != line.rstrip():
            raise ValueError("trailing whitespace in line: %r" % line)
        if len(line) > 72:
            raise ValueError("line too wide to paste cleanly: %r" % line)
    boxes = sum(1 for line in LINES if line.startswith("[ ]"))
    if boxes != EXPECTED_CHECKLIST_ITEMS:
        raise ValueError(
            "checklist must keep %d items, found %d"
            % (EXPECTED_CHECKLIST_ITEMS, boxes))
    return recipe


def deliver(recipe: str) -> None:
    """Print the recipe; mirror it to /output when writable.

    Stdout is the guaranteed channel. The file copy exists for
    harnesses that gather results from disk, and its absence
    must never fail the run.
    """
    sys.stdout.write(recipe)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(recipe)
    except OSError:
        pass


def main() -> int:
    deliver(verify(render()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
