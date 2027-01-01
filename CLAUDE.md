# CLAUDE.md
# Project constitution for hadith-reels
# Auto-loaded by Claude Code on every session
# Last updated: 2026-11-04

---

## 🧑 WHO

**Developer:** Farhod Elbekov — SDET / AI QA Engineer, Charlotte NC
**Stack:** Next.js 16 + TypeScript + Supabase + Claude API + Vercel + multilingual TTS
**Repo:** github.com/Farhod75/hadith-reels
**Sister project to:** hadithverifier.com
**Built as:** sadaqah jariyah — daily authentic hadith reels for social media
---
## 📌 SHORT FACTS — links and accounts (check HERE before asking the operator)

Kept short on purpose (operator 2026-12-08): chat history gets compacted and links agreed in
chat are lost. Anything the operator gives once - a link, an account, a key's location - is
written here in the same session.

- **HV Android (Google Play, closed test):** package `com.hadithverifier.app`. Testers join the
  Google Group https://groups.google.com/g/hadithverifier-testers then opt in at
  https://play.google.com/apps/testing/com.hadithverifier.app (12 testers x 14 days before
  production). Every new reel's Telegram/YouTube text carries the tester line
  (scripts/lib/hv_android.py, P472). Public store link only after production. Full step-by-step invitation
  to send to people: docs/HV_TESTER_INVITE.md (RU/UZ/TJ/EN; includes the 5-15 min wait).
