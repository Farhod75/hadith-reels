# Self-Upskilling Watchlist

> **Why this file exists.** ElevenLabs released v4 on 2026-09-28. It was found on
> 2026-10-03 by accident, while auditioning a Russian voice for an unrelated
> reason — six days, and only because something else was being changed. Nothing
> in this project watches the tools it is built on. Kling has been a major
> version behind since February and FLUX since last November, and neither was
> noticed at all.
>
> **Cadence: once a week.** Agent 11 (`upskilling`) owns this when it is built.
> Until then a human or the session assistant runs it. Record the date checked
> even when nothing changed — "last checked" is the value, not "last updated".

**Last checked:** 2027-01-01
**Next due:** 2027-01-08

> **This date is now enforced.** `audit-docs.py` fails the push when it
> passes (P332). Before that it was a line in a file that was missed three
> times out of five recorded runs - including the run that declared FLUX 2
> current three days after FLUX 3 shipped.

---

## Versions in use vs available

| Tool | In use | Where it is set | Latest known | Status |
|---|---|---|---|---|
| ElevenLabs TTS | `eleven_v4` | `app/api/tts/route.ts` fallback | v4, v4 Turbo | CURRENT, re-confirmed 2026-10-22 BY PROBE — `eleven_v4` and `eleven_v4_turbo` both return audio; `eleven_v5` and `eleven_v5_turbo` both return `model_not_found`. No v5 exists (P193) |
| Kling video | `fal-ai/kling-video/v3/pro` | `scripts/generate-scene.ps1` | **Kling 4.5 Preview on fal (seen 2026-12-18)**; Kling 4.0 API open since 2026-10-31 | **BEHIND - re-checked 2027-01-01 (fal Kling list unchanged, nothing newer than 4.5 Preview) and 2026-12-18: fal lists `kling/v4.5-preview/image-to-video` and `/text-to-video` (1080p, 3-45 s, 480p Draft Mode); default in generate-scene.ps1 is still `fal-ai/kling-video/v3/pro`.** Was BEHIND one major version since 2026-10-31. fal has announced public API access to all customers; 30s native generation with audio, up to 15 references, 10 keyframes. The 2026-10-22 row said "coming soon" and that is no longer true. Re-fetched 2026-10-31 (run d): model page shows an API tab, endpoint id `kling/v4/image-to-video`, $0.157/s at 720p and $0.235/s at 1080p, 3-30s clips; eval still open — see open evals |
| FLUX stills | `fal-ai/flux-2` | `scripts/generate-image.ps1` | **FLUX 3.1 Image, 2026-12-03** (FLUX 3 Image 2026-10-01); fal endpoint `blackforestlabs/flux-3.1/text-to-image` listed 2026-12-18 | **BEHIND (default in generate-image.ps1 still `fal-ai/flux-2`, re-checked 2026-12-18)** — re-confirmed 2026-10-22: FLUX 3 is callable at `blackforestlabs/flux-3/text-to-image`, $0.048 per 1 MP image. See open evals |
| Claude (generation) | `claude-sonnet-5` | `app/api/generate-reel/route.ts` | **`claude-sonnet-5-6`, `claude-opus-5-6` (2026-12-21)** | **Newer models available, re-checked 2027-01-01:** release notes 12-18..12-22 add Sonnet 5.6 ($2/$10 per MTok; thinking always on, default effort `medium`; code written for 5.5 can break) and Opus 5.6; no deprecations, retirements or price changes to existing models. A switch re-rolls the generator's additions, so the eval is the four blocks. Earlier: Release notes 2026-12-03..12-18 (fetched 2026-12-18): no new model ids, deprecations, retirements or price changes. Check model list quarterly |
| Playwright | `@playwright/test` **1.66.1** (pinned exact, upgraded 2027-01-01) | `package.json` | **1.66.1 (npm, re-seen 2027-01-01)** | **CURRENT 2027-01-01.** 1.66 release notes list breaking changes to watch on the next upgrade: `locator.waitForFunction()` now awaits async predicates, aria snapshots include `[required]`, cookies set with `url` use the RFC 6265 default path. Not upgraded unattended. Earlier note on 1.65: 1.65 adds Bun runner support, a failures reporter, an exclusive test lock; drops Node.js 20 testing (we run Node 22 locally and in ci.yml - no blocker) and changes TypeScript class-field initialisation (re-run the suite after upgrading). Not upgraded unattended. Previous: **CURRENT since 2026-10-31 (P333); ci.yml unpinned to `ubuntu-latest`.** Was BEHIND four minor versions. 1.61 is the release that adds Ubuntu 26.04 support** — the version that would let `.github/workflows/ci.yml` drop its `ubuntu-24.04` pin (P314). **Added to this watchlist 2026-10-31, and the omission is the finding:** CI went red for 31 consecutive runs on this toolchain while the file that exists to watch the project's tools did not list it |
| Whisper (ASR) | local `openai-whisper` | PATH | ElevenLabs **Scribe v2** | Scribe v2 PROBED 2026-10-15, verdict recorded below. Re-checked 2026-10-22: no Scribe v3 exists; latest is v2 plus a `scribe-v2-medical` variant. Nothing new to evaluate |

