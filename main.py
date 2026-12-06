#!/usr/bin/env python3
"""AI Animation Formula entry for make.fun.

Writes the formula (a compact, repeatable recipe for AI animation video
that locks character, sound and quality across scenes) to
/output/entry.txt. The text is fixed and deterministic: every run writes
the same bytes. Stdlib only, no network, no input files.

Gate (competition rules): /output/entry.txt must be UTF-8 text of
1 to 1000 characters, not only whitespace. The program asserts this
before writing, so a too-long formula fails loudly instead of silently
submitting an invalid entry.
"""

import os

FORMULA = """AI ANIMATION FORMULA: LOCK CHARACTER, SOUND, QUALITY
SHEET (verbatim every scene): Milo, small orange tabby, big green eyes, blue knitted scarf, Pixar 3D. Ref: 1 approved 3/4 still. Seed 42 fixed.
TEMPLATE: "[STYLE] [SHEET], [ACTION], [SETTING], [LIGHT], [CAMERA], seed 42, 9:16, 24fps, motion 5/10, no morphing."
TOOLS: Midjourney v6 stills (--ar 9:16 --seed 42) > Kling 2.1 image-to-video (5s, locked camera) > ElevenLabs (1 voice/character) > CapCut (-14 LUFS).
WORKFLOW: sheet > ref still > approve > animate > voice+SFX > music > QC (face, scarf, seed) > next scene from last frame; log seed+voice IDs in a scene bible.
SOUND: Milo=ElevenLabs "Warm Kitten", same voice ID; rain -18dB, piano 60bpm C major, only Milo meows.
QUALITY: 1080x1920, 24fps, Pixar 3D style, soft warm light, motion 5.
MILO: S1 "Milo walks in gentle rain, lantern unlit, wide." S2 "Lantern glows warm gold, rain turns to sparkles, close-up." S3 "Milo shares light with friends under one big umbrella, group shot.\""""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = FORMULA
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 1000, f"formula is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "formula must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, {len(encoded)} bytes")


if __name__ == "__main__":
    main()
