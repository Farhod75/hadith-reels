# reel-creation-pipeline.md
# Hadith Reels — Production Pipeline

> **Owner:** Farhod Elbekov
> **Last verified:** 2026-08-31 (voice table and concat gap corrected; kids path
> last re-verified end to end 2026-08-11 on Bukhari #8)
> **Companion docs:** `reel-tracker.md`, `fix_patterns.md`, `agent-architecture-roadmap.md`

## Two pipelines

The channel produces two kinds of reel and they share almost nothing after the
admin UI:

| | Kids | Adults |
|---|---|---|
| Visual | Talking mascot (lamb), lip-synced | Animated scenes or looped background |
| Renderer | `render-mascot-reel.ps1` | `render-reel.ps1` |
| Subtitles | None | EN/RU/UZ/TJ: our text + Scribe v3 word timings (scribe-srt.py, P422/P423). AR: Whisper SRT |
| Wrapper | `make-kids-reel.ps1` — one command | None; run steps by hand |

**The kids path below is current and verified. The adults path further down is
older; treat it as a guide and verify against the scripts before relying on it.**

---

# PART 1 — KIDS REELS (current)

## Prerequisites

```powershell
cd "C:\QA\Hadith verification AI app\hadith-reels"
npm run dev -- -p 3002          # separate window
$env:FAL_KEY                     # must be ~69 chars; set permanently via
                                 # [Environment]::SetEnvironmentVariable(...,'User')
```

`make-kids-reel.ps1` validates all of this at Step 0 and fails loudly before
spending anything.

## Folder layout (P106)
out/
├── backgrounds/ nasheeds + background video (shared, never moves)
├── refs/ FLUX source stills, low-res mascot references
├── data/ candidates.json, translations, sourcing state
├── work/ CURRENT set only — {style}/{slug}/{lang}/
├── published/ archive — same shape as work/
└── _legacy/ tests and dead-convention files

Re-applied 2026-11-03 (operator): work/ had drifted to ~50 sets and out/ to 944 loose
files. `python scripts/tidy-out.py` (dry run, plan in out/_tidy_plan.csv; `--apply` moves and
writes out/_tidy_undo.ps1 - nothing is deleted) now does it at every set close:
- a published set's work/{style}/{slug} -> published/{style}/{slug}, its loose files into
  that folder's `_files/`; a set not yet published keeps its work/ folder, and its live files
  (captions, drafts, set/render/tg/clips JSON) stay at the top of out/ where the tools read them;
- folders at the top of out/ (P531): publish-js-<n>, prev<n>, qa<n>, frames of a published set -> that set's
  `_files/`; other folders -> out/_archive/dirs/; the folders the tools read stay (KEEP_DIRS in the script);
- one-off scripts, logs and commit messages -> out/_archive/{scripts,logs,commit-msgs,misc}/;
- files meant for the operator -> out/deliverables/.
Still at the top, against P106's data/: candidates*.json, candidate-translations.json and the
reports - the scripts write them there. Moving them is a code change, not a tidy.

assets/mascot/
├── lamb-boy-mosque-night-v3.png    4K, moonlit courtyard, Uzbek tyubeteika
├── lamb-girl-garden-day-v2.png     4K, sunny garden, khan-atlas ikat
├── camel-dawn-v1.png               4K, desert dawn, Chust doppa
├── hoopoe-garden-v1.png            4K, garden midday, Kyrgyz kalpak
└── bee-orchard-v1.png              4K, orchard afternoon, Tajik toqi

All five mascot stills are committed. **Never let a source asset exist only inside a
rendered video** — both were lost that way once and had to be recovered by
extracting a 480p frame and regenerating at 4K in Nano Banana Pro (see P103).

## Mascot rotation

**Adults is the default lane; kids runs weekly.** Corrected 2026-10-01 — this
section used to say "adults → kids → adults → kids → repeat", alternating set
by set, which contradicted the weekly kids cadence set on 2026-09-09 and had
already stopped matching practice (R094–R097 and R098–R101 are consecutive
adults sets). Kids goes out once every 7–10 days, measured on views, shares and
comments; adults fills the rest. Within the kids lane the mascot advances one
position through the table below. Voice follows the mascot's GENDER (P104),
so the mascot choice determines the voice in every language. The non-lamb
mascots added no new voices — a male mascot uses the male column, a female
mascot the female column.

Check the tracker's last two sets rather than counting from memory — the Mascot
stills table records which mascot each set used, and the Active reels table
shows the style.

### The five mascots

| Order | Mascot | Gender | Cap / dress | Setting |
|---|---|---|---|---|
| 1 | lamb-boy-mosque-night-v3 | male | Uzbek tyubeteika | moonlit courtyard, night |
| 2 | lamb-girl-garden-day-v2 | female | khan-atlas ikat | garden, day |
| 3 | camel-dawn-v1 | male | Chust doppa | desert, dawn |
| 4 | hoopoe-garden-v2 | male | Kyrgyz kalpak | garden, midday |
| 5 | bee-orchard-v1 | female | Tajik toqi | orchard, afternoon |

Every mascot is a Qur'anic animal in regional dress, each with its own cap,
palette and setting. The dress is deliberately not all Central Asian — the
audience is heavily Russian-speaking and includes Tatars, Chechens and
Azerbaijanis. Backgrounds are nature, never mosque architecture.

The rotation replaced the single-lamb look on 2026-09-09: kids reels were
drawing 4–180 views against 1,500–4,800 for adults, and the Instagram grid had
become fifteen near-identical lamb thumbnails.

Still to generate: horse (Tatar kalfak, female), ant (Chechen papakha, male).

### Voices by gender

| | female mascot | male mascot |
|---|---|---|
| EN | Danielle | Eric |
| RU | Arabella Calm & Mature | Maxim Calm & Neutral (P112) |
| UZ | Mini | George |
| TJ | Katherine Polished | Liam Viral |

All ElevenLabs. The model comes from `ELEVENLABS_MODEL`, default **`eleven_v4`**
since 2026-10-04 and unset in every env file, so the default is what runs.
OpenAI is fully retired from the TTS route.

New mascots must be registered in `assets/asset-registry.json` before any
render — `audit-assets.py --check <file> --lane kids` is the gate and exits 1
on an unregistered file (P117/P121).

## Step 1 — Pick and generate

`http://localhost:3002/admin` → login.

- **Style:** Kids · **Mascot:** one of the five (P158) · **Language** (defaults to RU, P158)
- Search by hadith number (exact), tag, narrator, collection, or text (P109)
- Pick the hadith, then Generate

**Switching language deselects the hadith** — by design (P108). Re-pick after
switching, or the caption ships with the previous language's text.

## Step 2 — Review the text (the step that catches everything)

Every content defect this project has shipped was caught by a human reading the
output. No test or gate has ever caught one. Read all three fields.

- **Fabrication** — no invented occasion, setting, or audience. Most hadith have
  no recorded occasion; "during a time when" is the softened form of the same
  fabrication (P103)
- **Narrator epithets** — "the great companion", "son of the second caliph".
  Plain name only; honorifics (ра, رضي الله عنه, розияллоҳу анҳу) are fine (P108)
- **Isnad verbs** — the Prophet ﷺ *said*; the companion *narrated*. Russian:
  сказал, never передал/рассказал (P108)
- **Grammar** — RU/UZ/TJ generations reliably contain 1-2 errors per set.
  Recent: добрость→доброту, бандани→бандага, Равикунандаи→Ривоятгари,
  столбов/столпов inconsistency
- **The MORAL block is application, not quotation.** Formulas bound to the matn
  stay where the matn puts them. `عز وجل` / "Mighty and Majestic" belongs in the
  STORY block and in the caption's quoted matn, and M names Allah plainly —
  M is the channel speaking, not the Prophet SAW. Its absence from M is correct
  and is not an omission. Settled on #2759 after it read as one (2026-10-05).
- **The library row is the source of truth for wording.** When the generated S
  block and `text_<lang>` differ on a word that is merely register — ғарб against
  мағриб on #2759, both correct — change S to match the DB, not the DB to match
  taste. Edit the library only for an actual defect: a missing clause, a
  non-word, ungrammatical output. Churning it on preference makes the column
  untrustworthy as a reference, which is the one job it has.
- **No seerah attribution in captions** — removed in P105. If one appears, that's
  a regression

Fields are editable textareas. Fix inline; don't regenerate — regeneration
reliably reintroduces the same errors.

## Step 3 — Generate narrations

Click Generate for Story and Moral. **The route writes both to disk
automatically** (P106):
out\work\kids{slug}{lang}\kids-{lang}-{slug}-story.mp3
out\work\kids{slug}{lang}\kids-{lang}-{slug}-moral.mp3

No download, no rename, no move. The ⬇ MP3 button still exists as a fallback.

Listen to both. `eleven_v3` varies between takes; clicking Generate again gives
a different one.

## Step 4 — One command

```powershell
.\make-kids-reel.ps1 -Lang ru -Slug bukhari-8 -Mascot camel
```

Chains: validate → concat (0.5s gap, P135) → split if over 28s → fal Fabric lip-sync
per chunk → render. Pauses before Fabric (the only paid, irreversible step);
`-Auto` skips the pause.

`-Mascot` is REQUIRED and takes `lamb-boy|lamb-girl|camel|hoopoe|bee` — there is
no default, because with five mascots one would be a silent wrong-asset path
(P157). Step 0 runs `audit-assets.py --check` on the still before any spend.

`-Resolution` defaults to **480p** ($0.08/sec against $0.15 for 720p). Side by
side at phone width the two are indistinguishable; 720p only holds up under a
hard crop. Pass `-Resolution 720p` for a set that warrants it (P164).

`-Nasheed` is optional. The picker is lane-filtered and will not repeat the
previous pick (P159) — name a bed only to override it.

**Splitting** cuts at the story/moral silence, not at maximum length. If the
story alone exceeds 28s the script stops with a clear message — shorten the text
rather than splitting by hand. RU and UZ hit this regularly; EN rarely.

Output: `out\work\kids\{slug}\{lang}\kids-{lang}-{slug}-mascot-reel.mp4`,
1080×1920.

## Step 5 — Watch

- Audio through the full length, nothing clipped
- The seam where clips join (mascot resets to the still — should land in silence)
- Nasheed audible but under the voice
- Headroom above the mascot's head stays stable (Fabric animates the whole frame,
  so objects above the head drift with head motion)