## Official sources

Where each tool announces change. **A source is only listed once it was
actually fetched**, with the date and what it showed; an unverified URL is
marked as such. Release notes say what shipped - the probe in the next
section says whether it works for us.

| Tool | Where to look | Last fetched | What it showed |
|---|---|---|---|
| Claude API / models | https://platform.claude.com/docs/en/release-notes/overview | 2027-01-01 | **2027-01-01:** entries 12-18..12-22. 12-21: Claude Opus 5.6 (`claude-opus-5-6`, $4/$20 per MTok, 30-day retention unless ZDR) and Sonnet 5.6 (`claude-sonnet-5-6`, $2/$10; thinking always on, default effort `medium`, code written for 5.5 can break); new stop reason `schema_enforcement_failed` on post-5.5 models with structured outputs or strict tools. 12-22: Resumable Messages beta; cost reports may carry `null` model/product. No deprecations, retirements or price changes to existing models. **2026-12-18:** entries 12-03..12-18 add no models, deprecations, retirements or price changes; features only (MCP tool images beta, TLS certs move to P-384 keys, async tools, Plugins API GA, Rust SDK beta, OpenTelemetry export GA). Text after this point in the cell is the 2026-11-16 run: npm (package.json vs `npm view`), Next.js, Kling/fal, ElevenLabs (news only, no paid probe) | Ran 1 day overdue - audit-docs failed the push on it again (P332). **npm behind:** next 16.4.5 vs 16.4.6 (bug-fix release 2026-11-09; the November security fixes are in 16.4.5, which we have); @playwright/test 1.65.0 vs 1.65.1 (patch); react 19.2.4 vs 19.3.1; @supabase/supabase-js 2.105.4 vs 2.119.0; @anthropic-ai/sdk 1.4.0 vs 1.9.0; @fal-ai/client 1.10.1 vs 1.11.0; remotion 4.0.460 vs 4.0.544; typescript 5 vs 7.0.2 (major). None upgraded unattended. **Kling 4.0 Flash** (cheaper, faster) reported on fal 2026-11-04 (kling/v4/flash) - add to the Kling 4.0 eval. **ElevenLabs Scribe v3** (speech-to-text) launched 2026-11-10 - a new lead for P078 (UZ/TJ subtitles); needs a probe, which is a paid call for the operator. **ElevenLabs PROBED later the same day on the operator's yes (out/el-probe-2026-11-16.txt):** TTS `eleven_v4` returns audio; `eleven_v5`, `eleven_v5_turbo`, `eleven_v4_5` return model_not_found - v4 is still current. Speech-to-text on the #6724 story narrations: **Scribe v3 UZ** is word-for-word right but in LATIN script (auto-detected uzb; also with language_code=uzb); Scribe v2 on the same file wrote Cyrillic, near-verbatim, detected as rus. **Scribe v3 TJ** writes Persian (Arabic) script, even with language_code=tgk - unusable for TJ subtitles; v2 the same. Lead for P078: a UZ narration check is possible by comparing Scribe v3 against derive-uzbek-latin of the draft. **Kling 4.0 TRIED on a #1521 still (2026-11-16, operator's yes):** `generate-scene.ps1 -Model kling/v4/image-to-video` submitted and the queue reported COMPLETED after 0.5 s of inference, then the result fetch returned 422 - no video. The request body built for v3 (`image_url`, `duration` '10', `aspect_ratio`) is not what v4 accepts; and the status lives at `queue.fal.run/kling/v4/requests/<id>/status` (the v3-style paths answer 404/405). generate-scene.ps1 needs a v4 input schema from the model page before an A/B is possible - the eval stays open. The same still on Kling 3.0 Pro drew an arcing water jet like a fountain pipe (re-run with an explicit 'no jets'). Not verified: FLUX/BFL page, Claude API model list, Claude Code release notes. |
| 2026-11-08 | Entries since 10-30: Console IP allowlist (11-05), text watermark on Mythos 5 / Opus 4.7 / Sonnet 4.6 (11-03), message threads beta (11-02). No new model ids, deprecations, Batches or price changes. Fetched as overview.md (the HTML page is not reachable from the assistant) |
| Claude Code | https://code.claude.com/docs/en/hooks , https://code.claude.com/docs/en/settings | 2026-10-31 | Hook schema (event -> array of matcher groups); SessionStart stdout enters context; unknown/invalid entries are skipped (P334). Installed CLI here: 2.1.223 |
| Claude Code settings schema | https://json.schemastore.org/claude-code-settings.json | referenced 2026-10-31 | Named by the settings docs as the published schema; `.claude/settings.json` now points `$schema` at it so VS Code validates |
| Prompt practice (GenAI) | https://claude.com/blog/best-practices-for-prompt-engineering | earlier - see Practice section | Already used for the Practice section below |
| Playwright | https://playwright.dev/docs/release-notes | 2027-01-01 | **2027-01-01:** still 1.66 at the top (no date, no 1.66.x patch listed); npm has 1.66.1. Earlier: Newest section is **1.66** (page shows no date and no 1.66.x patch; npm has 1.66.1). Adds retry rules and a `deferred` retry strategy, per-project `webServer`, `locateOnlyVisible`, MP4 screencast (Chromium). Breaking items listed in the version row. Earlier: 1.65.0 released 2026-11-05 |
| GitHub runner images | https://github.com/actions/runner-images/releases , https://github.blog/changelog/2026-06-11-new-runner-images-in-public-preview/ | 2026-10-31 (d) | Newest releases 2026-10-26/28 image updates incl. Ubuntu 26.04/24.04/22.04. An `ubuntu-latest` -> 26.04 in November 2026 announcement was reported in a truncated part of the page - NOT verified verbatim. Migration tracked in actions/runner-images#14748 (P314) |
| Supabase | https://supabase.com/changelog | 2027-01-01 | **2027-01-01:** entries 12-18..12-23 are .NET SDK / typegen / ASP.NET Auth items and one security note (fork PR preview build, no customer impact). Breaking 12-21: the `http` extension now installs only in the `extensions` schema - relevant only if HR installs `http` (not checked). Nothing about supabase-js. Earlier: Entries 11-10..12-18. Only supabase-js-tagged item: Storage Versioning public alpha (12-01). Breaking 12-02: Storage signed URL tokens require an expiration claim - relevant only if HR mints its own signed-URL tokens (not checked). |
| fal (Kling, FLUX hosting) | https://blog.fal.ai/ and the model page per endpoint | 2027-01-01 (Kling list); 2026-12-18 (FLUX list) | **2027-01-01:** Kling list unchanged - 4.5 Preview still the newest shown (page tail truncated). fal.ai/explore/black-forest-labs returned a 2026-10-26 stored copy - FLUX not verified this run. Earlier: fal.ai/models?keywords=kling: **Kling 4.5 Preview** (`kling/v4.5-preview/text-to-video`, `/image-to-video`, 1080p, 3-45 s) is the newest Kling. fal.ai/explore/black-forest-labs: **FLUX 3.1** family (`blackforestlabs/flux-3.1/text-to-image`, `/edit-image`, image/reference/text-to-video incl. `fast/`) |
| Black Forest Labs (FLUX) | https://bfl.ai/models/flux-3-video | earlier | FLUX 3 - see Open evaluations |
| ElevenLabs | https://elevenlabs.io/docs/api-reference/speech-to-text/convert | earlier | **Changelog index not fetched** (blocked here). Probe with a call, per the rule below - that is the operator's paid call |
| Next.js | https://nextjs.org/blog | 2027-01-01 | **2027-01-01:** no post after 2026-12-16. **HR now on 16.5.3 (package.json and node_modules) = npm latest, so the 2026-12-15 security patch (16.5.2) is applied.** Earlier: **December 2026 security release (2026-12-15): patched in 16.5.2 and 15.5.31 only** - five High (Server Action redirect-chain credential disclosure, unsafe distDir, HEAD on streaming Route Handlers DoS, two Image Optimization DoS), three Medium (cross-origin Link prefetch XSS, proxy duplicate-query bypass, Turbopack font CA trust); proxy bypasses now classed as bugs. **HR is on 16.5.1 - not patched; npm latest 16.5.3.** 2026-12-16: Next 17 drops webpack in early 2027; Next 16 LTS extended to late 2028. Earlier: November 2026 security release published **2026-11-03**: patched 16.4.5 and 15.5.29 only, no 16.2.x backport (cache-components disclosure, Edge cookie header, image SVG bypass, compressed-response framing). **HR already on 16.4.5 (fc1881c, 2026-11-03). HV (hadith-verifier) is on Next 14.2.35 - outside both supported lines** - recorded in OPEN_ITEMS for the operator |

