# HV short renderer (prototype, P467 set)

A Hadith Verifier "fabricated vs authentic" short, drawn in HTML and recorded frame by frame -
no image or video AI. First used for hv-rajab-fake (R338-R341, 2026-12-06).

1. `hv-rajab-fake.json` - narration per language (EN/RU/UZ/TJ), approved by the operator.
2. `tts.py` - ElevenLabs narration through the dev server /api/tts (adults voices).
3. `cfg.py` - phase times (stamp, authentic card, CTA) from the sentence starts x voice length; labels per language -> out/hv-rajab-render.json.
4. `render.js` - Playwright renders page.html at 24 fps (window.render(t)), ffmpeg mixes voice 1.4 + bed 0.10, loudnorm -24 LUFS.

The scripts still read and write under out/ with the hv-rajab names: copy them to out/ to run.
OPEN_ITEMS: generalise to any fabricated hadith (claim, Dorar grade, authentic counterpart from the library).
Rules kept: no people, no moon or crescent (the HV crescent logo is replaced by a check badge), deep links in captions.