## Step 6 — Caption and publish

Caption is generated deterministically (P106): title, hadith text in the target
language, moral, reference, verify link, filtered tags. `TAG_BLOCKLIST` removes
tags that pull the wrong audience (`date` → dating content, `hellfire` → metal).

**The page link (P387).** When the hadith has a page with a sourced explanation, the caption carries
`📚 Тўлиқ ҳадис ва шарҳи: hadithreels.com/hadith/<collection>/<n>?lang=<lang>` between the reference and
the verify line - automatically, from `content/explanations/index.json`. No page, no line. Make the page
BEFORE building captions, at set start:
`python scripts/find-hadeethenc.py --hadith "Sahih Muslim #2564"` (read-only; prints the HadeethEnc id or
`none`/`variant`), then `python scripts/fetch-explanation.py --hadeethenc <id> --library-id <uuid>` (dry
run; add `--commit`). `none` means no page for now - publish without the line.

**NO LONGER A GAP — P150 fixed it in code.** `lib/refs.ts` localises the
reference line. `buildRef()` emits the localised collection WITH the Latin name
in parentheses, the narrator localised only, and `№` rather than `#`:
`📖 Сахих аль-Бухари (Sahih al-Bukhari) №1903, Абу Хурайра`. The Latin form is
DELIBERATE: collection plus number is the citation, what a viewer types to check
the hadith independently, so it has to survive. The narrator is not part of that
lookup, so it is localised only. Nothing is hand-corrected. This note previously
said to hand-correct to Cyrillic-only, which led the assistant to "fix" a
correct caption on 2026-10-16 — the operator caught it.

**Kids captions address the PARENT, not the child** — «Покажите детям», not
«Смотри». The account holding the phone is the parent's. Kids cadence is
weekly, measured on views, shares and comments over a two-week window.

Publish order and the per-platform fields and traps have moved to their own
section: see **Publishing — all four platforms** near the end of this file.
It covers both lanes. Kids differences: YT "Made for kids" = **Yes**, and the
caption addresses the parent as described above.

Then log in `reel-tracker.md` — row, duplicate-check index, theme coverage, asset
reuse, production stats.

## Per-language E2E checklist (kids lane)

> Written 2026-08-31 after the #6446 set. The stages above describe WHAT each
> step does; this is the ORDER, and the order is where the mistakes happen.
> Steps marked ⚠ have each cost a re-run or a re-render at least once.

Repeat 1–13 per language. EN → RU → UZ → TJ.

1. `/admin`, switch Language. ⚠ **Re-search and re-select the hadith** — the
   language switch deselects it (P108), and generating without re-selecting
   ships the previous language's caption.
2. Mascot: set by the rotation above, not per language — all four languages of a
   set use the same mascot. Check the Mascot stills table
   in the tracker for which mascot the last set used.
3. **Generate** → read all four blocks (S/M/H/C) before anything else.
4. Review against the recurring-defect list below. Read every line; the linter
   catches none of these.
5. ⚠ **Edit inline in the textareas. NEVER click Regenerate** — it replaces all
   four blocks and discards the review (P079). Per-block re-narrate exists
   (P125); full regeneration is not the way back.
6. ⚠ **Sync `draft.txt`** (repo root, gitignored, VS Code only — PowerShell file
   writes get silently reverted on this machine). This happens BEFORE TTS, not
   after. Text narrated but never linted in its final form has shipped before.
7. Pull the matn from the DB, not from the caption:
   `select text_<lang> from hadith_library where hadith_number = '<n>';`
   UZ uses `text_uzbek_cyrillic`. `hadith_number` is TEXT — quote it.
   Using the caption instead compares generated text against generated text,
   and a wrong DB row stays invisible.
8. `python scripts\lint-content.py draft.txt --lang <lang> --matn "<matn>" --book "<library book column, empty if none>"`
   Clean means the checks passed, not that the text is right. The count is
   printed from `len(checks)` and rises as checks are added — 9 as of P161.
9. **Story narration**, then the moral's. Separate buttons, per block.
10. Listen to both. A TTS defect found now costs one re-narrate; found after
    Fabric it costs a paid regeneration.
11. Render. The picker is now lane-filtered with no-repeat memory (P159), so
    let it choose:
    `.\make-kids-reel.ps1 -Lang <lang> -Slug <slug> -Mascot <mascot>`
    It excludes `ambient-*`, excludes the previous pick for this lane, and
    prints what it drew and what it avoided. Name `-Nasheed <file>` only to
    override — e.g. R081, where the drawn bed was upbeat enough to read as
    flippant under a hadith on a mother's right. An override does NOT update
    the no-repeat state.
12. `y` at the Fabric gate. This is the paid, irreversible step. Nothing before
    it costs money; answering N is free and the default.
13. Watch the reel, then publish: **TG → IG → YT Shorts → TikTok**, one platform
    at a time. YT "Made for kids" = Yes on the kids lane. TikTok caption is
    shortened — it truncates hard in-feed.

After the FULL set, not per reel — update every one of these tracker sections:
Active reels · Duplicate-check index · Theme coverage · Nasheed usage ·
Mascot stills · Production stats (replace the summary line, don't append a
second one) · Change log. Then one commit, `Doc=1`.

### Recurring defects — check every generation for these