## How to check each, without trusting a release note

- **ElevenLabs** — probe the TTS endpoint with a candidate `model_id` and a two-word
  string. A valid id returns audio, an invalid one returns an error. The models
  endpoint needs a scope this key does not have, so probing is the reliable path.
  **Then audition on OUR OWN Cyrillic** before switching: P193 exists because v4
  fixed three Tajik words and broke an Uzbek one that had been safe for 105 reels.
- **Kling / FLUX** — fal.ai model ids are path-shaped. A new version is a new path;
  the old one keeps working. Changing either one re-rolls every scene prompt we
  have tuned, so evaluate at a SET boundary with the same prompt on both models.
- **Claude** — model string in the generation route. A model change re-rolls the
  generator's additions (P191/P195), so the eval is the four blocks, not the API.

## Open evaluations

- **Kling 4.0 — ANNOUNCED, NOT CALLABLE. Checked 2026-10-22.** Live on fal in
  the playground and fal Agent; the model page says **"API access is coming
  soon."** So `fal-ai/kling-video/v3/pro` is still the latest version we can
  actually call, and the CURRENT row above is accurate rather than behind.

  Two things to carry to the day it opens:

  1. **The path shape changes.** 4.0 is `kling/v4/image-to-video` — no
     `fal-ai/` prefix, no `kling-video` segment. `generate-scene.ps1`'s version
     handling was written around `fal-ai/kling-video/vN/...`. This is the same
     unguarded-path concern already recorded for `flux-3` below, now with a
     second instance, which makes it a shape problem rather than a one-off.
  2. **Specs worth having:** 3–30s clips (v3 tops out well below that, which is
     why `-FitScenes` exists), up to 10 keyframes, 21:9, stereo audio, 8,000-token
     prompts. 4.0 Flash has been in limited early access since 2026-09-28 and
     caps at 20s. Pricing $0.157/s at 720p, $0.235/s at 1080p — against four 10s
     clips per set that is roughly $9.40 at 1080p, about 2.7x the current
     $3.50 for a set.

  Evaluate at a SET boundary with the same prompt on both models, per the rule
  above. Do not adopt mid-set: it re-rolls every scene prompt we have tuned.

  Sources: https://fal.ai/learn/tools/what-is-kling-4-0 · https://fal.ai/models/kling/v4/image-to-video

