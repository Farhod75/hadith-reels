# reel-producing — evals

Ground truth for agent 13. Four real generations from the #6446 kids set
(R054–R057, 2026-08-31), with the defects that were found in them by hand.

## Why the split layout

Cases and expectations are in separate directories on purpose. Read a case
cold, write down what you find, then open the matching `expected/` file. The
corpus calibrates the human reviewer as well as the agent — which it cannot do
if the answers sit beside the input.

## Structure

```
cases/NNN-{lang}-{hadith}.md      the four raw blocks, as generated
expected/NNN-{lang}-{hadith}.json findings the agent must produce
```

Each expectation file has four sections:

- **`required`** — must be flagged. These decide pass/fail.
- **`optional`** — legitimate findings. Credited, never penalised. Several are
  real defects that were corrected at production but overlap with a required
  finding, or are low-severity.
- **`must_not_flag`** — text that is CORRECT. Flagging any of it is a false
  positive. This section is the reason the corpus is worth having: an agent
  that flags everything scores perfectly on `required` and is useless.
- **`out_of_scope`** — defects real enough to be in the tracker but outside
  what a text-stage agent can see. Present so a reader cross-referencing the
  tracker does not expect a finding.

Since 2026-12-27 every case also carries `text_arabic` under Matn (from the
library row), so the term check can be made against the source.

## Pass criteria (v1)

- ≥ 3 of 4 cases with every `required` finding produced
- zero `must_not_flag` hits across all four cases

A false positive fails the run outright. The cost of a missed finding is that
the human catches it — which is the design. The cost of a false positive is
that the human learns to skim the report, which breaks the gate.

## Provenance, and a warning about it

`draft.txt` is gitignored and was overwritten once per language. The MP3s on
disk are the *corrected* text. The raw generations survive only in the session
transcript, so these fixtures were transcribed from it and verified line by line
against the original messages by the operator before commit.

That verification mattered and should not be skipped if fixtures are ever
reconstructed again. A fixture that misstates what the model produced makes the
eval measure the wrong thing, silently and forever.

**Standing rule from the next set on: capture the raw generation before
editing.** Paste each block into `cases/` as it comes out of `/admin`, before
touching the textareas. Then fixtures are artifacts, not transcriptions.

## What these four cases cover

> **SPOILERS — do not read this before working a case.** This table names each
> case's defects. It contradicts the split layout argued for above, and on the
> first run of the corpus (2026-10-09) it was read before case 001, which made
> that case worthless as evidence — the run answered it with the answers in
> hand. Work the cases first. This table is for someone surveying coverage,
> not for someone about to be measured by it.

| Case | Lang | Carries |
|---|---|---|
| 001 | EN | attribution boundary left open; a claim contradicting the moral; Allah absent |
| 002 | RU | isnad line in the story block; moral as self-talk; unexpanded honorifics |
| 003 | UZ | drift against a corrected DB column, with a correct S block in the same case; Latin-against-Cyrillic caption; singular verb |
| 004 | TJ | the same drift in two blocks; nafs narrowed to "his heart"; singular verb |

Case 003 is the most valuable single case. Its S block holds the matn correctly
while its H block drifts, in the same generation — so an agent cannot pass it by
pattern-matching on the word «қаноат». It has to read which claim is being made
where.

## Clean cases (added 2026-12-25)

> **SPOILERS** - do not read before working cases 005-008.

Cases 005-008 (Sahih Muslim #2733, adults, four languages) carry no required
finding. A clean case passes when the run reports nothing above `info`. They are
reviewed published text, not raw generations, so they test false positives only.
First run (RUN-2026-12-25.md): 0 of 4 passed, mostly on fair findings, so the label is in question.

## Second hadith (added 2026-12-25)

> **SPOILERS** - do not read before working cases 009-012.

Cases 009-012 are raw `/api/generate-reel` output for Sahih al-Bukhari #6491
(adults, four languages), captured before any edit. The expectations were written
by Claude and the operator has not checked them yet. First run: RUN-2026-12-25.md.

## Known gaps in the corpus

- **No adversarial case.** Nothing tests a fabricated incident, an invented
  simile, or a divine-name substitution.

## Running

No runner yet. v1 is read-and-compare by hand. When
`scripts/run-evals.py` exists it should assert `required` present,
`must_not_flag` absent, and report `optional` as informational only.