| Defect | Seen on | Note |
|---|---|---|
| Attribution boundary left open after "The Prophet ﷺ said:" | R054 EN | Paraphrase inside the attributed span with no close. P101 family. Make it indirect. |
| Allah absent from the moral | R054–R057, all four first drafts | Gratitude with no object; "tell yourself" instead of thanking Allah. |
| Meaning drift the DB fix doesn't prevent | R052, R056, R057 | Corrected `text_uzbek`/`text_tajik` still produced «қаноат» in generation. The generator re-derives the shift from the concept. |
| Escalation: "good" → "wins" | Every set before P133 | Fixed, but check the title anyway. |
| Narrator in the story block | R055 RU; tirmidhi-1161 | REVISED 2026-10-31 (P337): S OPENS with the fixed narrator lead-in built from `hadith_library.narrator` and `lib/refs.ts` NARRATORS - not omitted, not added, never free-form like «Это передал…» inside the quote. `narrate-reel.py` refuses an S without it. |
| Singular verb for the Prophet ﷺ | R056 UZ, R057 TJ | «деди»→«дедилар», «гуфт»→«гуфтанд». |
| Caption quote Latin against Cyrillic body | 8 occurrences | Pull `text_uzbek_cyrillic`; never transliterate by hand. |
| Divine-name case (RU) | R039, R043 | Linter checks WHICH name, not its case. Still unfixed. |
| Preposition inverting meaning (TJ) | R033 | «барои»→«дар». Invisible to every check. |

### Language-specific

- **RU** — the only language where `eleven_v3` mishandles ﷺ and «(р.а.)».
  Write BOTH honorifics out in full before TTS.
- **UZ** — consistently the longest. If the story alone exceeds 28s the chunker
  refuses to cut mid-story; the way out is `split-narration.py` on the existing
  narration (R048), not a regenerate.

  A straight apostrophe in UZ text is a TEXT defect, not a pronunciation one,
  and no model change fixes it: `'` is the LETTER tutuq belgisi in Uzbek, not
  punctuation. On R128 the kalima «ла илаҳа иллаллоҳ» was nested inside Russian
  quotes, reached TTS carrying straight apostrophes, and was voiced
  «а'ла илаҳа иллаллоҳ». Drop the quotes from the kalima rather than
  converting them. P097's family — deliberately NOT in the watch-list below,
  which is scoped to a model; this one outlives every model.
- **TJ** — cleanest lane for three sets. Watch «Худо» for «Аллоҳ», and adjacent
  near-identical words («ғанӣ ғании») which slur in TTS.

  **Pronunciation watch-list — SCOPED TO A MODEL.** Rewrite around these rather
  than fighting them. Every entry names the model that produced it, because
  changing models EXPIRES the list (P193): v3 entries below were all rendered
  correctly by v4, while v4 broke a UZ word that v3 had voiced correctly across
  105 reels. Re-audition every entry before shipping a set on a new model.

  Current model: **eleven_v4** (default since 2026-10-04).

  **Pronunciation dictionary first (P441).** A word the engine misreads goes into`n  `tts/pronunciation-<lang>.json` (word + IPA) after a Scribe-checked A/B in out/tts-dict-test, then`n  `python scripts/tts-dictionary.py --lang <l> --apply`; /api/tts sends the dictionary with every request`n  and the text stays as written. Rewording (below) is the fallback when the dictionary does not take.`n  The pytest gate fails if a rule file changed without --apply.

  | word | model | voiced as | found | workaround |
  |---|---|---|---|---|
  | «Марде» | v3 | «Мардэ» | R081 | «Як мард» — NOT NEEDED on v4 |
  | «Даре»  | v3 | «Доре»  | R089 | «Он дар» — NOT NEEDED on v4 |
  | «атри»  | v3 | «отри»  | R105 | — NOT NEEDED on v4 |
  | «етим»  | v3 | «этим»  | R096 | «йетим» — NOT NEEDED on v4 |
  | «Оқ»    | v3 | «ўқ»    | R096 | «итоатсизлик» — NOT NEEDED on v4 |
  | «емоқ»  | **v4** | «эмоқ» | audition 2026-10-04 | **«йемоқ» — ACTIVE** |
  | «бародарат» | **v4** | «бародорат» | R133 | **«бародари худ» — ACTIVE** |

  The v3 rows are kept, not deleted: a rollback to v3 makes them live again.

  NOT a suffix rule, and not an accent. «гуноҳе» carries the same indefinite -е
  and voiced correctly in the very same reel as «Даре». The one thing the UZ and
  TJ failures share is word-initial or stem Cyrillic е/а shifting to э/о — a
  grapheme-to-phoneme behaviour of the MODEL. Do not look for a pattern in the
  words. Look for it in the model, and re-run the audition when the model moves.

  Since P422 (2026-11-17) UZ and TJ carry subtitles built from our own text, and
  stt-validate.py runs on them. Their timings come from Scribe hearing the audio,
  but the WORDS are ours - so a mispronounced word still reads correctly on screen.
  The narration check by ear stays the only listener for pronunciation.

### Known gaps

- Fabric has no resume-by-request-id. A TLS timeout mid-set regenerates every
  clip on re-run and pays twice (R057). P134 logged the same gap for Kling.
- The pre-push hook reports `✅ PowerShell OK` on a script with a broken
  backtick continuation that cannot execute past line 1.

---
## Per-language E2E checklist (adults lane)

> Written 2026-09-01, against `render-reel.ps1`, `scripts/generate-image.ps1`
> and `scripts/generate-scene.ps1` as they stand at `09138e0`. The kids
> checklist above is the base; this documents where adults diverges.
> Steps marked ⚠ have each cost a re-run, a re-render, or a paid regeneration.

### Steps 1–8 — identical to the kids lane

**Choosing the hadith (P372):** `python scripts/list-library.py --notes` lists the unused
rows with every line of reel-tracker.md and OPEN_ITEMS.md that mentions each number -
pairing rules, open defects, narrator questions. Read those lines before naming the
next set; a rule that says "decide deliberately" is a question for the operator.

Generate → defect review → matn from the DB → `draft.txt` → lint → caption
script check → narration → listen. Same order, same gates, same recurring
defects. **Read the kids checklist above; it is not repeated here.**

Adults drafts come from one file: write title, moral and H per language in
`out/set-<n>.json`, then `python scripts/make-drafts.py --set out/set-<n>.json --write` builds
the four `draft.txt` (S from the DB) and `out/caption-<n>.json`.

Two differences only:

- **Voices** are the adults slots: EN James · RU Marat · UZ Opa Johann ·
  TJ Meisam. All on the route's current model (**`eleven_v4`**).
- **No mascot.** `-Mascot` does not exist on `render-reel.ps1`.

Everything below is what the adults lane adds.

---

### Step 9 — Scene prompts

**MINIMUM FOUR CLIPS PER REEL. Operator rule, 2026-10-16.** Not an aesthetic
target — the individual clips are posted separately on Instagram, so a set of
three leaves the operator a post short. Plan four even when the narration is
brief: `-FitScenes` trims each clip to narration/clips, so a short reel gets four
shorter clips rather than fewer clips. R130 shipped on three reused clips for an
18.9s reel; under this rule it would have had four.

**Narrate first, then order clips (P393). Operator rule, 2026-11-10.** Clip count and
length come from the measured narration, never from a guess. Order: script check ->
narration in all four languages -> per language, read where the matn and the moral
begin -> plan the `"align"` anchors (Step 14) -> only then stills and Kling. A scene's
slot is the LONGEST of the four languages for its anchor span; order a Kling
`-Duration` (5 / 10 / 15) at or above it, or plan a slow copy no slower than ~0.8x.
#2588 ordered four 10 s clips before narration: the last slot then needed 17.5 s (EN)
and 18.9 s (UZ) - 0.55x slow copies and a fifth paid clip.

**Not every scene is desert.** The scene shows what the words say: an oasis, a garden,
mountains for "Allah raises him" - bright, as MODE B requires. Operator, 2026-11-10.