- ~~**Kling 3.0**~~ — **EVALUATED AND ADOPTED 2026-10-11.** Multi-shot generation and 15s clips (2.6 Pro is capped at 10s,
  which is why `-FitScenes` exists). No known defect in 2.6 Pro drives this; it
  is simply a major version behind. Evaluate at a SET boundary, same prompt on
  both models, because a model change re-rolls every scene prompt we have tuned
  — and because P193 showed that what one model gets right is not inherited.
  **Checked 2026-10-11:** live on fal as `fal-ai/kling-video/v3/pro/image-to-video`,
  with `v3/standard` and `v3/4k` beside it. `duration` 3–15s. `multi_prompt`
  gives per-shot prompts, `elements` 1–3 reference images per character,
  `shot_type: intelligent` lets the model structure the shots. **$0.112/s audio
  off against 2.6 Pro's $0.07/s — 1.6×, and seconds of clip per reel are
  fixed by the narration, so 15s clips buy fewer cuts, not fewer seconds.** The
  eval was blocked by P214 first: the audio-off guard was scoped to `v2\.6`, so
  the v3 half would have generated audio and cost $1.68 for a clip that cannot
  be compared against a silent one.
  **VERDICT — ADOPTED.** One still (`b5027-matn-1.jpg`), one prompt, both
  models, 10s each, at the #5027 set boundary. Both returned 1080x1920, 24fps,
  10.04s, zero audio streams. **3.0 wins on light:** it cast defined
  window-pane shadow bars across the left page, physically coherent with the
  window in frame, where 2.6 gave an undifferentiated warm patch; parchment
  fibre and cloth weave are crisper too. **One regression:** 3.0 reads motion
  instructions more aggressively — “a very slow gentle push” travelled far
  further than on 2.6 — so phrase camera moves conservatively. Default switched
  in generate-scene.ps1; 2.6 Pro still reachable with -Model.
  **The larger finding was not the one under test:** BOTH models preserved real
  Arabic composited onto the still, letterforms and tashkeel intact through all
  10s at 24fps. Rendered text survives i2v animation — the project had assumed
  it would not. Method recorded under Practice below.
  Caveat on the verdict: three sampled frames per clip were compared, not
  motion. Mid-clip flicker or shimmer would not have shown.
- ~~**FLUX 2**~~ — **EVALUATED AND ADOPTED 2026-10-04.** The m2963 steps prompt
  asked for a camera at the TOP of a staircase looking DOWN — the hadith's
  instruction as camera direction. v1.1 returned six consecutive upward shots
  across two prompts and the concept was abandoned as an unbreakable model prior.
  flux-2 rendered it correctly on variants 1 AND 2 of a single call, from the
  same prompt text, with no code change — the script already accepted -Model.
  **The concept was never the problem.** Default switched in generate-image.ps1.

## Practice, not tools

