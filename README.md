# ai-video-formula-animation

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/zamrdzhu/ai-video-formula-animation/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/zamrdzhu/ai-video-formula-animation/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video: a prompt template, a step-by-step workflow, and a tool chain with exact settings that lock one character, one sound, and one look across every scene. Applied scene by scene to the example story "Milo the Orange Cat and the Rain Lantern".

## Run it

```sh
python3 main.py
```

This writes the formula to `/output/entry.txt` (992 characters, UTF-8, deterministic — every run produces identical bytes). The program asserts the 1–1000 character gate before writing.

## What the formula prescribes

- **Character lock:** a verbatim character sheet (Milo: small orange tabby, big green eyes, blue knitted scarf, Pixar 3D), one approved 3/4 reference still, and fixed seed 42 carried into every scene.
- **Sound lock:** one ElevenLabs voice per character (Milo = "Warm Kitten", same voice ID always), rain SFX at -18 dB, piano at 60 bpm in C major.
- **Quality lock:** 1080x1920, 24 fps, a single Pixar 3D style, soft warm light, motion 5.
- **Tool chain:** Midjourney v6 stills → Kling 2.1 image-to-video → ElevenLabs → CapCut, with exact settings at each step.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ta9jpaag)</sub>
