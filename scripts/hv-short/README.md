# HV short renderer (P467 lane)

A Hadith Verifier "fabricated vs authentic" short, drawn in HTML and recorded frame by frame - no image
or video AI. One config per short in `shorts/<slug>.json`; nothing to copy into out/ any more.

    python scripts/hv-short/hv_short.py scripts/hv-short/shorts/<slug>.json tts      # narration via /api/tts (dev server on :3002)
    python scripts/hv-short/hv_short.py scripts/hv-short/shorts/<slug>.json cfg      # phases -> out/<slug>-render.json
    python scripts/hv-short/hv_short.py scripts/hv-short/shorts/<slug>.json render [--langs en ru]

Config: slug, claim_ar (Arabic on the claim card), grade_ar (e.g. موضوع), bed, and per language: text
(operator-approved narration), marks (3 phrases where the stamp, the authentic card and the CTA start),
L (labels k, tr, stamp, src, dorarw, authh, autht, ref, cta1). `hv_short.py` refuses a config with a
missing label or a mark that is not in the narration. Tests: test_hv_short.py.

Shipped: hv-rajab-fake (R338-R341), hv-five-nights (R354-R357), hv-rajab-27 (R534-R537).
Rules kept: no people, no moon or crescent (the HV mark is a check badge), deep links in captions.