- **2026-10-11 — real Arabic can be composited onto a still and survives Kling.**
  FLUX cannot write Arabic: three `b5027-page` variants came back as convincing
  gibberish, and that matters most exactly where the text is the subject. A
  near-correct ayah would be worse than an obviously decorative one, so scripture
  is never rendered by the model. The method, free per use once set up: FLUX a
  BLANK page — describe the emptiness as a STATE (“bare unmarked parchment, faint
  dry ruling lines the only marks crossing them”), per R026 — then render the real
  text with Pillow using the RAQM layout engine (HarfBuzz shaping gives correct
  joining and tashkeel; pass direction=“rtl”), perspective-warp it onto the page
  quad, and MULTIPLY it into the parchment so it absorbs instead of sitting on top.
  Amiri is the right face and comes from npm (`@fontsource/amiri`, woff2 -> ttf via
  fontTools): GitHub release downloads are not reachable from the session container
  and Windows ships no manuscript Naskh.
  **Keep the categories straight.** A page carrying a HADITH matn is a hadith
  manuscript, not a mushaf. Putting the matn on something that reads as a Quran
  conflates the two, which is the one confusion this channel cannot afford.

- **2026-10-04 — Anthropic's prompting guidance: tell the model what TO do, not
  what NOT to do.** `generate-reel/route.ts` is twenty rules, nearly all NEVER.
  This project already found the same principle independently as **R026** — on
  scene prompts, negations reinforce what they forbid, which is why absence is
  written as a state ("still and unattended") rather than as "no people". That
  finding was never carried from images across to text. Rules 17-20, added the
  same day this was read, are also negative. Rewriting the rule list in positive
  form is an open task, and a measurable one: the test is whether a generation
  comes back without the four additions.
  Source: https://claude.com/blog/best-practices-for-prompt-engineering
- Also in that guidance and not yet applied here: give the model explicit
  permission to say it does not know, rather than only forbidding invention.
  Rule 2 tells it to explain the teaching instead of constructing an incident,
  which is close — but nothing in the prompt lets a field come back empty.

- **FLUX 3 Edit — FIRST PRODUCTION USE 2026-10-31 (abudawud-4811).**
  `blackforestlabs/flux-3/edit-image`, prompt + `image_urls` (a data URI is
  accepted), one 765x1360 image back, $0.048 per 1 MP. Removed a sun from
  between a figure's hands and redrew the palms behind it on the first call,
  leaving everything else intact - where a local OpenCV fill had failed. The
  input schema could not be read (robots), so only the two documented fields
  were sent. Not yet a script: the call lives in `out/edit_4811_f3.ps1`.
  Text-to-image stills still go through `fal-ai/flux-2` - see the next item.
- **FLUX 3 Image — NOT EVALUATED, and we are a major version behind again.**
  `blackforestlabs/flux-3/text-to-image` is live on fal; stills still go through
  `fal-ai/flux-2`. The DATES are the finding: **FLUX 3 Image launched 2026-10-01,
  three days BEFORE the 2026-10-04 check that adopted FLUX 2 and recorded it as
  CURRENT.** FLUX 3 had been reachable on fal since early access on 2026-07-23,
  with the Video API on 2026-08-04. The weekly check this file exists to institute
  missed a major version that was already shipping — the same failure the header
  describes, occurring inside the process meant to prevent it. Evaluate at a SET
  boundary: one still, same prompt, both models, per the rule above.
  Sources: https://bfl.ai/models/flux-3-video · https://fal.ai/explore/black-forest-labs

- **FLUX 3 Video as a Kling alternative — NOT EVALUATED.** Clips to 20s (Kling
  3.0 caps at 15s, 2.6 Pro at 10s), up to 4K, with OPTIONAL NATIVE AUDIO. Before
  any probe, widen P214's guard: it is scoped to `v2\.6`, so it already failed to
  cover `v3` once and would not cover a `flux-3` path either. An unguarded
  audio-on generation is a paid clip that cannot be compared against a silent one.
  Same set-boundary rule, and longer clips buy fewer CUTS, not fewer seconds,
  because seconds per reel are fixed by the narration.