Per `animated-reel-scene-prompts.md`: hadith text → scene-prompt JSON, 3–4
beats forming an arc (journey → worship → destination → path is the proven
shape from #1520).

**MODE B is the standing setting** — no detailed faces, figures from behind, at
distance, or in silhouette. The spec presents A and B as a choice; in practice
every shipped animated reel is B, and it stays B.

Hard blocks, non-negotiable, from the spec's §2: never depict the Prophet ﷺ,
any prophet, angels, Allah, or named Sahaba. Era and clothing must match the
hadith's period.

**Modern frames and the timeline set (operator 2026-11-24, P434).** The matn stays 7th-century. The moral may
end on ONE present-day frame when its own words point there (a phone face down for "set aside what distracts
you"): no people, no hands, no lit screen, no text, no logo. A frame from the collector's century (closed
manuscripts, reed pen, inkwell - no readable pages) may open the moral, anchored at `moral`. Time only moves
forward: 7th c. -> collector -> today.

**⚠ This JSON is the religious gate.** Approve or edit it before a single
image is generated. A bad prompt approved here becomes a paid clip and then a
published reel.

### Step 10 — Stills (cheap, reviewable)

```powershell
.\scripts\generate-image.ps1 -Name "b6446-market" -Count 3 -Prompt "<approved prompt>"
```

→ `out\refs\b6446-market-1.jpg` … `-3.jpg`. A few cents per call.

Review all three, keep the best. **Image-first exists because a still is
cheaper and far easier to judge than a video** — approve the frame, then
animate it.

For hands and the Kaaba, prefer your own photos or footage. Generators fumble
both, and the negative prompt in `generate-scene.ps1` lists deformed and fused
fingers for exactly this reason.

### Step 11 — Animate

Image-to-video, the normal path — the `-Prompt` here describes **motion**, not
the scene:

```powershell
.\scripts\generate-scene.ps1 -Name "b6446-market" -Image "out\refs\b6446-market-2.jpg" -Prompt "gentle drifting motion, light shifting warmly, cloth moving in a soft breeze"
```

**Clip names use the COLLECTION PREFIX, not the slug (P283).** The output folder
is the admin's slug - `out\work\adults\sunan-abu-dawud-1488\<lang>\` - while
clips, registry entries and prompt sidecars use a short collection code plus the
number: `ad1488-mat.mp4`. Both schemes are load-bearing, and nothing maps them
except this table:

| prefix | collection |
|---|---|
| `b` | Sahih al-Bukhari |
| `m` | Sahih Muslim |
| `ad` | Sunan Abu Dawud |
| `t` | Jami at-Tirmidhi |
| `ij` | Sunan Ibn Majah |
| `ah` | Musnad Ahmad |

A clip filed under the slug name is invisible to `render-reel.ps1 -Scenes`, and
a scene looked for under the wrong prefix invites regenerating a clip that is
already on disk - a paid Kling call for nothing.

Text-to-video when no still is needed — same script, omit `-Image`.

⚠ **`-Duration` defaults to 5.** Every set since R074 is 10s, and four 5s clips
against a 50s narration replay the same twenty seconds nearly three times.
Pass it explicitly — the default is not the current practice:

```powershell
.\scripts\generate-scene.ps1 -Name "b6857-still" -Image "out\refs\b6857-still-1.jpg" -Duration 10 -Prompt "<motion>"
```

→ `out\backgrounds\new\b6857-still.mp4`.

The run also writes a prompt sidecar to `assets/scene-prompts/<Name>.json` -
the record that makes a paid clip reproducible (P215). That path is ABSOLUTE as
of P281; before then it was relative and `[System.IO.File]::WriteAllText`
resolved it against the directory the SHELL started in, so the step failed on
any terminal not opened in the repo.

**⚠ Kling regularly exceeds 8 minutes and has been measured at 505s and 564s.**
The poll deadline is 20 minutes (P134 — note the inline comment mislabels this
as P133). If it times out, the job usually still completes server-side:
**recover it by request id, do not regenerate.** The recovery snippet is printed
in the failure message. Regenerating pays twice.

### Step 12 — Watch every clip

The script opens it automatically. Two questions, both yours:

1. Is it reel-worthy?
2. Is it religiously appropriate — MODE B held, nothing in §2's never-depict
   list, era plausible?

A clip that fails either is discarded, not fixed in post.

> **Backlog note:** 13 generated clips are unreviewed as of 2026-09-01. Clips
> cannot be selected for a reel until watched, so that pass is a prerequisite
> for the next animated set, not a separate chore.

### Step 13 — Stage into `normalized\`

⚠ **Manual. There is no script for this** — it is an open to-do item.

Already 1080×1920:
```powershell
Copy-Item "out\backgrounds\new\<name>.mp4" "out\backgrounds\new\normalized\<name>.mp4"
```

Otherwise:
```powershell
ffmpeg -y -i "out\backgrounds\new\<name>.mp4" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30" -c:v libx264 -pix_fmt yuv420p -an "out\backgrounds\new\normalized\<name>.mp4"
```

`render-reel.ps1`'s animated mode rebuilds every clip to 1080×1920 @ 30fps
before concat, so mismatched sources no longer break the stitch — the framerate
trap that made a 24fps clip flash past in one frame is fixed. Staging here is
therefore about **placement**, not correctness. `-Scenes` USED TO read from
`normalized` and nothing else; **P217 added a fallback to `new`**, which is what
every recent render prints. Staging is now optional rather than required, and
the line that said otherwise stood for weeks after P217 shipped.

⚠ **REGISTER THE CLIPS BEFORE RENDERING.** Asset-registry registration is in NONE
of the sixteen numbered steps, although the gate has blocked renders since
P121/P237 — it blocked #1903 EN on 2026-10-16 after Whisper had already run and
the narration had already been built. Add each new clip to
`assets\asset-registry.json` with a classification, the lanes it is approved
for, and why. `verified: false` is the honest state for a clip nobody has
watched end to end and still passes, with an `OK (unverified)` notice; set it
true once it has actually been watched.

### Step 14 — Render

> **Why the bed is still named, now that the picker is safe.** Rewritten
> 2026-10-01: the three reasons this note used to give are all closed.
> `render-reel.ps1` picks at **Step 0**, not Step 7 (P162), from the registry's
> lane-eligible beds (P168), avoiding the lane's last-used one; the second,
> ungated picker that used to run after it is gone (P170). The run prints
> `nasheed: <file> (lane: <style>, N beds, avoided: <last>)`, so an omitted
> `-Nasheed` no longer risks a cross-lane bed or a wasted Whisper pass.
>
> Two reasons remain, both editorial rather than defensive: the tracker's
> rotation table can only be PLANNED if you chose the bed, and a random draw
> makes the reel unreproducible. Name it — but if you forget, the render is
> correct, not ruined.

```powershell
.\render-reel.ps1 -Style adults -Lang <lang> -Slug <slug> -Nasheed <file> -Scenes clip1.mp4,clip2.mp4,clip3.mp4,clip4.mp4
```

`-Scenes` is **ordered** — the list is the visual arc, so the order is an
editorial decision, not a formality.

**Whole set in one run:** `python scripts/render-set.py --plan out/render-<slug>.json` (dry run:
per-language clip choice and gain, and every bed and clip through the asset gate - P377), then `--render`, started detached (P350).

**Clips follow the narration (P386).** `-FitScenes` gives every clip an equal slot, so a
clip can land on words it does not show (#2564: the mat appeared on «your forms or
wealth»). The operator's rule: the clip shows what the narration is saying. Put an
`"align"` list in the plan, one anchor per scene:

```json
"align": ["start", "matn", "matn:0.6", "moral"]
```

`start` = 0; `matn` = where the quoted matn begins (from the language's cached
subtitles when they exist, otherwise from the lead-in's share of the S block's
letters); `matn:F` = that fraction through the matn; `moral` = where the moral
begins; `moral:F` likewise. render-set prints each language's slots in the dry run and
passes them as `-SceneDurations`. Read the slots against the cues before `--render`.

**Bed mood (P386).** `pick-nasheed.py` ranks by rotation only. The Aswati names are the
store's labels - the recordings are voice memos (P301) - so a name is not a mood. Rate
beds by ear with `"mood": "calm" | "uplifting" | "energetic"` on the registry entry;
`--mood calm` then drops the others and every line says whether a bed was rated.

**Nasheed level (P338).** Before the render, per language:
`python scripts/mix-gap.py --slug <slug> --lang <lang> --bed <file>` prints the
`-NasheedGain` that lands the gap on the target (EN 13.3, RU 10.8, UZ 15.7, TJ 13.4 LU).
After it, `python scripts/mix-gap.py --slug <slug>` re-measures every language from the
render sidecars - a set is done when each gap is within 0.2 LU.

Omitting `-Scenes` falls back to picking 3 clips at random. That path still
exists and is not used; every shipped animated reel names its clips.

Nasheed named explicitly. This is NO LONGER "the same rule as kids" —
`make-kids-reel.ps1` got a lane-filtered, no-repeat picker in P159 and
`render-reel.ps1` got the equivalent in P162/P168, so both lanes now draw
safely on their own. Naming the bed is a planning choice in both. Add `-Open`
to play the result.

### Step 15 — Subtitle review checkpoint

**Fires for every language with subtitles - EN, RU, AR, and since P422 UZ and TJ.** UZ/TJ SRTs are written
by scribe-srt.py from the draft's own words, so the validator mostly confirms the lead-in, honorifics and
quotation marks; a SRT whose alignment is too uncertain is refused and that reel falls back to no subtitles.

Whisper transcribes the narration, then the script opens the SRT in VS Code and
blocks. Fix any grammar or transcription errors and save, then ENTER to burn
them in. Type `S` to ship without subtitles.

⚠ **This is the second human gate and the last one before burn-in.** After
ENTER the subtitles are in the video.

If an SRT already exists Whisper is skipped — so a stale SRT from an earlier run
will be reused silently. Delete it if the narration changed.

Two env fixes are baked in and should not be removed: `PYTHONIOENCODING=utf-8`
(P100 — Cyrillic crashes Whisper's own progress printer on a CP1252 console) and
the `$ErrorActionPreference` flip around the call (P083 — Whisper's harmless
FP16 warning goes to stderr and would otherwise terminate the script).

### Step 16 — Watch, then publish

Order, fields and traps for every platform: see **Publishing** below. YT "Made
for kids" = **No** on this lane. **Generate the texts, never compose them (P368):**
`python scripts/platform-texts.py --number <n>` writes `out/platform-<n>.md` - the
Instagram/Facebook, YouTube and TikTok fields for every language, built from the
Telegram captions under the rules in that section. It stops on a word that mixes
scripts (P375). Each block sent to the chat is checked afterwards with
`--check-sent <message file>` against the same file: the chat copy is written out again
by the model, and on #2581 a Cyrillic letter landed inside the TikTok TJ Arabic.

**YouTube covers for UZ and TJ (P374):** `python scripts/make-covers.py --number <n>`
before platform-texts writes `cover-<n>-uz.jpg` and `cover-<n>-tj.jpg` into each language's
reel folder (`out/work/adults/<slug>/<lang>/`, beside the reel - P376) - a
different scene of the set for each, the title in that language, the language name
above it. Free (one ffmpeg frame + Pillow). platform-texts then names the file in that
language's YouTube block; upload it at Details -> Thumbnail -> **Upload file**. EN and RU
get none: their burned-in subtitles already tell them apart. `--scene uz=<clip>` to
choose another scene.

**Telegram is posted by the agent, after the operator's go:**
`python scripts/tg-post-set.py --number <n> --slug <slug>` (dry run - shows split or not per
language), then the same with `--post`, started detached (P350). The ids land in
`out/tg-<n>.json`; a re-run skips what is already up.

---

### Step 17 - Retro

Mandatory, after the last platform of the last language and **before** the
tracker rows. Append an entry to `reel-retro.md` using the template at the top
of that file.

`audit-docs.py` fails when the newest `reel-tracker.md` row has no entry here,
so this is a gate rather than a habit.

What it is for: `fix_patterns.md` records what went wrong. The retro records
**what had to be said out loud before it was caught** - including corrections of
the assistant - so a recurring correction becomes a gate instead of being
re-explained every session.

Two rules settled on #1488 that the retro carries forward:

- **Integrity against presentation.** A published reel is replaced for a wrong
  matn, translation, narrator, citation or divine attribute. Pacing, cover frame
  and subtitle styling are fixed forward. Engagement is not worth resetting for
  a presentation defect.
- **After `lg`, nothing reopens but an integrity defect.** Not wording
  preference, not a synonym, not a caption/audio phrasing difference.

---

### Adults-lane costs, per language

| Stage | Cost |
|---|---|
| Stills, 3 variants | a few cents |
| Kling 2.6 Pro clip, 10s | ~$0.70–0.90 |
| A 4-scene reel | ~$2.80–3.50 in clips |

Updated 2026-10-01. The old line read $0.35–0.50 per 5s clip and $1.50–2.00 per
set, which was Kling 2.1 Master. Every set since R074 is 2.6 Pro at 10s: four
clips came to $3.50 including one redo, against $5.60 for four 5s clips on the
old model — more scene time for less money, which is why the switch happened.
`generate-scene.ps1` still defaults to `-Duration 5`; pass `-Duration 10`.

Scenes are per hadith, not per language — the same four clips serve all four
language versions. Generate once, reuse across the set.

### Known gaps in this lane

- No script stages clips from `new\` into `normalized\` (step 13).
- No resume-by-request-id for Kling; recovery is a hand-run snippet (P134,
  logged incomplete). Fabric has the same gap and it cost a duplicate
  generation on R057.
- `animated-reel-scene-prompts.md` still describes Kling as "not yet built" and
  the agent fleet as "deferred". Both are stale; the doc is a pre-POC plan for a
  lane that has since shipped 25 reels.


# PART 2 — ADULTS REELS (older; verify before relying on)

Not re-verified in the 2026-08 sessions. The steps below reflect the last known
state; check them against `render-reel.ps1` before a run.

- **Pillar 1:** looped background video from `out/backgrounds/`
- **Pillar 2:** animated scenes — FLUX text-to-image (`generate-image.ps1`) →
  human review → Kling image-to-video (`generate-scene.ps1`) → `render-reel.ps1`
  with `-Scenes` (per-clip 1080×1920@30fps normalization)
- Subtitles: en/ru/uz/tj from `scripts/scribe-srt.py` (P422/P423) - our draft text, Scribe v3 word timings; ar from Whisper
- Voices: EN James, RU Abrar, UZ Opa Johann, TJ Meisam

**Open items on this path:** P100 (Whisper UTF-8 on Cyrillic) is session-only and
not hardened in `render-reel.ps1`. R005 likely has the P099 frozen tail.

---

## Troubleshooting

**FAL_KEY 401** — key is wrong or truncated. Real keys are ~69 chars. Use single
quotes when setting (`$env:FAL_KEY='...'`); double quotes interpolate `$`.

**ffmpeg not recognized**
```powershell
$env:PATH += ";C:\ffmpeg\ffmpeg-master-latest-win64-gpl\bin"
```

**File locked on move/delete** — a persistent lock survives closing media players
(antivirus or sync tool, same cause as the PowerShell silent-revert gotcha).
Copy instead of moving; delete after a reboot.

**PowerShell parse errors on a .ps1 you just edited** — check the file encoding.
Windows-1252 mangles em dashes into bytes PowerShell can't parse inside strings.
Save as UTF-8; prefer plain hyphens in PowerShell string literals.

**PowerShell writing UTF-16 or BOM** — `>>` and `Out-File` default to UTF-16LE in
PS 5.1 (turns text files binary; git shows `Bin` and shell scripts stop running);
`Out-File -Encoding utf8` adds a BOM Python rejects. Use `Copy-Item`, VS Code, or
`[System.IO.File]::WriteAllText()`. Verify: `python -c "d=open('<f>','rb').read(); print(len(d), d.count(b'\x00'))"`

**Repo file edits silently reverting** — never use PowerShell file APIs
(`Set-Content`, `Add-Content`, `WriteAllText`) on repo files. VS Code only.

---

## Publishing — Telegram, Instagram + Facebook, YouTube Shorts, TikTok

**Updated 2026-11-04 (P368).** Five destinations since the Facebook page "Sahih
Hadith Reels" was linked to the Instagram account (operator, 2026-11-03/04).
Telegram is no longer manual (`tg-post-set.py`, Step 16). Every other field is
generated by `scripts/platform-texts.py --number <n>` -> `out/platform-<n>.md`;
paste from that file. On 2026-11-04 the fields were composed by hand without
reading this section, and two rules below were broken on two sets ('#Shorts' in
the YouTube titles, the Arabic in the TikTok captions) - the script exists so
that cannot happen by memory again.

**Order: TG (agent) -> IG + FB (one post, Meta Business Suite) -> YT Shorts ->
TikTok.** One platform at a time.

**Views report every two days (operator 2026-11-25, P436).** `scripts/views/collect.py` joins Telegram (public
page), YouTube Studio, TikTok Studio and Business Suite (one number for Instagram + Facebook) to the tracker by
R id; the browser parts run `scripts/views/{yt,tt,meta}.js` through `browser_evaluate` with an absolute `filename` in
`%TEMP%/.playwright-mcp`. For meta.js tick "Публикации" and one feed. A short list stops the report (P541): reload the page,
run that script again. A
scheduled task runs it every two days at midday on the operator's computer and sends the report.

**The Al-Mudarris line under the HV line (operator 2026-11-24, P433; project doc
HR-handoff-al-mudarris-link.md).** Every NEW reel's description gets ONE line about
Al-Mudarris (free Arabic lessons) straight after the `🔍 ... hadithverifier.com` line; the HV
line and the rest are unchanged. The lines live verbatim in `scripts/lib/al_mudarris.py` - never
retype them. Since 2026-12-23 (P505) every line also names sign-in with Telegram.
- Telegram (`tg-post-set.py`, full and short caption) and YouTube (`platform-texts.py`): the line
  with a tagged link, `utm_source=telegram|youtube&utm_medium=reel&utm_campaign=hv_reels&utm_content=<R id>`.
- Instagram + Facebook: a line WITHOUT a link ("link in the profile"); the profile link
  `utm_source=instagram&utm_medium=bio` was added by the operator on 2026-11-24.
- TikTok: OFF (`ENABLED['tiktok'] = False`) until the operator adds the bio link - that needs a
  TikTok Business account, held back until the posting-schedule test is read.
- The R ids come from `out/set-<n>.json` `"r_first"` (EN, RU, UZ, TJ in that order, as in
  docs-set.py), else from the set's rows in reel-tracker.md. Neither -> both scripts stop: put
  `"r_first"` in the set file before building the platform texts.
- Published reels are not edited. One Al-Mudarris line per description (the code refuses a second).

**THE SEQUENCE IS FIXED (operator, 2026-11-09, P385). Do not reorder it.** This is
how #6405 was published, and `platform-texts.py` prints it at the top of every
`out/platform-<n>.md`:

1. **Telegram, all four languages at once** - the agent posts with `tg-post-set.py`
   (dry run first, then `--post`, detached) only on the operator's command.
2. **Then by PLATFORM, never by language (operator 2026-12-18, said three times, P494):**
   **IG + FB** (one Meta Business Suite post) for ALL four languages EN -> RU -> UZ -> TJ, then
   **YouTube Shorts** for all four, and only THEN **TikTok** for all four. TikTok is never
   handed over after a single language.
3. **One platform at a time.** The agent publishes or hands over one platform for all four
   languages and waits for the operator's `d` before the next platform.
4. A second set waiting for publication goes after the first set is finished on
   every platform, not interleaved with it.

**HISTORY - the paragraphs below up to "Order is fixed" describe 2026-10-16 and
are kept for the record; the Telegram part is superseded.**

Added 2026-10-16. The procedure had never been written down in one place: the
per-platform traps sat in the kids Step 6, Step 16 said "same as kids", and the
field-by-field metadata lived only in chat logs and was recomposed from scratch
for every reel.

**NOTHING HERE IS AUTOMATED, and that is a fact to plan around rather than route
past.** `app/api/telegram/post/route.ts` exists but calls `sendMessage` - text
only, no video - and re-appends the Arabic that `buildCaption` already included.
There are no publish scripts in `scripts\`. Neither repo's `.env.local` carries
Telegram credentials: `TELEGRAM_ALERT_BOT_TOKEN` and `TELEGRAM_CHANNEL_CHAT_ID`
live only in Vercel/Railway. Instagram needs the Graph API, which OPEN_ITEMS has
blocked behind the Facebook account appeal. YouTube and TikTok have no
credentials set up at all. So Telegram is the ONE platform that could be
automated today - Bot API `sendVideo`, token into `.env.local` - and the other
three cannot be.

**Order is fixed: TG -> IG -> YT Shorts -> TikTok, one platform at a time.**
Finish all four for a language before producing the next language.

### 1. Telegram — @SahihHadithReels

Drag the MP4 into the channel and paste the caption from the admin. No
per-platform edit. `fitTagLine` has already fitted it to the 1024-unit
media-caption cap (P184), so if it was built in the admin it fits.

### 2. Instagram + Facebook — one post from Meta Business Suite (since 2026-11-04)

business.facebook.com -> Sahih Hadith Reels -> **Create -> Reel** (not "Post", not
"Bulk upload reels" - each language needs its own caption). In "Post to" tick
**both** Facebook (Sahih Hadith Reels) and Instagram (@sahihhadithreels).

- **No title field any more (2026-11-09, P385).** Create reel now shows only
  "Text" on the Facebook tab: paste the WHOLE caption there (it starts with the
  title line) - the same text as the Instagram tab. With "customise for Facebook
  and Instagram" switched on, the two tabs are separate: fill both.
- **Description**: the Instagram caption from the same file - the Telegram caption
  unchanged, title line included (Instagram has no title field).
- **Tags**, if the field shows: the tags line from the same file.
- Share step: Closed captions **OFF** (EN/RU subtitles are burned in; auto captions
  would sit on top of them, with Whisper's errors); **Translate your voice with Meta
  AI OFF** (an AI dub of the hadith); Remixing **Don't allow** (the narration cut out
  of context, and the bed's licence does not extend to other people's reels);
  Facebook Story **"Share this story"** if wanted - never "Always share stories".
- Afterwards, check the reel appeared on Instagram.

Before 2026-11-04 the Instagram app path said "Share to Facebook OFF"; there was no
page to share to. If posting from the Instagram app instead, the "Share to
Facebook" toggle was blocked by Meta ("new device") when the page was linked -
the Business Suite route does not depend on it.

**Instagram, original note:** upload from the laptop. Caption: same as Telegram,
unchanged. AI label **ON**.

This step used to read "phone only — WhatsApp the file to yourself, save to
gallery, upload in the IG app". That was a WORKAROUND from the first reels, when
laptop upload was not working, and it outlived the problem by months. Corrected
2026-10-16 by the operator, mid-publish, after the assistant read it out as
current instruction.

### 3. YouTube Shorts — Sahih Hadith Reels channel

Brand Account under elfarhod@gmail.com. Create -> Upload. Three separate fields:

- **Title** - `<Hook> | <Collection> <num>`. The number goes in BARE, no `#`.
- **Description**:

```
<moral, one or two sentences>

📖 Source: <Collection> #<num> - <Narrator> (RA)
🔗 Verify: hadithverifier.com

#Shorts #hadith #islam #<theme tags>
```

- **Tags** - comma separated, under **SHOW MORE** at the bottom of the Details page.
- **Thumbnail (UZ, TJ)** - **Upload file** -> `out/work/adults/<slug>/<lang>/cover-<n>-<lang>.jpg` (make-covers.py,
  P374). Desktop Studio offers only three frames of its own choosing; search, the home
  page and the channel page show the cover, and four identical covers read as one video.

Then Audience -> **No, not made for kids** on the adults lane -> Next through ->
Visibility -> **Public** -> Publish. A vertical reel under 60s is picked up as a
Short automatically; there is no flag to set.

**Courtesy credit - scoped to the registry. Operator's decision, 2026-10-27.**
Add a `Nasheed: <source>` credit line to the YouTube description ONLY for a bed
whose provenance the REGISTRY has verified - that is, whose audio entry carries a
`rights.status` other than `unverified`. For every other bed, add nothing. This
rule governs the Aswati beds exactly as it governs the rest; there is no
per-vendor exception any more.

**Right now that means no bed gets a credit line.** All 25 audio entries read
`rights.status: "unverified"`. The Aswati beds are why the rule changed: the
certificate licensed a remix platform's terms of service, not the recordings its
users uploaded, and ffprobe reads the eight of them as a SoundCloud rip, the
instrumental of an existing named nasheed, and five phone voice memos from one
evening under three uploader names (P301). Crediting "Aswati Studio" asserts a
provenance known to be false, and their licence section 4 requires no
attribution in any case.

The rule this replaces - credit any `aswati-*` track - was correctly ignored
twice before it was changed, on #3540 and on all four #6570 legs. A rule
overridden by judgement is a rule waiting to be obeyed by whoever has not read
P301, which is why it was edited rather than left to be ignored a third time.

### 4. TikTok — TikTok Studio, desktop

One description field: the Telegram caption, unchanged (`out/platform-<n>.md`).

- **The Arabic matn stays - rule changed 2026-11-05 (P371).** The 2026-10-05 note
  said TikTok rendered RTL inconsistently inside mixed-script text; the operator
  checked the #38 caption in TikTok Studio on 2026-11-05 and the Arabic line shows
  correctly, so the matn goes in like on the other platforms.
- **Front-load the first line.** TikTok collapses the caption after roughly one
  line, so the hadith's point goes first and the quoted matn follows it.

Then Everyone -> AI label **ON** -> clear the Cornelius location -> checks pass
-> **Post**. **Reuse of content OFF** (TikTok Studio's single checkbox for Duet and
Stitch, 2026-11-04) - same reason as Facebook's Remixing. Comments stay on.

### Subtitles from our text - scribe-srt.py (P422 UZ/TJ, P423 EN/RU, 2026-11-17)

Scribe v3 hears Uzbek and writes Latin, hears Tajik and writes Persian script, so its TEXT is never shown.
scribe-srt.py takes the story/moral text sent to TTS, asks Scribe for word timings of each mp3 (cached as
`<mp3>.scribe.json`, re-asked only when the mp3 changes), lines our words up with Scribe's on a consonant
skeleton shared by the three scripts (scripts/lib/scribe_align.py), and writes `<base>-narration.srt` on
render-reel's timeline (story, 0.5 s, moral) with the P211 stamp. Refused (exit 3) above alignment cost 0.25
or 10% unmatched words - that reel renders without subtitles. render-set.py calls it before the P386 align, so
the `matn` anchor for UZ/TJ is the real moment the Prophet's words begin (on #105: UZ 14.28 s against
13.76 s by letter share). Cost: Scribe at the speech-to-text rate, cents per reel.

Since P423 EN and RU go the same way: Whisper needed a hand fix on nearly every EN/RU leg (lead-in, quotation
marks, honorifics, and on #1510 RU a hallucinated credit tail past the audio). On #1510 and #105 the Scribe path gave
0 HIGH findings with no edit. A cue is never split inside parentheses or inside a spoken honorific (HOLD list in
scribe-srt.py). `--out FILE` writes a trial SRT without touching the cached one.

### 5. Agent publishing by Playwright (since 2026-11-16, first used on #6724)

IG + FB, YouTube Shorts and TikTok can be published BY THE AGENT through the Playwright MCP server on the
operator's PC (`mcp__remote-devices__playwright__*`), the same fields as the manual steps above, from
`out/platform-<n>.md`. The Graph API (Instagram: app review + a public video URL) and the TikTok Content API
(an unaudited client posts SELF_ONLY only) are not usable, so this is the route.

**Approval.** The agent stops before every Publish / Share / Post button and waits for the operator's word
(«опубликуй»), unless the operator has approved the rest of the set in one message. Logins are the operator's:
he signs in once in the Playwright window; the sessions persist in its profile. The agent never types a password.

**Files.** Uploads are accepted only from
`C:\Users\Farhod\AppData\Local\AnthropicClaude\app-<version>\.playwright-mcp\upload\` - copy the reel and the
cover there first. A native file dialog must be answered with `browser_file_upload` (a `setFiles` inside
`run_code` leaves the MCP's own chooser pending); YouTube and TikTok have an `input[type=file]` that
`setInputFiles` fills directly.

**Scripts (P439).** `python scripts/publish-js.py --number N [--platform meta,tt,yt] [--langs en]` writes`n`meta|tt|yt<N>-<lang>.js` into the newest `app-*\.playwright-mcp` folder from `out/texts-<N>.json`; run each with`n`browser_run_code_unsafe`. The YouTube one waits 90 s for Checks and does not throw - if the device call times`nout, the upload is a Draft in Studio: finish it there, never re-run.

**Review files (P450).** `python scripts/review-sheet.py --number N --mode stills` after the stills,
`--mode clips` after Kling, `--mode previews` after the render - send the operator what it prints.

**Meta and YouTube order (P445).** Meta per language: `metaup<N>-<l>.js` -> clear the chooser
(`browser_file_upload`, no paths) -> `meta<N>-<l>.js` -> `metacover<N>-<l>.js` -> clear -> `metashare.js`
(refuses without a cover). YouTube: run the four `yt` files one after another; one that returns
`{blocked}` met a running upload - run it again a minute later.
**P485 (2026-12-13):** a `yt<N>-<lang>.js` file stops BEFORE Done and returns `{ready}`; the press of Done is
`yt-finish.js`, run only after the operator's «опубликуй».

**Per platform (selectors that worked on 2026-11-16):**

- **Meta Business Suite** - `business.facebook.com/latest/reels_composer?asset_id=...`. «Добавить видео» -> file;
  caption pasted into the single contenteditable with a synthetic `paste` event (keeps the line breaks);
  **Миниатюра** -> «Выберите кадр» (slider 0-1000 over the video) or «Загрузить изображение» (cover file);
  «Метки» is disabled when posting to FB and IG together - hashtags stay in the caption. Далее -> Далее -> share
  step: uncheck «Автоматические субтитры», Remixing «Запретить», then «Поделиться» -> «Готово». Meta processes
  and publishes on its own.
- **YouTube Studio** - `studio.youtube.com/channel/<id>/videos/upload?d=ud`. Title and description are the two
  `#textbox` fields (select all, then `insertText`); `VIDEO_MADE_FOR_KIDS_NOT_MFK` radio; Show more -> tags input
  + Enter (count the chips: 15); Thumbnail -> Upload file (UZ/TJ cover) or Select from video; Next x3 ->
  `PUBLIC` radio -> wait for «Checks complete» before Publish (otherwise YouTube warns "still checking").
  **Never press Escape in the upload dialog** - it closes it (the draft survives under Content -> Shorts).
- **TikTok Studio** - `tiktok.com/tiktokstudio/upload`. `input[type=file]`; the Draft.js description takes the
  same synthetic paste; Show more -> uncheck «Reuse of content», check «AI-generated content» and confirm
  «Turn on»; Edit cover -> a frame from the strip or «Upload cover» -> Save (P432: set the cover file only
  after the frame strip has loaded, and check the dialog shows the title before Save - a file set earlier is
  dropped silently); Post (-> «Post now» if the music
  check is still running). A new post sits under «Content under review / Only me» for a few minutes, then
  turns Everyone.
  **Check the editor state, not the DOM (2026-11-17, #105):** after the paste the first block (the title) is not
  rendered, so innerText starts with blank lines; typing the title again doubles it. Read
  `editorState.getCurrentContent().getPlainText()` off the React fiber of `.public-DraftEditor-content` and compare it
  with the source text.

**Covers - every platform, a different one per language (operator 2026-11-16).** UZ and TJ upload
`cover-<n>-<lang>.jpg` on all three. EN and RU have no cover file yet (make-covers.py builds UZ/TJ only, OPEN_ITEMS):
pick a frame that is not used by another language. Check the result: YouTube Content -> Shorts shows Public;
TikTok Content shows Everyone; the Instagram profile's post count rises by one per language.

### Per-platform traps, learned the hard way

Publish order: Telegram → Instagram → YouTube Shorts → TikTok. YouTube needs
title, description, and tags as separate fields, and Tags is under SHOW MORE at
the bottom of the Details page.

**Per-platform, learned the hard way (2026-10-05):**

- **YouTube** — no `#` anywhere in the TITLE. YouTube turns it into a hashtag
  link, so "Sahih Muslim #2759" becomes a tag. Write the number bare in the
  title; the `#` is fine in the description.
- **TikTok** — (2026-10-05, WITHDRAWN 2026-11-05, P371: the Arabic matn now stays
  in.) Front-load the first line: TikTok collapses the
  caption after roughly one line, so the hadith's point goes first and the
  quoted matn follows.
- **Instagram** — set the cover frame BY HAND. Reels whose first frame is dark
  get scrolled past in the grid, and MODE B sets that open at night (m2759) or
  on an unlit interior open on exactly that. Pull the cover from a bright
  section near the end.

- **Cyrillic captions need NO hand-correction.** P150's `buildRef()` in
  `lib/refs.ts` already localises the collection, keeps the Latin citation in
  parentheses and uses `№`. Do not "fix" it to Cyrillic-only; the Latin form is
  intentional, because the collection and number are what a viewer types to
  check the hadith for themselves.
- **Confirm the upload actually played** before moving to the next platform.
  R103 reported OK at 11.7 MB, then was found at 2.25 MB with no moov atom:
  YouTube abandoned processing and TikTok hung, while Telegram had already
  taken the good file (P190).

After all four are live, update `reel-tracker.md` - the row, the
duplicate-check index, theme coverage, the asset-reuse audit and the
production stats. The template at the bottom of that file lists all five.

---

## Audio policy — background beds

**Rule:** background audio must be vocal-only nasheed (voice, or voice + daf)
or non-musical ambience. No string, wind, or keyboard instruments — no lute,
oud, ney, flute, synth, or electric piano.

**Why:** a viewer raised this on the Abu Dawud #3641 EN reel (YouTube,
2026-08-13), objecting to instrumental music under hadith content. On audit,
all seven beds then in use contained instruments — the library had been
assembled from Pixabay searches in May without checking instrumentation, and
every reel since inherited it. Scholars differ on instruments generally, but
the daf has the strongest permitting position, and ambience is not music at
all. Vocal-only sidesteps a dispute this project has no need to enter.

**Current library** (`out/backgrounds/`; provenance is recorded per bed in the
registry's `rights` block, and as of 2026-10-25 NOT ONE of them is provably
cleared - see "Rights" below):
  vocal-nasheed-01..07.mp3   vocal-only background nasheeds
  vocal-hamd-kids-01.mp3     hamd/naat, kids lane
  light-of-my-heart-bg.mp3   vocal + daf
  path-to-jannah-bg.mp3      vocal + daf
  ambient-ocean-bg.mp3       generated (ffmpeg pink noise), mono
  ambient-ocean-stereo-bg.mp3  generated, stereo

**Per-bed gain (P251, 2026-10-16).** The mix is one level for every bed and the
masters are not one loudness. Audio entries in the registry may carry an optional
`gain`, which `render-reel.ps1` multiplies the 0.12 by; absent means 1.0. All
eight `aswati-*` beds have one, derived as 10^((-13.38 - LUFS)/20) against
`light-of-my-heart-bg`. If a bed file is ever replaced, re-measure its integrated
LUFS and reset its gain - the old number describes the old file.

**Retired:** the five instrumental beds are in `out/backgrounds/_instrumental/`
— out of the random picker's reach, not deleted. 26 published reels carry them;
whether to leave, re-render, or unlist is an open question for someone
qualified, not an engineering decision.

**~~KNOWN GAP: lane separation is by filename convention only.~~ CLOSED by
P168.** The picker asks the registry what it may use (`audit-assets.py --list
--lane <style> --section audio`) rather than globbing and filtering by name, so
a retired or wrong-lane bed is never drawn in the first place. Since 2026-10-25
that same list also withholds a bed with an observed Content ID claim.

**Rights (P301, 2026-10-25).** Every audio entry in the registry carries a
`rights` block:

```
"rights": {
  "status":     "verified" | "unverified" | "contested",
  "source":     where the file came from,
  "basis":      what the claim to use it rests on,
  "doubt":      why that basis may not hold,
  "content_id": { "checked": date, "result": "clean" | "claimed", "evidence": ... }
}
```

`verified: true` elsewhere in the entry means a human LISTENED to it. It has
never meant licensed, and before this block the schema had no field that could.
That is how `aswati-Steady-Motivation.mp3` reached the #3540 EN reel and got it
blocked globally on YouTube: a Content License sat on disk, and the file's own
ID3 tags read as a phone voice memo remixed twice.

`audit-assets.py` reads the block in ONE place, `rights_block_reason`, used by
both the gate and the picker - P168's lesson, where a rule that lived in one
caller and not the other meant an asset was drawn and then refused.

  - no `rights` block -> BLOCKED. A new bed cannot enter without one.
  - `content_id.result == "claimed"` -> BLOCKED, and withheld from `--list`.
    An observed claim is a known outcome, not a suspicion.
  - `status == "contested"` -> BLOCKED.
  - `status == "unverified"` -> PASSES, and prints a RIGHTS line on every use.
    Nothing in the library is provably clean; production continues by the
    operator's decision of 2026-10-25, with the exposure printed rather than
    hidden.

**Rule for new beds:** listen before adding - a search term is not a
verification, and "acapella nasheed" returns instrumental tracks. Then, before
it enters the registry, run the Content ID check:

  1. Build a test file carrying the bed and nothing else:
     `ffmpeg -f lavfi -i color=c=black:s=1080x1920:r=24 -i <bed> -map 0:v -map 1:a
      -t 60 -c:v libx264 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k <out>.mp4`
  2. Upload it to the channel as **Unlisted**, audience "not made for kids".
  3. Wait for processing, then read the video's **Claims** tab.
  4. Record the date, the result and what was seen in `rights.content_id`.
     Delete the test video.

Ten minutes, and it is the only check here that is not somebody's assurance. A
licence field records a claim; it does not test one. Run on the ElevenLabs
trial bed on 2026-10-24 it came back with no notice; run in October on the
beds already in use it would have found this before eleven reels carried one.

**A licence does not survive its own file.** Read the ID3 tags of anything
downloaded from an aggregator or a remix platform before trusting a
certificate: `ffprobe -v error -show_entries format_tags=title,artist <file>`.
Seven of the eight aswati beds name an uploader rather than a composer.

---

## Change log

| Date | Change |
|---|---|
| 2026-09-09 | Mascot rotation expanded from two lambs to five Qur'anic animals in varied regional dress, driven by kids-lane analytics. Voice now follows mascot gender rather than lamb identity. Kids captions address the parent. Weekly kids cadence. |
| 2026-08-11 | Rewritten. Kids path re-verified end to end on Bukhari #8. Removed the seerah-attribution instruction (P105 violation), the manual MP3 download step (P106), the P079 "not editable" note, and the dead `<keyword>-story-narration-<lang>` convention that contradicted the naming section below it. Adults path marked unverified. |
| 2026-09-10 | Step 4 and step 11 corrected: -Mascot is mandatory with five values (P157), -Resolution defaults to 480p (P164), and the nasheed picker is lane-filtered with no-repeat memory so naming a bed is now an override, not the rule (P159). Lint check count is printed, not hardcoded (P161). |
| 2026-10-16 | Publishing procedure for all four platforms written down for the first time, as its own section: order, the fields each platform needs, the YT/TikTok/IG metadata shape, and the per-platform traps moved out of the kids Step 6 so both lanes read the same copy. Records that none of it is automated and why - the Telegram route is sendMessage, no tokens are in either .env.local, and IG is blocked behind the Facebook appeal. |
| 2026-11-04 | Publishing: Facebook added (Instagram + Facebook as one Meta Business Suite reel, with its Share-step settings); Telegram marked automated (tg-post-set.py); TikTok "Reuse of content" OFF; `platform-texts.py` generates every platform field (P368, after '#Shorts' went into YouTube titles and the Arabic into TikTok captions on R186-R193). |
| 2026-11-05 | TikTok keeps the Arabic matn: the 2026-10-05 no-Arabic rule withdrawn after the operator checked the #38 caption in TikTok Studio (P371); platform-texts.py follows. |
| 2026-11-05 | Choosing the hadith: `list-library.py --notes` puts what the docs say about each unused number beside it (P372). |
| 2026-11-16 | Publishing: agent publishing by Playwright on the operator's PC (IG+FB, YouTube, TikTok) written down as section 5 - approval rule, upload folder, selectors per platform, per-language covers on every platform. First used on #6724. |
| 2026-11-06 | YouTube covers for the UZ and TJ legs: `make-covers.py` (P374), named in platform-<n>.md, uploaded with Upload file. |