- **HV public contact:** hadithverifier@gmail.com (the operator's personal email stays private).
- **Sunnah.com API key:** received 2026-12-07, in `.env.local` as `SUNNAH_API_KEY` (HR only;
  never in a client bundle). Limits 5 req/s, 5,000/day. Muslim numbering on sunnah.com differs
  from the printed one for some hadiths (1156 -> 404).
- **YouTube Data API key:** created 2026-12-09 in Google Cloud project "My Project 2200" (modular-hulling-490008-s4), key "HR comments YT" restricted to YouTube Data API v3; in `.env.local` as `YOUTUBE_API_KEY`. Used by scripts/comments/yt_api.py (read only; replying needs OAuth).
- **Telegram bot for users:** @HadithVerifierBot. Channel: @SahihHadithReels.
- **Al-Mudarris line:** scripts/lib/al_mudarris.py (P433), wording from HR-handoff-al-mudarris-link.md;
  since 2026-12-23 it names sign-in with Telegram (P505, wording approved by the operator in chat).

---

## 🔧 BETWEEN REELS: ONE TECHNICAL IMPROVEMENT (operator, 2026-12-23)

Between reel sets, do a technical improvement (automation, fix, upgrade) from OPEN_ITEMS.md.
Every next-chat handoff text must carry this line.

## 🔎 START OF SESSION — READ THE REPO, NOT A COPY OF IT

**The docs attached to the Claude project are stale snapshots.** On 2026-10-01
the attached `reel-tracker.md` was at R037 while this repo was at R097, and the
attached `render-reel.ps1` still had the random nasheed picker that P162/P168/
P170 replaced. A stale copy read carefully produces confident wrong answers.

Before the first substantive step of a session, read from THIS REPO, **in this
order**. The order is the point: each one tells you what to look for in the next,
and reading them out of order produces confident wrong answers from a correct
document.

1. `CLAUDE.md` (this file) — constitution, environment, hard rules.
2. `self_upskilling.md` — **what is stale.** Read SECOND, before anything that
   depends on a tool version. ElevenLabs shipped v4 on 2026-09-28 and it was
   found six days later by accident; Kling and FLUX are still a major version
   behind. Check the "Next due" date and run the weekly check if it has passed.
3. `OPEN_ITEMS.md` — **what is still outstanding.** fix_patterns records
   WHY something happened, one Status line at a time across 200+ patterns;
   it is not a list. Everything not in it lived in chat, and chat ends —
   items have slipped that way twice. Read before planning the session, and
   close an item IN THE FILE when it ships, in the same commit.
   Then `AGENT_STATUS.md` (one page) - what the scheduled tasks found since the
   last session. Written by Doc drift check; read it, do not edit its status block.
4. `fix_patterns.md` — **tail only**, for the current P number and the last few
   patterns. One sequence across HR and HV; HR holds the frontier. Never guess
   the next number.
5. `reel-creation-pipeline.md` — the live production flow, the per-language E2E
   checklists, and the pronunciation watch-list. That list is SCOPED TO A MODEL
   (P193) — if step 2 said the model changed, every entry in it has expired.
6. `reel-tracker.md` — tail of Active reels for what shipped and what went wrong,
   plus the asset-reuse tables before picking a nasheed or a scene set.
7. `QA_STANDARDS_AGENT_RULES.md` Section 10 — verification discipline. 10.10 and
   10.11 in particular: read the live repo, and do not add a step to an
   established workflow without checking what the previous run did.
8. `agent-fleet-roadmap.md` — only when the session will touch agents or asks
   what is automated. 15 agents scoped, 1 built. It has three times been found
   missing the agent for whatever had just happened; assume a fourth gap exists.
9. `assets/asset-registry.json` — only when a reel will be rendered. Nothing may
   be used in a reel until a human has classified it, and the renderer enforces
   that, not this document.

**Steps 1–7 are not optional and not a menu.** Steps 8 and 9 are conditional.

### 💸 BEFORE YOU SPEND — the operator pays per token, out of credit

Added 2026-10-26, at his request, after he showed five Anthropic receipts in one
day and the same pattern on the two days before. A working day had been running
about $50, and a measurable part of that was rework this agent created rather
than work the channel needed.

What was wasted that day, named so the rules below are not abstract:

- Stage 3 was run over 26 library rows, roughly 208 model calls, before anyone
  looked for the sweep of 2026-10-17 that OPEN_ITEMS' Production queue already
  records — 34 rows, 19 pass / 4 fail / 12 disagree.
- A caption-correction task was handed to him across three platforms, taken
  from an OPEN_ITEMS entry, without a single post being checked first. All four
  platforms already carried the corrected text. He verified it himself, with
  four screenshots, which is the agent's job done by the operator.
- Three file transfers failed and were re-verified (P300).
- Long jobs were polled every 20–30 seconds through the device bridge.

**The rules, in order of what they save:**

1. **No paid run before searching for an existing result.** Look in `out/`, in
   OPEN_ITEMS' Production queue, and in the tracker. A prior report may be gone
   from `out/` — it is gitignored — but the RECORD of it lives in the docs, and
   that record says what it found.
2. **Verify the premise before handing him a task.** OPEN_ITEMS carries items
   that were fixed and never closed: three were found stale on 2026-10-25 and a
   fourth on 10-26. If the premise cannot be checked from here, ask for ONE
   piece of evidence — never edits across three platforms on an unchecked note.
3. **Poll a long job once, at a realistic interval.** A render is about two
   minutes, a push with E2E about three. Checking every twenty seconds is a
   round trip to his machine and a cost on both sides for nothing.
4. **Batch the verification.** One call that checks five things beats five calls
   that check one.
5. **Open the cited page before producing, and record what else is at that
   reference.** A hadith number is not always one hadith. `bukhari:5185` is the
   merged reference "Sahih al-Bukhari 5185, 5186" and carries a command about
   not harming a neighbour before the one about women; `bukhari:3759` is
   likewise "3759, 3760" and adds learning the Qur'an from four named
   companions; #2654 and #6857 list three greatest sins and four. Storing one
   span of such an entry is legitimate, but a viewer who opens the number sees
   the rest, so the H block has to say what else is there. Skipping this is
   what the #3559 set cost: a citation that resolved to a different hadith,
   four languages reproduced and eight published posts deleted. The check is
   two minutes and it belongs to selection, not to review. See
   `sourcing-pipeline-design.md` Stage 1C.

This is not frugality for its own sake. Every token spent redoing work is a
token not spent on the reels, and he is paying for it.
### ⚠ THE AUTO-LOAD IS SURFACE-DEPENDENT. DO NOT RELY ON IT.

Line 3 of this file says "Auto-loaded by Claude Code on every session", and the
note below says skills are "loaded automatically". **Both are true only in Claude
Code with this repo as the working directory.** Added 2026-10-16, after a session
where neither happened.

Two surfaces where nothing auto-loads:

  - **A cloud/Cowork session reaching this repo over the desktop bridge.** The
    working directory is a container; the repo is a remote filesystem. No
    CLAUDE.md, no skills, nothing. The nine reads above must be done EXPLICITLY,
    as the first action, before anything substantive.
  - **After a context compaction.** The summary that survives is a COPY, and this
    section's whole premise is that a copy read carefully produces confident wrong
    answers. A compaction is a new session for the purposes of this list, however
    much project detail the summary carries. Feeling oriented is not being
    oriented.

**What it cost on 2026-10-16**, recorded because the failure was invisible from
inside it. Four language legs of Bukhari #1903 were produced across a compacted
session in which NONE of steps 1-7 was read up front. Every doc was opened
reactively, after a failure or after the operator asked:

  - `reel-creation-pipeline.md` — after the operator asked why steps kept being
    missed. Two of those misses were written in it.
  - `assets/asset-registry.json` — after the render was BLOCKED by the gate.
  - `reel-tracker.md` — when told to update it.
  - `.claude/skills/reel-producing/SKILL.md` — after the operator asked why the
    agents were not working. All four legs had been produced by hand by then, and
    the defect review had been done against the English blocks rather than
    against that file's Step 2 table.
  - `self_upskilling.md` and `QA_STANDARDS_AGENT_RULES.md` Section 10 — not read
    at all.

Three stale instructions were then followed as current (P253), one of which had
the assistant tell the operator to delete a citation that P150 placed
deliberately. The operator caught all three.


**Agent skills live in `.claude/skills/<name>/SKILL.md`** and are loaded
automatically. Three exist: `reel-producing` (the text half of a reel set,
with a four-case eval corpus), `stt-validating` and `tts-validating`. They
sat in `agents/` until 2026-10-09, which is not a path anything loads from,
so 43KB of written skill was inert for weeks (P206). If a skill is added,
it goes here or it does not exist.

If the repo is not reachable, say so and mark every repo claim as coming from a
snapshot of unknown age, in the same sentence as the claim. See QA_STANDARDS
10.10 and 10.11.

**And when a doc is wrong, fix it in the repo in that session.** Reporting
staleness is not the deliverable; the corrected doc is.

---
### PUSH WHEN A SET CLOSES. DO NOT ASK.

When a set's four legs are published and the tracker rows are written, **commit
and push in the same session.** The set closing IS the trigger. "Shall I commit?"
and "that's your call" are the rule being skipped politely — the operator has to
say yes to something that was already decided.

Written down 2026-10-17, after the rule was found to exist only in the operator's
head and in past chats. What that cost: on 2026-10-16 the repo was **35 commits
ahead of origin**. The pre-push gate had been failing since P215 (2026-10-11) on
a UTF-8 BOM in the scene-prompt sidecars — see P255 — and nobody had read the
error, because a failed push reads like something to handle later. Days of work
existed on one disk with no remote copy.

A push that fails is a defect report. Read it the day it happens.

**WHAT GOES IN THE PUSH, EVERY TIME — the three move together:**

  1. **The change itself** — code, content, or the reel rows.
  2. **Its `fix_patterns.md` entry.** A fix without a P-entry is not finished.
     QA_STANDARDS 10 already requires the fix_patterns entry in the SAME commit
     as the fix; this says it again at push time, where it is actually missed.
  3. **Its `CHANGELOG.md` entry.**

Plus `OPEN_ITEMS.md`: close an item IN THE FILE, in the same commit, when it
ships — that is stated at the top of this file and is routinely the one left out.

Never "document later". The documentation-discipline section below says that for
docs; this says it for the push, because "I'll write the pattern up next time" and
"I'll push tomorrow" are the same failure and they compound: the P-number is the
only durable record of WHY, and an unpushed commit is a record that exists on one
disk.

The P-number is assigned from the frontier when the fix lands, never guessed, and
never reserved in advance.


### PUBLISHING ORDER AND PRESSING PUBLISH (operator 2026-12-18, P494)

By PLATFORM, never by language: Telegram for all four; IG+FB all four EN-RU-UZ-TJ; YouTube all four; only THEN TikTok for all four (caption in a code block, settings line, video and cover as files). Inside this flow press Publish/Done without asking each time. Details: reel-creation-pipeline.md.

### SEARCH PREVIOUS CHATS BEFORE RECONSTRUCTING A CONVENTION.

The operator's conventions live in past sessions as well as in these files, and
these files are incomplete by construction — OPEN_ITEMS says so about itself.
`conversation_search` is one call and it is authoritative where the repo is
silent.

On 2026-10-16 it found the four-platform publishing flow and Workflow K's A/B
design immediately — after both had been reconstructed wrongly from memory
first, and after the operator had to ask for them twice. Search BEFORE
reconstructing, not after being corrected. "I think we documented that" from the
operator is a pointer to go and read, never a prompt to agree or disagree
(QA_STANDARDS 10.9).

## 📝 DOCUMENTATION DISCIPLINE (STRICT — applies to HV + HR)
**EVERY fix, update, or enhancement MUST be documented in the same session it ships.**
- Fixes → `fix_patterns.md` (log immediately after CI green, never deferred)
- Features / enhancements → `CLAUDE.md` + `FEATURES.md` + `CHANGELOG.md`
- Process changes → keep `reel-creation-pipeline.md` and related process docs current
- Update docs BEFORE or ALONGSIDE the code push — never "document later"
- Verify doc updates with git (`git show` / `git log`), exactly like code
- Rationale: docs falling behind capabilities is itself a defect. This rule is
 non-negotiable and a Claude session must not slip it.
---
## ⚠️ DEV ENVIRONMENT GOTCHA — PowerShell file writes get reverted
**On this machine, PowerShell file-API writes to repo files are silently REVERTED**
(`Set-Content`, `Add-Content`, `[System.IO.File]::WriteAllBytes`/`WriteAllText`).
The write appears to succeed, Windows `dir` briefly shows the new size, but git
reads the OLD content (stale blob) and the change never persists/commits.
Likely cause: antivirus controlled-folder-access or a sync/backup tool intercepting writes.
- **FIX: edit repo files in VS Code** (its save path is NOT intercepted) — never via PowerShell file APIs.
- **[2026-10-01, CORRECTED 2026-10-03] Claude's device file-commit mostly
  works — and silently no-ops often enough that it must be verified.** The
  2026-10-01 note claimed this path was NOT affected, on the strength of
  thirteen files that happened to land. On 2026-10-03 it returned `written`
  three times over an unchanged file (P188); each needed a retry. The pattern
  is a SECOND write to a path already written this session, and `force` does
  not prevent it.
  **So: every write is followed by a read that proves it landed** — grep for
  the new text, check the byte count, or `git diff --numstat`. One command.
  Thirteen clean writes was evidence that writes often work, never that they
  always do. The PowerShell file-API restriction above still stands.
- **[2026-10-17] A THIRD PATH, VERIFIED WORKING — scripted Python, with the
  verification attached.** PowerShell writes a Python script to `%TEMP%` and runs
  it; the script edits repo files with
  `io.open(path, "w", encoding="utf-8", newline="")`. Used on ~15 repo files in
  one session — CLAUDE.md, fix_patterns.md, reel-tracker.md, OPEN_ITEMS.md,
  CHANGELOG.md, reel-creation-pipeline.md, asset-registry.json, render-reel.ps1,
  generate-scene.ps1, a SKILL.md and 17 scene-prompt sidecars — with no
  reversion, no BOM, and no line-ending damage across an LF-only file, several
  CRLF files, and one carrying exactly three deliberate bare LFs. All of it is in
  git.

  **Why it survives where `Set-Content` does not:** it never touches the
  PowerShell file APIs the restriction names, and `newline=""` passes existing
  line endings through byte for byte instead of normalising them.

  **THE VERIFICATION IS PART OF THE PATH, NOT AN EXTRA.** Permitted only with all
  four:
    1. assert every anchor occurs EXACTLY ONCE before writing;
    2. write nothing at all if any anchor misses — exit before the first write,
       so a partial edit is impossible;
    3. print byte count before and after, and re-count bare LFs to prove the line
       endings did not move;
    4. read back afterwards — grep the new text, or `git diff --numstat`.
  Same requirement as the bullet above: every write is followed by a read that
  proves it landed. This path does not relax that. It is allowed BECAUSE it
  automates it — and it earns the allowance only while it keeps doing so. The
  guard is real: on 2026-10-17 this very entry failed its own anchor check and
  wrote nothing, because the anchor string was wrong.

  **VS Code is still the rule for hand edits.** This path is for scripted,
  multi-anchor edits across several files, where hand-editing is the more
  error-prone option. A one-line change is a VS Code change.

- This also explains earlier BOM/encoding struggles with `Set-Content`.
- Symptom to recognize: `git hash-object <file>` returns the SAME sha as HEAD even
  after you "wrote" changes; `git status` says clean despite a changed file.
- TODO: investigate root cause (Windows Defender controlled folder access, or sync tool).

### Two SEPARATE hazards, verified 2026-08-23 — encoding, not reversion
These are distinct from the revert above and have their own signatures. Both
destroyed a working file during one session.

- **`>>` and `Out-File` default to UTF-16LE in Windows PowerShell 5.1.**
  Appending one canary line to `.githooks/pre-push` grew it 3410 → 3571 bytes;
  git reclassified the file as `Bin` (`1 file changed, 0 insertions, 0 deletions`)
  and `/bin/sh` could no longer execute it. This silently destroys hooks, `.py`,
  `.sh`, and any file that must be plain text.
- **`Out-File -Encoding utf8` writes UTF-8 WITH BOM.** Python rejects a leading
  U+FEFF: `SyntaxError: invalid non-printable character U+FEFF`. The `utf8NoBOM`
  option exists only in PowerShell 7+, not in 5.1.
- **Safe on this machine:** `Copy-Item` (byte copy), VS Code, and
  `[System.IO.File]::WriteAllText($path, $text)`. Two Python agents were
  installed via `Copy-Item` on 2026-08-23 and persisted and committed normally,
  so the revert above does not affect every write path.
- **`[System.IO.File]` methods ignore PowerShell's current location.** They
  resolve a relative path against the PROCESS working directory, not where
  `cd` / `Set-Location` put you, and they do not error — they read or write
  a DIFFERENT file and report success. On 2026-10-08 a line-ending check run
  as `ReadAllBytes('CLAUDE.md')` after cd-ing into the repo returned another
  file's counts twice in a row, and CLAUDE.md was edited on the strength of
  them. Always pass an absolute path to these methods.
- **`core.autocrlf=true` in BOTH repos, and no `.gitattributes` (P324).** So the
  WORKTREE's line endings are git's to change, not a property of the file: a
  `git checkout --` can hand back the same blob with CRLF where you measured LF.
  It happened on 2026-10-30 to `hadith-verifier/.githooks/pre-push` - LF before,
  CRLF after a revert, identical `hash-object`, and it still ran. The bare-LF
  count below is still worth printing, because it catches endings mixed WITHIN
  one write, which is the damage that matters. But it is not an identity check,
  and a sha taken before a checkout will not match one taken after. The
  authoritative question is always what git says changed:
  `git diff --numstat` - a small insertion count means the write was surgical,
  and a whole-file diff means the endings moved.
- **Verify after writing — never assume:**
  `python -c "d=open('<path>','rb').read(); print(len(d), d.count(b'\x00'), d[:4])"`
  Want: expected byte count, 0 nulls, and a sane first four bytes.
- **To confirm something is IN git, ask git for the CONTENT, not for a status:**
  `git show HEAD:<path> | Select-String <token>`
  An empty `git status` means the working file matches HEAD — which is also
  exactly what you get when your fix was never written to disk at all. That
  misreading cost a full debugging cycle on 2026-08-23 (see P119 correction).
- **Downloads can silently not happen.** A `Copy-Item` from `~/Downloads` will
  fail loudly if the file is absent, but if an OLD file of the same name is
  there it will succeed and install the wrong content. Check `LastWriteTime`.

### Git hooks
`core.hooksPath` MUST be `.githooks`. Check with `git config core.hooksPath`.
If it is empty, Git reads `.git/hooks/` instead and the tracked hook does
nothing. This was the state until 2026-08-23 and it is invisible from the
outside: an older copy in `.git/hooks/` runs and prints the same banner, so the
hook looks alive while every edit to the tracked file has no effect.
Set it with: `git config core.hooksPath .githooks`

---
## 🐑 Talking-mascot kids lane (added 2026-06-13)
- **Mascot stills:** Nano Banana Pro (Gemini, paid API key). Locked reusable
  assets in **tracked** `assets/mascot/` (NOT gitignored `out/`). Edit an
  existing mascot to add poses/outfits — don't re-roll — to keep the face.
- **Lip-sync:** `generate-talking-clip.py` → fal `veed/fabric-1.0` (`FAL_KEY`).
- **DEV GOTCHAS (this session):**
  - Browser image downloads can save with a corrupted extension
    (e.g. `lamb-boy-v1.pn.jpg`). Rename cleanly in VS Code/Explorer;
    Fabric accepts jpg regardless of the wrong-looking name.
  - Install the fal client with `python -m pip install fal-client`
    (not bare `pip`) so it lands in the interpreter running the script.
- **Guardrail:** kids mascots are generic animals only — never the Prophet,
  prophets, angels, Allah, or named Sahaba.

  ### Scene-baked mascots + render-mascot-reel.ps1 (added 2026-06-13)
- **Scene generation:** Nano Banana Pro, attach the locked base mascot
  (`lamb-boy-v1` / `lamb-girl-v1`) as a face reference, prompt the new scene.
  Keeps face consistent across environments. Download to `assets/mascot/`.
- **Render:** `render-mascot-reel.ps1` — talking clips are the audio spine
  (NOT a silent background); nasheed mixes under the voice at 0.20.
- **Route-A motion coupling:** Fabric animates the whole image, so objects
  near/above the head drift with head motion. Keep the mascot large and
  centered, offset moons/large objects to a corner, leave headroom. Route B
  (green-screen over looping scene video) is the fix for fully-static bg — deferred.
- **Downloaded-script gotcha:** new `.ps1` files saved from a browser are
  execution-policy blocked; clear with `Unblock-File .\script.ps1` (metadata
  change, not a content write — revert gotcha doesn't apply).

  ### Narration splitting (split-narration.py, added 2026-06-13)
- Fabric caps ~30s/clip. `split-narration.py --base <base> --audio <story> <moral>`
  concats + splits at silences into out/talking/<base>-clipNN.mp3 (<=28s each),
  then prints the generate-clip loop + render command.
- **Content rule:** ONE mascot + ONE voice per reel (mixing mascots mid-reel
  = two voices). Assign the mascot to fit the hadith; expand the cast reactively
  as the library grows (not up front).

## 🎯 PROJECT GOAL

Generate short-form video reels (15-60s) with authentic hadiths for Instagram/TikTok/YouTube Shorts.

**Features:**
- Daily hadith from Tier 1 sources (Sunnah.com, Dorar.net)
- Multi-language: EN, RU, UZ, TJ. **AR is formally OUT OF SCOPE (P118)** — a
  lane that cannot be human-reviewed must not be produced.
- TTS narration — **ElevenLabs `eleven_v3` for all four languages** (P102/P104
  retired OpenAI and browser speechSynthesis; see HARD RULE 2)
- Auto-generated visuals: Kling animated scenes (adults lane) or scene-baked
  mascot stills (kids lane). No copyrighted imagery.
- One-tap publish to social platforms
- Severity validation: NEVER publishes weak or fabricated hadiths

---

## 🚨 HARD RULES (NEVER VIOLATE)

### 1. Authenticity Gate (CRITICAL)
- EVERY hadith MUST be verified Sahih or Hasan before TTS generation.
- ALWAYS call hadithverifier.com API first → only proceed if severity = "AUTHENTIC".
- NEVER publish hadiths with severity HIGH/CRITICAL (weak/fabricated).
- Reference URL must resolve 200 OK + be in TRUSTED_DOMAINS.

### 2. TTS Voice Selection (P071 → superseded by P102 / P104 / P118)
- **All four languages route to ElevenLabs `eleven_v3`.** OpenAI Nova and browser
  speechSynthesis are RETIRED — P071's routing no longer applies.
- Voice matrix: EN adults James · RU adults Marat (`vQxSi2EuaRWwBw3nn6dK`) ·
  UZ adults Opa Johann · TJ adults Meisam. Kids voices differ per language and
  per boy/girl mascot — see `reel-tracker.md` for the shipped assignment.
- **P118:** RU adults shipped twice narrated by Adam (American English) under an
  `Abrar` label. Verify the voice ID, never the label.
- NEVER fall back to "tr-TR" Turkish for UZ — pronunciation diverges enough to confuse listeners.
- **The ﷺ glyph NEVER reaches TTS, in any language.** `cleanForTTS` in
  `app/api/tts/route.ts` expands it before the request for all five — ar, uz,
  tj, ru and the en default — along with (pbuh), (saw) and p.b.u.h. The
  per-language values are the EXPANSIONS, not a per-language decision about
  whether to expand.
- **Corrected 2026-10-09.** This entry previously read "glyph handling is
  PER-LANGUAGE, measured 2026-08-16: EN, UZ and TJ voice the raw glyph
  correctly, RU does not". The measurement was real but it described model
  behaviour the code makes unreachable, and the doc read as though RU were a
  special case in the pipeline. It is not. Re-checked on eleven_v4 on
  2026-10-09: all languages handle the glyph correctly — which means the
  expansion is now insurance rather than a fix, and is kept because every
  verified reel to date was narrated with it (P118: do not change what
  produced the shipped output without a reason).

### 3. Video Generation
- Use FFmpeg server-side, NEVER client-side WebCodecs (too inconsistent across iOS/Android).
- Background: Kling scenes or mascot stills, NO copyrighted imagery.
- Duration: 15s minimum, 60s maximum for Shorts/Reels compatibility.
- Always include `alhamdulillah` ending fade.

### 4. CI Smart Push Gate (HR pattern — applies to all projects)
- TypeScript check on every push.
- **Python check (P119)** — `ast.parse` on each changed `.py`, then the offline
  `scripts/lib` pytest suite (no network; 161 tests on 2026-11-04 - count with
  `python -m pytest scripts/lib -q --collect-only`, never from this line).
- **PowerShell check (P123)** — `PSParser::Tokenize` on each changed `.ps1`.
  Parses without executing. `render-reel.ps1` IS the render pipeline and the
  asset gate; before this it was checked only by `tsc`.
- **JSON check (P123)** — `json.load` on each changed `.json`, plus
  `audit-assets.py --audit` (reports only) when the asset registry changes.
- All three FAIL if their interpreter is missing. A missing checker must never
  read as success.
- **The hook cannot check itself** — `.githooks` matches `DOC_PATTERNS`, so a
  hook-only change skips everything. Prove hook changes by hand with a
  deliberately broken file BEFORE committing. That manual proof is the only
  verification this file gets.
- Playwright tests block deploy if red.
- **CI is ONE job (P367, checked 2026-11-04):** npm ci, `tsc --noEmit`, `next build`,
  then `tests/hadith-reels.spec.ts`, `tests/admin-session.spec.ts` and
  `tests/tts-route.spec.ts`. No pytest in CI (Sol R12, open). There is no log-agent,
  docs-agent or language-agent - an earlier version of this file listed them; they
  were planned and never built.

### 5. Source Authority
- Tier 1 only for reels: Sunnah.com, Dorar.net, HadeethEnc.com
- NEVER cite Tier 2/3 for published content.
- Always show source attribution overlay in final 3 seconds.

### 6. Multilingual Parity
- Same hadith in 4 languages MUST produce same authenticity verdict.
- TTS audio length: variance ≤ 20% between languages (or trim/extend).
  **Known breach:** the #527 adults set ran EN 66.4s / UZ 51.6s / RU 44.7s /
  TJ 39.8s — a 67% spread, with EN the outlier. Uzbek runs structurally longer
  than EN/RU/TJ because reported speech takes explicit «деди»/«дедим» tags.
- Subtitle timing synced per language. EN/RU/UZ/TJ from scripts/scribe-srt.py since
  2026-11-17 (P422/P423: our draft text + Scribe v3 word timings, so the words on
  screen are ours, never a recogniser's); AR still from Whisper.

### 7. Cost Management
- ElevenLabs `eleven_v3` — cap at $0.50/reel of narration.
- Kling `v2.1/master` image-to-video is the expensive step: 4 scenes per hadith,
  reused across all four language reels. Never regenerate scenes per language.
- Claude API: cache verification responses for 24h (same hadith).
- Use prompt caching (Anthropic) for repeat translations.
- **Current API model string: `claude-sonnet-5`.** `claude-sonnet-4-5` and
  `claude-sonnet-4-6` are gone; `scripts/translate-tajik.ts` still hardcodes
  `claude-sonnet-4-5` and will fail if run — TODO.

### 8. Explanation pages quote sources, never our words (P387)
- **Long hadith (operator, 2026-12-11):** a hadith whose full matn does not fit a 60 s reel is NOT
  cut into an excerpt and NOT made a reel - it goes to the main site, hadithreels.com/hadith/<collection>/<number>,
  full matn in all four languages (e.g. Tirmidhi #2616).
- `hadithreels.com/hadith/<collection>/<number>` is what sets HR apart from the sites it
  draws on: the viewer follows the reel's link and reads the hadith fully - the matn, the
  translation the reel narrated, and what named scholars said about it (operator, 2026-11-10).
- Order, as in the Zad Academy hadith lessons: matn -> Иборалар шарҳи (word meanings) ->
  Ҳадиснинг шарҳи -> Ҳадисдан олинадиган сабоқлар. Ҳадиснинг айтилиш сабаби (sabab
  al-wurud) ONLY when a cited source records one - never inferred from the matn.
- Every word of commentary is quoted VERBATIM from a named source, with its deep link and
  "quoted without changes". No model writes, summarises, merges or translates commentary.
  A hadith with no sourced explanation says "not added yet" - the gap stays visible.
- Files in `content/explanations/` are written only by `scripts/fetch-explanation.py`;
  `scripts/lib/test_fetch_explanation.py` compares every field with the raw bytes stored
  in `content/explanations/raw/` and fails on any difference.
- Sources: HadeethEnc today (ar/en/ru/uz/tg; API terms: no modification, credit the
  publisher - `scripts/lib/source_hadeethenc.py`). Next, each with its own adapter and
  verbatim check first: an-Nawawi's Sharh Sahih Muslim and Ibn Hajar's Fath al-Bari
  (classical Arabic; our translation of them is OUR text and needs an Arabic reader's
  sign-off, as P265, before it is shown); Ibn Kathir's al-Bidaya wa'n-Nihaya for the
  occasion of seerah events; for sabab al-wurud, Ibn Hamza al-Husayni's al-Bayan wa't-Ta'rif
  and Fath al-Bari.
- **Related events (Ҳадисга оид воқеалар)** - stories around a hadith (who acted on it, what
  happened). Each comes from its PRIMARY source (Bukhari, Muslim, Ibn Sa'd, Ibn Hisham...),
  quoted in Arabic with a reviewed translation, cited by book/volume/page, AND carries a named
  muhaddith's sahih or hasan grading of its isnad. No grading -> not shown: Ibn Sa'd and Ibn
  Hisham carry many weak chains (P389).
- Modern seerah books (Uswai Hasana / «Лучший пример», Topbaş's Uzbek «Усваи Ҳасана»,
  Ar-Raheeq) are a MAP, not a source: their footnotes lead to the primary text. Their own text is
  not quoted (copyright, and their translations are loose); they may be named as "see also,
  p. N" beside the primary citation. Nothing is translated from a translation.
  **Where the books are (operator's PC, 2026-11-24) - read them there, NEVER copy their text into
  this repo (it is public):** Usvai Hasana RU `C:\QA\Hadith verification AI app\books\usvai-hasana-ru`;
  Ar-Raheeq al-Makhtum RU/UZ/EN `D:\Arabic_All\Ар-Рахик аль-Махтум`; Ibn Hisham's Sira RU
  `D:\Arabic_All\Сира Ибн Хишама\RU` (UZ and TJ are being translated). Ibn Hisham is primary but needs a
  muhaddith's grading per report before use (P389).
- **Matn corrections without an Arabic reader (P391, operator 2026-11-10).** When the library's
  Arabic differs from its cited hadith by 1-2 words and TWO independent Tier-1 sources (sunnah.com - via
  the local hadith-json mirror - and HadeethEnc) agree word for word, correct the library to them through
  the signed path: `out/candidate-translations.json` with `proposed: {text_arabic}` -> `--sign` ->
  `--library --apply --commit`, sources and reason in `translation_meta`. A word only ONE source has is
  not added; it goes to OPEN_ITEMS. `matn_verified_at` stays NULL - that is still a reader's (P265).
- **`matn_verified_at` is bound to the text (P409, Sol R5).** A database trigger clears it when
  text_arabic / text_english / text_russian / text_uzbek_cyrillic / text_tajik change in an UPDATE that
  does not set it too, and stores `matn_verified_sha256` (hash of those five) whenever it is set. To record
  a re-read, set `matn_verified_at = now()` in the SAME update as the corrected text. text_uzbek and
  text_uzbek_latin are derived and not covered. Same for `matn_screened_at` and text_arabic alone
  (P413): a corrected Arabic loses its screening stamp unless the UPDATE re-sets it after a re-screen. Migration: supabase/migrations/20261112_matn_verified_binding.sql.
  A hamza seat (ئ/ي, ؤ/و) is spelling, not a different word.

---

## 🧰 STACK & FILES

### Core
**Checked against the repo 2026-11-04 (P367).** This list used to name files that
never existed (`verify-hadith`, `render-video`, `lib/tts-router.ts`,
`lib/ffmpeg-pipeline.ts`, four components, `tests/playwright/`, `agents/*.ts`).
If you add or remove a route or module, change this list in the same commit.
- `app/page.tsx` — the public site (library, Watch tab, language toggle - P363)
- `app/admin/page.tsx` — the admin: generate blocks, TTS per section, captions
- `app/api/generate-reel/route.ts` — generates title/story/moral/H blocks (Claude)
- `app/api/tts/route.ts` — ElevenLabs narration; writes straight into the work
  tree at `out/work/{style}/{slug}/{lang}/` (P106); 413 over 1000 chars (P354)
- `app/api/generate-video/route.ts`, `app/api/render-reel/route.ts` — admin-side
  video helpers. Production rendering is `render-reel.ps1` / `render-set.py` on the
  operator's machine, not these routes.
- `app/api/telegram/post/route.ts` — posts to the channel (used by tg-post-set.py); the video goes
  through `lib/slow-upload.ts`, which has no 300 s limit (P524)
- `app/api/reels/route.ts`, `app/api/search/route.ts` — public read routes
- `app/api/admin/verify`, `app/api/admin/logout` — the admin session (P353, P361)
- `lib/voices.ts` — language/lane -> ElevenLabs voice. `lib/caption.ts` — caption
  body (shared by the admin and build-caption.ts). `lib/tags.ts`, `lib/refs.ts`,
  `lib/ui-strings.ts`, `lib/themes.ts`, `lib/mascots.ts`, `lib/supabase.ts`.
- **NOT BUILT** (plan items, reviewed 2026-11-04): a route that calls
  hadithverifier.com before TTS (HARD RULE 1 states it; authenticity is enforced
  today by the library's grade column, the sourcing pipeline and the matn-vs-number
  gate), and the source-attribution end card (HARD RULE 5).
- `lib/admin-session.ts` — **every route that publishes or spends calls `requireAdmin()`
  first** (P353). A correct admin password sets a signed HttpOnly cookie; without it the
  route answers 401. `next dev` on localhost passes without one, so the pipeline scripts
  keep working; Vercel and `next start` never do. A new side-effecting route that does
  not call it is the P353 defect again. HR IS deployed (hadith-reels.vercel.app,
  www.hadithreels.com).
- `lib/ffmpeg-pipeline.ts` — server-side video composition

### Agents (Python, `scripts/`)
- `fetch-explanation.py` — P387: one HadeethEnc entry -> `content/explanations/<slug>.json`
  (verbatim, raw bytes kept, same-hadith check against the library matn) + index + registry.
  Dry run unless `--commit`. HARD RULE 8.
- `lint-content.py` — pre-TTS checks on GENERATED reel text (Workflow E)
- `stt-validate.py` — SRT vs source narration diff (Workflow F)
- `mix-gap.py` — nasheed-under-voice gap per language and the `-NasheedGain` that puts it on
  the P338 target. `--bed <file>` before the render (registry gain x render-reel's base),
  no `--bed` after it (reads each render sidecar, never a log). Read-only; the base and
  narration volumes are parsed from `render-reel.ps1`.
- `tg-post-set.py` — posts a rendered set to Telegram through the dev server's
  `/api/telegram/post`. Dry run by default; `--post` sends. Over 1024 -> video with a short
  caption + the full text as a reply. Every message id lands in `out/tg-<n>.json` the moment
  it exists, and a language already recorded there is refused (P350). Run it detached.
- `register-clips.py` — `--spec out/clips-<n>.json` adds a set's scene clips to the registry
  (verified:false, lanes default adults, a raw take may go in with `lanes: []`, P141);
  `--verify <prefix>` marks them verified at set close. Dry run unless `--commit`; refuses a
  clash, a clip missing from out/backgrounds/new/, or a registry that will not round-trip.
- `render-set.py` — renders a set from `out/render-<slug>.json` (scenes, optional slow copies,
  bed and gain per language, gain may be `auto` via mix-gap). Before anything renders it
  checks P240 per language and picks the normal or `-s` clips, or stops; with `--render` it
  runs render-reel.ps1 -FitScenes -NoReview per language and ends with mix-gap's check.
- `audit-assets.py` + `assets/asset-registry.json` — lane gate, BLOCKS renders (Workflow G)
- `audit-library.py` — per-language integrity checks on the DB rows (Workflow H)
- `.claude/tripwires.json` + `.claude/hooks/tripwire.js` — PreToolUse
  tripwires (P336): one rule per lesson recognising its recurrence in an action.
  `warn` adds the pattern beside the result; `ask` stops for the operator
  (`render-reel.ps1 -NoReview`; a write keyed on `hadith_number` alone). A new
  pattern gets a `**Tripwire:**` line - a rule here, or "none" and why.
- `build-pattern-index.py` — regenerates `PATTERN_INDEX.md` from
  `fix_patterns.md` (P335). `.githooks/pre-commit` runs it and stages the
  result whenever `fix_patterns.md` is committed; `audit-docs.py` fails the
  push if the two still disagree. `.claude/hooks/session-start.js` prints the
  index into every new session (P334) - the patterns load themselves, nobody
  has to remember. Before changing a script, read the patterns listed for it
  under "By file".
- `backfill-book.py` — fills `hadith_library.book` from the Tier 1 page
  (P287/P327). **FORMAT: the page's own English book title, VERBATIM** —
  `The Book of (The Wedlock)`, `The Book on Suckling`, `Prayer (Kitab
  Al-Salat): Detailed Injunctions about Witr`. **Never a transliteration.**
  The source does not publish one, so `Kitab an-Nikah` would be a DERIVED
  string in the one field whose entire job is to be the authority against
  derived strings — and the three rows filled before 2026-10-30 prove the
  point: the one copied from the page (`The Book on Faith`) matches what the
  page still says today, and the two typed by hand (`Kitab as-Sawm`,
  `Ar-Riqaq`) produced two different conventions. The script requires the
  page's TWO JSON-LD sources (breadcrumb position 4 and `about[0].name`) to
  AGREE, and reports instead of choosing when they do not — which is what
  keeps a HadeethEnc *thematic category* («الرقائق والمواعظ») out of a column
  that means kitab. Dry run by default; `--row` to scope (P325).
- `translate-candidates.py` — Stage 2 of the sourcing pipeline (Workflow I)
- `source-candidates.py`, `upload-candidates.py`, `promote-candidates.py` — Stages 0/1/5.
  upload-candidates writes the narrator as its lib/refs.ts NARRATORS key via
  `scripts/lib/narrator_ar.py` (P344 follow-up); an unmapped Arabic name is left as is.
- `make-drafts.py` — `out/set-<n>.json` (title, moral, H per language, written once) + the
  library row read live -> the four `draft.txt` files (P337 lead-in, quoted matn, P342 inner
  quotes dropped) and `out/caption-<n>.json` for build-caption. Lints and dry-runs narration.
  Dry run unless `--write`; never overwrites a draft without `--force`.
- `platform-texts.py` — `--number <n>` -> `out/platform-<n>.md`: every Instagram/
  Facebook, YouTube and TikTok field per language, from the Telegram captions (P368).
  **Paste from it; never compose these texts in chat** - that is how '#Shorts' reached
  YouTube titles and the Arabic reached TikTok on R186-R193.
  It refuses to write a word that mixes Cyrillic, Arabic and Latin letters (P375).
  **After sending a block to the chat:** save the message as sent (from the session
  transcript) and run `platform-texts.py --number <n> --check-sent <file>` - every ```
  block must be a block of platform-<n>.md (NFC). A block is retyped by the model on its
  way to the chat; on #2581 one Cyrillic letter changed inside the TikTok TJ Arabic.
- **Facebook AI label (operator, 2026-12-11):** Facebook flags our reels as 'unlabeled realistic AI
  content'. Every Meta reel must carry the AI label. WHERE: on Facebook AS THE PAGE (not the
  personal profile) open the reel -> '...' -> Edit video -> 'AI label on' -> Save (operator,
  FB app, 2026-12-11). The Business Suite reels composer and edit composer have no such option,
  and the personal profile's reel menu shows only viewer items. Do it right after each Meta
  publish, all four; TikTok keeps 'AI label ON' in its block.
- `make-covers.py` — `--number <n>` -> `cover-<n>-uz.jpg` and `-tj.jpg` in each language's reel
  folder (P376): a YouTube cover per UZ/TJ leg, each on a different scene of the set, title in
  that language (P374). Run it
  before platform-texts.py, which names the file in the YouTube block. Free.
- `publish-narration.py` — copies each set's story.mp3 (narrator + matn, recorded on/after
  2026-10-04, the .txt containing the row's translation) to the public Supabase bucket
  `narration` and rewrites its index.json; the public library's Listen plays it (P362).
  Dry run unless `--commit`; unchanged files skipped. **Run at every set close.**
- `site-videos.py` — content/videos.json: the YouTube reel each hadith page shows, per language, read from our
  channel. Dry run unless `--write`. **Run at every set close**, after the tracker rows and before the commit;
  audit-docs.py fails the push when a reel linked in the tracker is missing from it.
- `narrate-library.py` — Listen for rows with no reel (P370): records the reel S block
  (lead-in + quoted matn) via /api/tts into out/library-narration/, which
  publish-narration.py reads. Dry run unless `--narrate --max-chars N` (paid). Rows in
  `scripts/narration-exclusions.json` are never read aloud - fix the row, then remove it. Its `report` list
  names rows whose matn opens with the companion's words; the lead-in then stops at "reported" (P534).
  `--skip <slug>` leaves out a set that another chat is producing.
- `list-library.py` — unused library rows; `--notes` adds every line of reel-tracker.md and
  OPEN_ITEMS.md that mentions each number (P372) - run it before choosing a set;
  `--row N` (`--candidates`) is the four-language side-by-side read.
- `tidy-out.py` — keeps out/ in the P106 layout (work/ = sets not yet published, published/ =
  archive with each set's loose files in `_files/`, out/_archive/ for one-offs, unused stills in
  out/refs/_unused/ - P444). Dry run unless `--apply`; writes an undo script. Folders of out/ too (P531):
  one that names a published set goes into that set's `_files/`, the rest to `_archive/dirs/`. Run it with
  --apply at every set close, after the tracker rows, before the commit; docs-set.py does so itself, and
  audit-docs.py fails the push while a published set is still in out/work.
- `approve-candidate.py` — Stage 4, recorded: writes the operator's decision onto ONE candidate
  by id, with his words in `review_reason`. Refuses a wrong number, a row that is not
  'verified' (for an approval) and any row already approved, rejected or promoted.
- `scripts/lib/` — sourcing modules + the offline pytest suite (no network)
- `scripts/lib/uzbek-translit.ts` — Cyrillic↔Latin, tested for okina vs tutuq.
  **Do not port to Python.** A second implementation drifts, and okina rules are
  exactly where drift corrupts silently.

### Components
- `components/ReelCard.tsx`, `TTSPlayer.tsx`, `AudienceToggle.tsx`,
  `ThemePicker.tsx`, `VoicePicker.tsx`

### Tests
- `tests/hadith-reels.spec.ts` — public page and API E2E
- `tests/admin-session.spec.ts` — the admin guard (P353), unit
- `tests/tts-route.spec.ts` — /api/tts checks (P354), unit
- `scripts/lib/test_*.py` — the offline pytest suite (render stages, subtitles,
  sidecar, verify-candidates, publish-narration, sourcing modules)
- Agent skills: `.claude/skills/` (reel-producing, stt-validating, tts-validating).
  There is no `agents/` folder of TypeScript agents.

### CI
- `.github/workflows/ci.yml` — smart push gate (1 job)
- `.githooks/pre-push` — local smart scanner. Requires `core.hooksPath=.githooks`.
- HR was the FIRST project to implement this pattern. Idris adopted it later.

### Documentation
- `AGENTS.md` — agent orchestration + session log
- `CHANGELOG.md` — version history
- `fix_patterns.md` — patterns P046 onward (HR-specific). **P-numbers are ONE
  GLOBAL SEQUENCE shared with HV** — the same P-number is the same fix in both
  repos. Never renumber per project. Verify the frontier in BOTH repos before
  assigning: `git grep -n "^\*\*ID:\*\* P1[01][0-9]" fix_patterns.md`
- `QA_STANDARDS_AGENT_RULES.md` — verification discipline (Section 10). There is
  no `QA_STANDARDS.md` in this repo.
- `sourcing-pipeline-design.md` — content sourcing / library-population pipeline.
  Written 2026-06-14 and NOT updated since; read it as a proposal to validate,
  not a current spec.
- `reel-tracker.md` — every reel shipped, with the defects found in each

---

## 📋 PRE-FLIGHT CHECKLIST (Run at START of every session)

```bash
# 1. Read constitution
cat CLAUDE.md QA_STANDARDS_AGENT_RULES.md AGENTS.md   # fix_patterns: tail only

# 2. Check repo state
git status
git log --oneline -5

# 3. Confirm the hook is actually wired
git config core.hooksPath          # must print .githooks

# 4. Check HV and HR are serving, reach Supabase, and (HV) still have a live
#    Claude model. HV returns {"status":"ok","db":"reachable","claude":"ok","ms":N};
#    HR the same without "claude". 503 = degraded: read `db` / `claude`. HV's
#    route since P291; the Claude check and HR's route since P388 - HV's real
#    outages (P90, P129) were a retired model while the database answered.
curl -s https://hadithverifier.com/api/health | jq
curl -s https://www.hadithreels.com/api/health | jq

# 5. Run the suite the pre-push hook runs (P351). There is no test:smoke
#    script and there never was - this step named one from the first commit.
python -m pytest scripts/lib -q
npx tsc --noEmit
```

---

## 🔁 STANDARD WORKFLOWS

### Workflow A — Fix a TTS bug
1. Identify language affected
2. Check `lib/voices.ts` — is the correct voice ID selected? (verify the ID)
3. Search fix_patterns.md for P0XX matching symptom
4. Add Playwright test reproducing the bug
5. Apply fix
6. Run `npx tsc --noEmit` and the relevant spec (`npx playwright test tests/tts-route.spec.ts`)
7. Update fix_patterns.md if novel pattern
8. Commit: `fix(tts): description [P0XX]`

### Workflow B — Add a new language
(P367: the old steps named `lib/languages.ts`, `lib/i18n/` and a language-agent,
none of which exist.)
1. `lib/voices.ts` — the voice (ElevenLabs voice ID - verify the ID, not the label)
2. `lib/ui-strings.ts` — the public page's words; `lib/caption.ts` CAPTION_L10N
3. `lib/tags.ts` / `lib/refs.ts` — tag, collection and narrator names
4. The DB column for the language, and the render/narrate scripts' language lists
5. Manually verify transliteration if non-Latin script

### Workflow C — Multilingual audit
There is no automated multilingual suite (P367: `npm run test:multilingual` never
existed). The checks that exist: `audit-library.py` (per-language row integrity)
and reading the four languages side by side against the Arabic (Workflow I, 3a).

### Workflow D — Pre-publish verification
1. authenticity-gate must pass (Sahih/Hasan only). Operator rule 2026-12-11: NO hasan li-ghayrihi,
   da'if or anything graded only by support from other chains - to avoid disputes and accusations.
   A hadith graded "hasan li-ghayrihi" (e.g. #4250) is skipped, not argued for.
2. TTS audio generated for all 4 languages
3. Video file: 15-60s, <50MB
4. Subtitles: stt-validate at the render gate (Workflow F) - there is no
   caption-sync.spec.ts
5. Source attribution end card - NOT BUILT (HARD RULE 5; plan item)

### Workflow E — Lint generated reel text before TTS
1. Generate story/moral/seerah in the admin
2. Save the S:/M:/H:/C: blocks to `draft.txt` (gitignored)
3. Pull the matn: `select text_<lang> from hadith_library where ...`
4. Run: `python scripts\lint-content.py draft.txt --lang <lang> --matn "<matn>" --book "<library book column, empty if none>"`
5. Read every FAIL and WARN — they are heuristics, not verdicts.
   Two are STRUCTURAL (P128), added after the #2999 kids set:
   - `missing-block` WARN — a dropped label MERGES two blocks. TJ #2999 lost
     its C: label and the caption title ended up inside the seerah block.
     Check the END of the block above, not just for absent content.
   - `duplicate-block` FAIL — two blocks with identical text. RU #2999 returned
     S and M as the same paragraph; the reel would have narrated it twice.
6. Fix in the admin, re-lint, then generate TTS
7. **Re-sync `draft.txt` after ANY edit made in the admin.** Workflow F compares
   the SRT against this file; a stale draft produces false mismatches and, worse,
   means the text that actually shipped was never linted in its final form.
8. A clean run means these NINE checks passed. It does NOT mean the text is
   correct — read it yourself. Human review is still the gate.

### Workflow F — Validate subtitles at the render gate
1. `render-reel.ps1` runs `stt-validate.py` itself before the burn (P188),
   then pauses at "REVIEW SUBTITLES before they are burned". Under
   `-NoReview` there is no pause: the validator runs `--strict` and a HIGH
   finding STOPS the render before the burn (P339) - fix the cached SRT
   (P211) and re-run, or pass `-AcceptSubtitleFindings`. P356: that switch
   accepts findings (exit 3) only - a validator that could not run always
   stops; a missing draft stops an EN/RU render before it starts; and with
   the pause, the SRT you saved is validated again, strict, before the burn
   (a HIGH then asks: fix and ENTER, or type BURN)
2. To re-run it by hand:
   `python scripts\stt-validate.py --srt "<srt>" --source <draft> --lang <lang> --narration "<mp3>"`
3. `draft.txt` must hold the SAME language's S:/M: blocks as the SRT — a
   mismatch shows as ~0.01 similarity
4. Fix every HIGH in VS Code, save, then press ENTER at the gate
5. Type Cyrillic corrections on a Cyrillic layout — Latin homoglyphs are
   invisible on screen and the check exists because they shipped once
6. **Run this AT the gate, not after the render.** Running it afterwards means a
   defect is already burned into the MP4 and the reel must be re-rendered.
7. Interactive runs are warn-only; under `-NoReview` the render runs it
   `--strict` and any HIGH stops the burn (P339). HIGH includes the narrator
   lead-in, the honorific formulas and the matn's quotation marks (P342) -
   who is speaking is never a MEDIUM. A missing pair of quotes is MEDIUM.
   A clean run means these checks passed, not that the subtitles are
   correct — read them

### Workflow G — Adding an asset to the library
1. Put the file in `out/backgrounds/`, `assets/mascot/`, or
   `out/backgrounds/new/normalized/`
2. LISTEN to it or VIEW it. A search term is not a verification.
3. Add an entry to `assets/asset-registry.json`: classification, lanes,
   `verified: true`, and why
4. `python scripts\audit-assets.py --audit` — should report zero unregistered
5. An asset absent from the registry will BLOCK the render, by design

### Workflow H — Audit the library before a sourcing batch
1. `python scripts\audit-library.py` — all rows in `hadith_library`
2. Or one row: `--row 527`  ·  candidates: `--table hadith_candidates`
3. Read every HIGH — those are defects in the SOURCE ROW, and every reel
   made from that row inherits them
4. HIGH: Tajik column is a Russian copy (P050) · Latin homoglyph inside a
   Cyrillic word (R027) · grade outside sahih/hasan
5. WARN: wrong okina in Uzbek (R024) · Latin/Cyrillic mixed between the two
   Uzbek columns (R036) · missing or homepage-only source URL
6. INFO: empty language fields (which rows cannot make a 4-language set) ·
   long Tajik text with no Tajik-specific letters
7. Read-only — it never edits. Fix in Supabase, re-run
8. `--strict` exits 1 on any HIGH, for use as a gate later
9. Run it after ANY manual DB edit. lint-content.py cannot see these defects:
   it reads generated reel text, and the generator paraphrases, so the DB
   sentence never appears verbatim in draft.txt

### Workflow I — Stage 2: translate sourced candidates
1. Candidates must be at `status='deduped'` with `text_arabic` present
2. Dry run first (free, plan only): `python scripts\translate-candidates.py --limit 10`;
   then, after the operator's yes, the PAID run: add `--translate` (P519)
3. Read `out\candidate-translations.json` — the full text, not the previews
3a. **Read all four languages of the row SIDE BY SIDE**, against the Arabic:
    `python scripts\list-library.py --candidates --row <number>`
    This is the cheapest check the project has and the only one that has ever
    caught a cross-language defect. Two in one day: P233, where an addition the
    matn does not contain appeared in ALL FOUR languages and so read as correct
    in each one alone; and P234, where an interpolation sat in the Tajik while a
    note sent every reader to the Uzbek, which was already clean. No automated
    gate produced either - `lint-content.py` passes them, Stage 3 scores each
    language separately, and a per-language review cannot see a pattern that
    only exists across languages.
    What you are looking for: a clause present in some languages and not others
    (one of them is wrong - find out which), and a clause present in ALL of them
    that is not in the Arabic (unanimity is not evidence; it is the signature of
    a move the model reaches for in every language).
4. Check against the Arabic: did anything get ADDED? A clause, an attribution,
   a ranking, a comparison. The matn is the only thing the translation may say
5. Any `[UNCERTAIN: ...]` marker is the model abstaining — that field needs a
   human, not a retry
6. Correct the JSON itself - a fix belongs in the reviewed text, never in an
   SQL patch after the write (P177). Then sign it and ship it:
   `python scripts\translate-candidates.py --sign`            # hashes what you read
   `python scripts\translate-candidates.py --apply --commit`  # writes it, no model calls
   `--apply` generates nothing: the signed text is the text that ships, and it
   REFUSES if the file changed after you signed (P219). Never leave a second dry
   run going while a review is open - that is the race P219 records.
   Plain `--commit` WITHOUT `--apply` generates fresh text and writes that,
   which is not the text you just read
7. Derive the Uzbek Latin from the canonical Cyrillic — never translate it,
   never transliterate by hand (D4):
   `npx tsx scripts/derive-uzbek-latin.ts`          # dry run, read the Latin
   `npx tsx scripts/derive-uzbek-latin.ts --number <n> --commit`   # one row, ON THE OPERATOR'S COMMAND only (P530)
   It calls `deriveBothScripts` in `scripts/lib/uzbek-translit.ts`, which is
   tested for okina (U+02BB after o/g) vs tutuq (U+02BC elsewhere) and folds
   every apostrophe variant to one result. Any ambiguity flags in the output
   mean a human decides, not the script.
8. ALWAYS from `text_arabic`. Never from another language column — P075 built
   the current Tajik by translating text_uzbek, and «Неки» for «Некӣ» (R037)
   is what that produces

### Workflow J — Produce an animated adults reel (scene lane)
1. Verify the DB row first: grade, all four language texts, diacritics.
   **The matn-vs-number check is now a GATE inside `render-reel.ps1` (P319).**
   It runs at STEP 0 and refuses the render unless the row's Arabic is
   confirmed to sit at the number it cites - and it refuses just as hard when
   it CANNOT check, per HARD RULE 4. You no longer have to remember to run
   `verify-matn-number.py`; you have to fix the row when it says no.
2. Generate text in the admin → `draft.txt` → Workflow E
3. TTS per language — the route writes into the work tree (P106); nothing to download
4. Four NEW Kling scenes per hadith, MODE B (no figures BY DEFAULT - see THE FACE
   DIAL in animated-reel-scene-prompts.md for when anonymous figures are
   permitted, and when they are not), drawn from settings the
   matn implies — never from imagery it does not contain (P111 rule 14):
   `.\scripts\generate-image.ps1 -Name "<prefix><number>-<scene>" -Count 3 -Prompt "..."`
   BEFORE writing the prompts: `python scripts/used-scenes.py` (places/objects of the last 6 sets)
   and `python scripts/used-scenes.py --check "<planned places, objects>"` - exit 1 = a repeat;
   pick another place/object (operator, soft rule: distinct across 5-6 hadiths).
   (prefix = the collection: b Bukhari, m Muslim, t Tirmidhi, ad Abu Dawud, ij Ibn Majah, n Nasai,
   ah Ahmad - e.g. t1987-sand. P412: all three generators check it against the library and refuse a
   wrong one.) A still that is right but for one thing (footprints, a stray object) is EDITED, not
   regenerated or animated around: `.\scripts\edit-still.ps1 -Name "<new name>" -Source "out\refs\<pick>.jpg"
   -Prompt "<what to change AND what to keep>"` (FLUX Kontext, P402/P412).
   Review the stills (MODE B, era, and for prayer/dua scenes the PRAYER
   DIRECTION rule - never facing the sun or a door, P340) AND the action
   itself - where water comes from and lands, what a gesture means (P343).
   **P454 - REAL REFERENCE FIRST (operator, said more than once).** Before writing a still
   prompt for any real place, building or object - a landmark (al-Masjid an-Nabawi, its
   courtyard umbrellas), a period object (sandals, a miswak, a vessel) - look at real photos and
   specs of it on the internet and write the prompt from them: shape, scale, material, how it is
   used. A description from memory is not a reference. Then review every pick ZOOMED IN against
   that reference: paired things are a true left + right pair (mirror images); 7th-century scenes
   carry no modern forms (no slides, no wide-band flip-flops); no toes or feet inside footwear; a
   landmark keeps its distinctive features at their real scale. Do not combine unrelated props in
   one frame (the operator took the obdasta out of the miswak frame). Every era detail goes INTO
   THE PROMPT up front - construction (hand-cut sole, no stitched welt), what is absent (no buckles,
   no metal, no heel straps), true left/right pairs - not fixed afterwards with an edit (the
   operator, #15: "this is all done while writing the prompt"). Show him only picks that
   passed this check, and say which reference each was checked against,
   then
   `.\scripts\generate-scene.ps1 -Name "<prefix><number>-<scene>" -Image "out\refs\<pick>.jpg" -Duration 10 -Prompt "<MOTION only>"`
5. **Moving the clips is no longer required (P217).** `generate-scene.ps1`
   writes to `out\backgrounds\new\`; `render-reel.ps1 -Scenes` now resolves a
   clip from `normalized\` and falls back to `new\`, and says which it used.
   The old Move-Item blocked four sets (June #1520, 8/11 #1, 8/16 #527, 10/11
   #5027) while enforcing a property animated mode does not use - it normalizes
   every clip itself. Promotion into `normalized\` is still worth doing for a
   clip you want in the RANDOM pool, which does need pre-normalized input:
   `Move-Item out\backgrounds\new\<slug>-*.mp4 out\backgrounds\new\normalized\`
6. **Kling can exceed the hook's 8-minute poll deadline** (one #527 scene took
   505s against a 480s limit). The job usually COMPLETES server-side — recover it
   rather than paying twice:
   `Invoke-RestMethod -Uri "https://queue.fal.run/fal-ai/kling-video/requests/<id>" -Headers @{Authorization="Key $key"}`
   then download `$r.video.url`.
7. `.\render-reel.ps1 -Style adults -Lang <lang> -Slug <slug> -Scenes a.mp4,b.mp4,c.mp4,d.mp4 -Open`
8. Reuse the same four scenes for all four languages — never regenerate per language
9. Update `reel-tracker.md` after the COMPLETE set ships, not per reel
10. CLEAR the set's entry from the Production queue in `OPEN_ITEMS.md` in the
    same pass (P227). The tracker records completion and OPEN_ITEMS plans
    work; only the tracker was in this ritual, so #1631 read as IN PROGRESS
    for four days after it shipped and a later session nearly regenerated it.

### Workflow K — Stage 3: A/B verify translations
1. Candidates must be at `status='translated'` with all language fields filled
2. Run `audit-library.py --table hadith_candidates` FIRST — Stage 3 does not
   check conventions, and a row with a divine-name or diacritic defect will
   pass A/B cleanly (P120)
3. Dry run: `python scripts\verify-candidates.py --limit 10`
4. A = `claude-sonnet-5`, B = `gpt-6.1-sol`. B never sees A's output.
   **This line read `gpt-5.6-terra` until 2026-10-30** - twelve days and 47
   commits after the move (`cf19813`, 2026-10-18, P275), six of which edited
   this file. A stale model string here is not cosmetic: read against the
   script's own banner it looks exactly like undeclared drift with step 8
   never run, and on 2026-10-30 it stopped a workflow to re-investigate a
   question this repo had already settled. **`MODEL_B` in
   `verify-candidates.py` is the authority; this line follows it.**
5. Read the disagreement rate at the bottom. Near 0% over a real batch means
   the passes are correlated and B is buying nothing; very high means mistuned
6. `--commit` writes `verify_a` / `verify_b` / `verify_agreement` and sets
   `status='verified'` or `needs_human`
7. **A `pass` is eligibility for human review, never an insert (G1).**
   Disagreement is the output this stage exists to produce — never resolve it
   with a third pass or by preferring one model
8. Re-run `probe-passb.py` whenever either model version changes. Competence is
   per-defect-class and is not inherited across versions (P120)

---

### Workflow L — Source a SPECIFIC hadith into the library (NO API key)

Use when you have a hadith in hand — from a course, a slide, a request — and
want it in the library. This is NOT the discovery path (that is he-refs.py by
category).

**Dorar alone is sufficient. It returns matn + rawi + collection + number +
grade.** No SUNNAH_API_KEY, no HadeethEnc id. `upload-candidates.py` says so in
its own header and `sourcing-pipeline-design.md:148,155` says so in the table.

0. With a sunnah.com number in hand (P527, P532): `python scripts\source-candidates.py --source live --refs bukhari:2554 --matn-only`,
   read `out/candidates.json` (matn without the isnad, narrator filled), then `upload-candidates.py --from-json out\candidates.json`
   and `--commit`. Leave --matn-only out when a story surrounds the quoted words.
1. Write one Dorar query per line — a distinctive phrase of the Arabic matn:
   `out/source-queries.txt`
2. DRY RUN (default, no writes):
   `python scripts\upload-candidates.py --queries out\source-queries.txt`
3. Review `out/candidates-dorar.json`. Expect SEVERAL rows per query — Bukhari
   and Muslim variants, long and short forms. Pick by matn length and by which
   wording the source you are working from actually used.
4. `--commit` inserts into **hadith_candidates** (staging), never hadith_library.
5. Then Workflow I for translations — ours, not the source's (P178).

**Do not reach for SUNNAH_API_KEY.** There is no self-serve signup: a key is
issued by hand after you open an issue on sunnah-com/api. It is not needed for
this and it is not a blocker for it.

**Do not browse HadeethEnc categories to find a named hadith.** It has no text
search, and a hadith you can name may simply not be in the categories you
browse. That path is for discovery by theme.

## 🐛 BUG LOG (auto-updated by Claude Code)

<!-- Claude Code: prepend new bug entries below this line -->

## REFERENCE: Key HR Patterns

### P119: Pre-push hook blind to Python, and pointed at nothing
**Symptom:** 404 lines of new Python pushed with `Doc=3` and a TypeScript check
**Root cause:** no `.py` category, so it fell through to `tsc`; and `core.hooksPath`
was unset, so the tracked hook never ran at all
**Fix:** `PY_PATTERNS` + `ast.parse` + pytest branch; `git config core.hooksPath .githooks`
**Lesson:** a gate is not proven by passing — it is proven by failing on demand

### P111 / P115 / P116: the model finds the adjacent exit
**Pattern:** forbid invented FACT and it invents COMPARISON; forbid comparison and
it invents SOURCE; forbid source and it invents IMPORTANCE. Length pressure is
fabrication pressure. Ask what remains sayable that is not checkable against the matn.

### P071: UZ/TJ browser TTS missing — SUPERSEDED
**Was:** route UZ/TJ to OpenAI Nova. **Now:** all languages use ElevenLabs
`eleven_v3` (P102/P104). Kept here because the routing note misled a later session.

### P052: FFmpeg silent crash on Vercel
**Symptom:** Video generation works locally, returns 500 on Vercel
**Root cause:** Vercel serverless function 50MB unzipped limit; ffmpeg-static is 70MB
**Fix:** Use Railway worker for FFmpeg, Vercel only for orchestration

### P063: IG API rate limit
**Symptom:** First 10 publishes work, 11th onwards fail silently
**Fix:** Add `INSTAGRAM_RATE_LIMIT_DAILY=200` env, queue overflow to next day

### P058: Caption sync drift on Arabic
**Symptom:** Arabic captions appear before audio (RTL timing offset)
**Fix:** Apply -0.3s offset for RTL languages in subtitle generation

### P074: Severity cache stale after HV API update
**Symptom:** Cached AUTHENTIC verdict served after hadithverifier flagged the hadith
**Fix:** Cache TTL 24h max. Invalidate on webhook from HV admin queue.

### P079: admin story field not editable — FIXED
The admin's title, story, moral and seerah are editable textareas (CHANGELOG
"P079"; `data-test="title-edit"` / `"story-edit"` in app/admin/page.tsx). This
entry said STILL OPEN until 2026-11-04 (P367).

---

## 🌐 KEY URLS

- Repo: https://github.com/Farhod75/hadith-reels
- CI: https://github.com/Farhod75/hadith-reels/actions
- Upstream API: https://hadithverifier.com
- Sources: Sunnah.com (primary), Dorar.net, HadeethEnc.com
- Sunnah.com API: key received 2026-12-07 (issue #3675), `SUNNAH_API_KEY` in .env.local
- HV Android testers: https://groups.google.com/g/hadithverifier-testers -> https://play.google.com/apps/testing/com.hadithverifier.app
- TTS: ElevenLabs `eleven_v3`, all four languages

---

## 🛠️ AUTO-LOGGING PROTOCOL

When Claude Code starts work, it MUST:

1. Before code changes — append `[WIP]` to BUG LOG with timestamp
2. After tests pass — update to `[DONE]` with pattern ID
3. If novel pattern — append to fix_patterns.md (ONE global P-sequence with HV —
   verify the frontier in BOTH repos before assigning)
4. At session end — append to AGENTS.md session log
5. Commit format: `<type>: <description> [P0XX]`

---

## 🕋 PHILOSOPHY

Sadaqah jariyah. No ads. No tracking.
Every reel must be authentic — better to publish 1 verified Sahih hadith than 10 unverified posts.
Quality > speed. Trust nothing without HV verification.