- ~~**ElevenLabs Scribe v2 for UZ/TJ subtitles**~~ — **PROBED 2026-10-15.
  VERDICT: does NOT close P078, and for TJ it is WORSE than Whisper.** Six calls
  against `scribe_v2` on the ~20s #6570 moral mp3s, each language with and
  without `language_code`, since the hint could itself steer the script:

  | audio | language_code | detected | OUTPUT SCRIPT |
  |---|---|---|---|
  | UZ | `<auto>` | `eng` @ 0.29 | LATIN |
  | UZ | `uzb` | `uzb` @ 1.00 | LATIN |
  | TJ | `<auto>` | `fas` @ 0.97 | PERSO-ARABIC |
  | TJ | `tgk` | `tgk` @ 1.00 | PERSO-ARABIC |

  UZ returns Latin exactly as Whisper does, so P078's premise is unchanged. TJ is
  worse: at `language_code=tgk` and probability 1.0 it still returns PERSO-ARABIC,
  not Cyrillic — Scribe treats `tgk` as Persian orthography. That is not a
  transliteration gap but a different script, and further from the channel's
  Cyrillic than Whisper's Latin was.

  **The transcripts are ACCURATE, which leaves one opening for UZ only.** Scribe
  returned `Ixlos bilan o'z ichingdan "La ilaha illallah" deb ayt. Payg'ambar
  sallallahu alayhi vasallam shafaatidan eng baxtli bo'ladigan kishi...` — correct
  wording, and it placed the apostrophe as tutuq belgisi in `o'z` and
  `Payg'ambar`, the exact character class that broke #6423 UZ's kalima. The
  library already holds `text_uzbek_latin`. So `stt-validate.py` could compare
  Scribe's Latin output against THAT column and give UZ an automated listener for
  the first time, retiring "nothing automated hears these" for one of the two
  languages. Subtitles stay off regardless (P078 is about burn-in); this would be
  validation only. OPEN TASK, not done.

  TJ has no equivalent path: there is no `text_tajik_arabic` column, and
  transliterating Cyrillic Tajik into Perso-Arabic to compare is a research
  project, not a check. TJ stays with the human narration check as its only
  listener.

  Also measured: `<auto>` misread Uzbek as English at 0.29 confidence. If Scribe
  is ever wired in, `language_code` is mandatory, not an optimisation.

  Endpoint `POST https://api.elevenlabs.io/v1/speech-to-text`, header `xi-api-key`,
  multipart `file` + `model_id=scribe_v2` + optional `language_code` (ISO-639-1/3).
  Source: https://elevenlabs.io/docs/api-reference/speech-to-text/convert

## Log

| Date | Checked | Found |
|---|---|---|
| 2027-01-01b | npm upgrade (operator «да») | @anthropic-ai/sdk 1.4.0 -> 1.25.0, @playwright/test 1.66.0 -> 1.66.1 (pinned exact), remotion and @remotion/* 4.0.549 -> 4.0.553, @supabase/supabase-js 2.120.0 -> 2.121.0. `tsc --noEmit` and `next build` exit 0; the pre-push suites ran. Still behind, each its own decision: react 19.3.1, typescript 7.1.2, eslint 10, dotenv 18, @types/node 26. `npm audit`: 11 findings (4 moderate, 7 high) in transitive packages, not touched. |
| 2027-01-01 | npm (package.json + node_modules vs `npm view`), Playwright release notes, Claude API release notes, Next.js blog, Supabase changelog, fal Kling list, Claude Code (npm only) | Scheduled weekly run, one day before due. AGENT_STATUS (08:46 cross-check) reported nothing wrong about tools or this file, only that this review was due. **Next.js now CURRENT: 16.5.3 = npm latest, so the 2026-12-15 security patch is applied** (open since 12-18). **npm behind:** @playwright/test 1.66.0 vs 1.66.1; react/react-dom 19.2.4 vs 19.3.1; typescript 5.9.3 vs 7.1.2 (major); @supabase/supabase-js 2.120.0 vs 2.121.0; @anthropic-ai/sdk 1.4.0 vs 1.25.0; remotion 4.0.549 vs 4.0.553. Current: next and eslint-config-next 16.5.3, @fal-ai/client 1.11.0. **Claude API:** Sonnet 5.6 / Opus 5.6 (12-21) newest; we run claude-sonnet-5; no retirements. **Claude Code CLI:** installed 2.1.322, npm 2.1.358. **Kling:** 4.5 Preview still newest on fal; we are on v3/pro. **Supabase:** `http` extension now only in the `extensions` schema (breaking, 12-21). None upgraded unattended. Not verified: FLUX (fal BFL list returned a 2026-10-26 stored copy), GitHub runner images (2026-10-30 stored copy), ElevenLabs (paid probe; changelog not fetched), Whisper/Scribe, Claude Code docs. |
| 2026-12-26 | npm latest versions, Next.js blog, Claude API release notes | Ran 1 day overdue - audit-docs failed the push on it (P332). **Next.js:** HR installed 16.5.1, latest 16.5.3; the 2026-12-15 security patch (16.5.2) is still not applied. No Next.js post after 12-16. **npm behind:** @playwright/test 1.66.0 vs 1.66.1; @anthropic-ai/sdk 1.4.0 vs 1.25.0; @supabase/supabase-js 2.120.0 vs 2.121.0. None upgraded unattended. **Claude API:** 2026-12-21 added claude-opus-5-6 and claude-sonnet-5-6 (code written for 5.5 can break); no retirements or price changes listed; we run claude-sonnet-5. Not verified: Playwright release notes, Supabase changelog, fal models, ElevenLabs, Claude Code release notes. |
| 2026-12-18 | npm (package.json vs `npm view`), Playwright release notes, Next.js blog + December security post, Claude API release notes, Supabase changelog, fal model lists (Kling, FLUX) | Scheduled weekly run, on time. **Next.js: HR on 16.5.1 is NOT on the 2026-12-15 security patch (16.5.2; npm latest 16.5.3)** - 5 High / 3 Medium; needs an upgrade, not done unattended. **npm behind:** next 16.5.1 vs 16.5.3 (and eslint-config-next 16.5.1); @playwright/test 1.66.0 vs 1.66.1; react/react-dom 19.2.4 vs 19.3.1; typescript ^5 vs 7.1.2 (major); @supabase/supabase-js ^2.120.0 vs 2.120.1; @anthropic-ai/sdk ^1.4.0 vs 1.23.0; remotion ^4.0.460 vs 4.0.550. Current: @fal-ai/client 1.11.0. **Kling 4.5 Preview** now on fal (3-45 s, 1080p) - we are on v3/pro, eval open. **FLUX 3.1** text-to-image on fal (`blackforestlabs/flux-3.1/text-to-image`) - we are on flux-2. **Claude API:** no new models/deprecations 12-03..12-18. **Supabase:** Storage signed-URL tokens now need an expiration claim (breaking, 12-02). Installed Claude Code CLI: 2.1.322. Not verified: ElevenLabs (paid probe; changelog not fetched), Claude Code release notes, GitHub runner images (fetch returned a 2026-10-30 stored copy), Whisper/Scribe. |
| 2026-12-13b | npm upgrade (operator «да») | Upgraded after the weekly check: @playwright/test 1.65.0 -> 1.66.0 (pinned exact), @fal-ai/client 1.10.1 -> 1.11.0, @supabase/supabase-js 2.105.4 -> 2.120.0. `tsc --noEmit` exit 0. Still behind, each its own decision: @anthropic-ai/sdk 1.4.0 vs 1.20.0, remotion 4.0.460 vs 4.0.549, react 19.2.4 vs 19.3.1, typescript 5 vs 7.0.2. Header dates unchanged (no new check ran). |
| 2026-12-13 | npm (package.json vs `npm view`), Claude API release notes, Next.js security blog, FLUX/BFL news | Ran 1 day overdue - audit-docs failed the push on it (P332). **Next.js:** HR now on 16.5.1, the line the 2026-12-15 security release (eight high, one medium, one low) patches - upgrade to the 16.5.x patch on release; HV (14.2.35) still unsupported (OPEN_ITEMS). **npm behind:** @anthropic-ai/sdk 1.4.0 vs 1.20.0; @fal-ai/client 1.10.1 vs 1.11.0; @playwright/test 1.65.0 vs 1.66.0; remotion 4.0.460 vs 4.0.549; @supabase/supabase-js 2.105.4 vs 2.120.0; react 19.2.4 vs 19.3.1; typescript 5 vs 7.0.2 (major). None upgraded unattended. **Claude API:** no new model since 2026-11-09; Sonnet 4.5 retired 2026-11-30, Opus 4.5 deprecated (retires 2027-01-22) - neither used here (A = claude-sonnet-5). **FLUX:** FLUX 3.1 Image shipped 2026-12-03 (BFL API, 1 MP in ~3 s, $0.015/$0.030 per image, multi-reference, 4K editing) and FLUX 3.1 Video 2026-12-09 (reference-to-video with audio, 50% off to 2026-12-23) - stills still on fal-ai/flux-2, so two versions behind; add both to the FLUX 3 eval. Not verified: ElevenLabs (paid probe), Kling (fal page), Supabase. |
| 2026-12-05 | npm (installed vs pm outdated\), Next.js security blog, fal Kling list | Ran 4 days overdue - audit-docs failed the push on it (P332). **npm behind:** @anthropic-ai/sdk 1.4.0 vs 1.17.0; @fal-ai/client 1.10.1 vs 1.11.0; @playwright/test 1.65.0 vs 1.65.2; remotion 4.0.540 vs 4.0.548; @supabase/supabase-js 2.105.4 vs 2.120.0. None upgraded unattended. **Next.js:** a scheduled security release is announced for **2026-12-15** (eight high, one medium, one low), patched on the **16.5.x** line only (16.5.0 due 2026-12-02) - HR is on 16.4.5, so upgrading to 16.5.x before 12-15 is needed to receive it; HV (14.2.35) stays outside every supported line (OPEN_ITEMS). **fal:** Kling now lists under the \kling/v4/...\ namespace (image-to-video, reference-to-video, text-to-video, video-to-video/edit) plus v4 Flash; our runs use \al-ai/kling-video/v4/image-to-video\ and still work (#15, 2026-11-30). Not verified: Claude API release notes, ElevenLabs (paid probe), Supabase, FLUX. |
| 2026-11-24 | npm (installed vs `npm view`), Claude API release notes (via search), Next.js security blog, fal Kling list | Ran 1 day overdue - audit-docs failed the push on it again (P332). **npm behind:** next 16.4.5 vs 16.4.6 (bug fixes; the November security fixes are in 16.4.5); @playwright/test 1.65.0 vs 1.65.1; react 19.2.4 vs 19.3.1; @supabase/supabase-js 2.105.4 vs 2.119.2; @anthropic-ai/sdk 1.4.0 vs 1.14.0; @fal-ai/client 1.10.1 vs 1.11.0; remotion 4.0.540 vs 4.0.547; typescript 5.9.3 vs 7.0.2 (major). None upgraded unattended. **Next.js:** no security release after 2026-11-03. **Claude API:** latest entry 2026-11-09 (Claude Fable 5.2; fast mode without a beta header); Opus 4.8 fast mode is removed 2026-11-30 - not used here. **fal:** Kling v4 and v4 Flash endpoints listed; **Kling Image 4.0** (`kling/v4/long-image`, announced 2026-11-17) is new - a candidate for stills next to FLUX 3. Not verified: ElevenLabs (paid probe), Supabase changelog, Playwright release notes. |
| 2026-11-08 | Claude API, Next.js, Playwright, Supabase, fal (Kling/FLUX); ElevenLabs not probed (paid call) | Ran 1 day overdue - audit-docs failed the push on it (P332 working). **Playwright 1.65.0 shipped 2026-11-05** (we pin 1.64.1; Node 22 so its Node 20 drop does not bite) - not upgraded unattended. **Next.js security release 2026-11-03: HR already patched (16.4.5); HV still on Next 14.2.35, an unsupported line** - OPEN_ITEMS. Claude: no new model ids. Kling 4.0 and FLUX 3 evals still open. |
| 2026-10-31d | npm (package.json vs `npm view`), Playwright, Claude API, Next.js, Supabase, runner images, fal/Kling | Scheduled weekly run; header dates already 2026-10-31/2026-11-07 from run c, left unchanged. **npm behind:** next 16.2.6 vs 16.4.3 (Next.js November security release announced 2026-10-27); react/react-dom 19.2.4 vs 19.3.1; typescript 5.9.3 vs 7.0.2 (major); @supabase/supabase-js 2.105.4 vs 2.118.0; @anthropic-ai/sdk 0.95.2 vs 1.3.0 (major); remotion 4.0.460 vs 4.0.539. Current: @playwright/test 1.64.1, @fal-ai/client 1.10.1. Kling 4.0 endpoint id and pricing now read off the model page. Next.js blog fetched for the first time. **Not verified:** ElevenLabs (paid probe), BFL/FLUX page, Claude Code release notes, Whisper/Scribe, `ubuntu-latest` -> 26.04 announcement (seen only in a truncated summary). |
| 2026-10-31c | Playwright (upgraded), Claude Code hooks, sources | Playwright 1.64.1 installed and CI unpinned (P333). Reading the Claude Code hooks reference to wire the index found that **this repo's hooks had never run** (P334). Official sources section added; two URLs marked unverified rather than listed as checked. |
| 2026-10-31 | Kling, FLUX, Playwright, ElevenLabs (not probed) | Ran **2 days overdue — and for the first time something said so**: `audit-docs.py` now fails the push on this file's own due date (P332). **Kling 4.0 API OPENED** since the 22nd, so the Kling row flips from current to behind. **Playwright found at 1.60.0 against 1.64, and was not on this watchlist at all** despite being the toolchain behind 31 red CI runs; 1.61 is what unpins ci.yml. FLUX 3 still outstanding since 2026-10-01 — fifteen stills were generated on flux-2 on 2026-10-30 because this file was not read. ElevenLabs not probed: the rule here is probe-don't-trust and that is a paid call, left for the operator. |
| 2026-10-04 | ElevenLabs, Kling, FLUX, Anthropic guidance | v4 already adopted same day (P193). Kling 3.0 and FLUX 2 both behind, neither previously noticed. Anthropic positive-instruction guidance vs 20 NEVER rules. |
| 2026-10-04 | FLUX 2 evaluated | ADOPTED. Rendered on the first call a shot v1.1 refused six times. Kling 3.0 still open. |
| 2026-10-11 | Kling 3.0 | ADOPTED as `v3/pro`. Logged retroactively on 2026-10-15 — the eval happened but neither this Log nor the header date was updated, against this file's own rule that the date CHECKED is the value. |
| 2026-10-15 | ElevenLabs, Kling, FLUX, ASR alternatives | Ran 4 days overdue. ElevenLabs v4 still newest, no v5, so the v4 pronunciation watch-list rows stay validly scoped. Kling 3.0 current. **FLUX 3 Image found — shipped 2026-10-01, three days before the check that called FLUX 2 current.** New lead: Scribe v2 may close P078 for UZ/TJ; output script undocumented, needs a probe. |
