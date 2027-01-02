# Open items

**What this file is for.** `fix_patterns.md` records WHY something happened and
carries a Status line at the bottom of each pattern. That is 200+ Status lines
scattered through one long file, and it is not a list of what is outstanding.
Everything else lived in chat, and chat ends. Items have slipped twice that way.

**The rule:** an item leaves this file only when it is DONE, or deliberately
dropped with the reason written here. Not when it stops being interesting.

Read at session start, step 3. Added 2026-10-08.

**Completeness.** This file was first assembled on 2026-10-08 from one
session's view, and four items from earlier sessions were missing on the first
pass — found only because the operator asked whether everything had been
carried over. Assume it is still incomplete. Add to it rather than trusting it.


---

## Sol 6.1 technical audit, 2026-11-03/04 - every finding checked against HEAD

The operator ran the Sol 6.1 audit on `out/deliverables/sol-audit-2026-11-03.zip`
(snapshot 57eedca). Each finding was re-read against the code at fa359d3 before
it went on this list (CLAUDE.md "verify the premise"). R-numbers are Sol's.

- **Sahih al-Bukhari #1284 (These Tears Are Mercy) - PUBLISHED 2027-01-02 (R538-R541, TG 730-737, YT SWsw6bMiaJg / 8q6-iInY1EY / lKwGAgb1N4U / mF3fl-olo5o; IG+FB by publish-run.mjs, FB AI badge seen on all four: EN 1631538699000673, RU 2749855702117236, UZ 1595303355740395, TJ 4612642398974177; TikTok handed to the operator); library 5e68f923, slug bukhari-1284.** Next reel: R542, slot deeds (дело), the second and last set of the Kling test; then compare views. Never say that the child of #1284 died (Ibn Hajar: a girl, Umamah, who lived). Bukhari 2472 (thorny branch) is the hadith of Muslim 1914, R270-R273: skipped.
- Open: nothing compares what Scribe heard with the draft, so a word spoken as another word passes with 0 findings (UZ олгани / ўлгани, #1284). Wanted: list the words whose Scribe spelling differs from the draft by one vowel, and show them before the render.
- Open: new nasheed beds (operator 2027-01-02: the library must grow, free only). Refused by the operator after listening: NUR Vocals (EUR 19.99 a track; "Where Calm Stays" is not a nasheed), "HAMD" (Abdul Haseeb Khan) and "Dua Mango" (Nazeer Nadir): Indian style, not wanted. Refused on rights: "Falak al-hamd" (Zayn Siddiqui, owned by Symphonia Al-Sharq), Islamic Audio Library (no author or licence named), Halal Sounds free licence (YouTube only). DONE 2027-01-02: path-to-jannah-bg-s2 and light-of-my-heart-bg-s2 are in the registry (adults). Waiting for the operator's ear: aswati-Victory-March-s2 (77.55 to 148.85 s) and -s3 (from 148.85 s), cut in out/bedtest/, energetic. All four came back "No issues found" in one private test upload, jTC6gosm7UY: delete it on the operator's yes. Not split: vocal-nasheed-07 and Steady-Motivation (claimed), Heartfelt-Gratitude (retired). Offered: an own recording of wordless humming with written consent. Before a bed enters the registry: the operator listens, then the unlisted Content ID test.
- Open: hv_short.py cfg places the stamp and the cards by the share of the text, up to 1.6 s off. Take the times from Scribe words (scribe-srt.py scribe()), and refuse a label that wraps past its box in page.html.
- Open: #6478 has no explanation page. HadeethEnc 3608 (ar/en/ru) has another wording (ما يلقي, يرفعه الله, تعالى twice: more than the 2-word variant allowed) and adds the hadith of Bilal ibn al-Harith, so fetch-explanation.py refuses it (2027-01-01).
- DONE 2027-01-01: the daily cross-check committed from the Linux bridge and its git checkout deleted another chat's uncommitted edits (redone in 9fd58de). Its prompt now allows git writes only in Windows PowerShell and forbids restoring a file it did not change.
- The operator said yes on 2027-01-02: Kling only for the opening scene and the scenes where motion matters, on two sets, R538 and the next one; then compare the views. Median views per reel 5-9 days after posting, Kling (R250-R333) against code motion (R334 on): YouTube 124 / 256, TikTok 0 / 114, Instagram 1751 / 474. The Instagram fall began while Kling was in use; cause not proven.
- Open: Shorts published before #6488 leave YouTube's AI question unanswered (P542 answers it from now on). Answering them in Studio needs the operator's yes.
- Candidates on small sins (operator asked 2027-01-01): Musnad Ahmad 22808 (sticks for one fire, HadeethEnc 66224) (Bukhari 6478 done, R530-R533). Bukhari 6492 and 6308 (HadeethEnc 3300 for the first) are words of Anas and Ibn Masud, not of the Prophet.
- DONE 2027-01-01 (P541): the scheduled task "Отчёт по просмотрам рилсов" runs scripts/views/*.js unchanged, ticks "Публикации" + "Лента Instagram", and calls collect.py --skip fb. On the operator's yes the separate Facebook run is dropped: Meta gives one number for both.
- Open: #6407 has no explanation page: find-hadeethenc.py finds no entry in HadeethEnc.
- Open: #2441 has no explanation page: find-hadeethenc.py finds no entry in HadeethEnc.
- #6077 explanation page: related event added 2027-01-01 (HadeethEnc 8409, ar/en/ru). Open: no Uzbek or Tajik text at the source; an own reviewed translation would need a labelled path in the event format.
- DONE 2026-12-31 (P535): register-clips.py adds one new clip to a registered set.
- DONE 2026-12-31: #2554 has its explanation page - HadeethEnc 5819 in ar/en/ru/uz/tj, on the operator's yes. Its Tajik hadith text names Ibn Mas'ud instead of Ibn Umar; the page does not show that field.
- DONE 2026-12-31 (P524): confirmed on a slow link. Telegram took about 10 minutes per 12-14 MB reel (30-50 KB/s); all four were posted once, in order, with no lost answer.
- Open: #2072 has no explanation page: find-hadeethenc.py finds no entry in HadeethEnc.
- Open: 18 old hadith_candidates rows had text_uzbek_latin rewritten on 2026-12-30 (P530); earlier hand edits, if any, cannot be recovered. Staging only, nothing reads it.
- Open: #6000 has no explanation page. HadeethEnc 4291 (ar/en/ru) carries Muslim's wording (الدابة, الخلائق) and more narrations, so fetch-explanation.py refuses it.
- DONE 2026-12-30 (P528): a subtitle line starts at each scene's first word (scribe-srt.py reads out/set-<n>.json).
- DONE 2026-12-30 (P529): generate-image.ps1 takes at most 4 variants.
- Open: FB AI badge. On the #6000 reels (2026-12-30) the editor opened with the switch off; turned on and saved, the badge showed within minutes. On the #2072 reels the same evening the switch opened already on and locked, and no badge 10 minutes after posting: EN 2419206662188058, RU 2208899403098942, UZ 2401560620641035, TJ 1184851630797978. Still missing: #33 EN 3446493515561514, RU 1195614360116482, TJ 1827817474941670 (1 day); 30347542934936376, 1510471184512309, 1832850131312962, 1171284012351611 (3 days). Nothing to press on a locked switch. Checked 2026-12-31: still missing on #2072 (all four) and #33 EN. On #2554 the switch opened off, was turned on and saved, and the badge showed within minutes: the badge follows our own save, not the switch Meta locks itself. Checked again 2026-12-31 evening: still missing on all 11 (#2072 x4, #33 EN/RU/TJ, the four older ids).
- DONE 2026-12-29 (P525): punctuation lost after quotes in UZ/TJ dialogue captions comes back from the matn. Published #6465 (UZ, TJ) and #5997 (UZ) captions are left as they are.
- Open: #2449 has no explanation page. HadeethEnc 5438 (ar/en/ru) reads لأخيه where sunnah.com #2449 reads لأحد and has a typo (وإلم), so fetch-explanation.py refuses it.
- DONE 2026-12-28: #6465 explanation page (HadeethEnc 66227, Arabic only; EN/RU/UZ/TJ missing at the source).
- DONE 2026-12-28 (P524): publish-run.mjs records "unknown" only from the publish click on; the Meta copyright check gets 5 min and stops with nothing shared.
- DONE 2026-12-28 (P524): /api/telegram/post waits up to 30 min for a video, and tg-post-set.py looks for a lost answer on the public channel page before it says unknown. To confirm on the next real slow publish.
- FIXED 2026-12-27 (P516): TJ and UZ subtitles now show the honorific sign.
- DONE 2026-12-28 (P522): tg-post-set.py and publish-js.py refuse a reel shorter than its narration (scripts/lib/reel_gate.py).
- Open: Bukhari #6005 has only the Arabic HadeethEnc explanation (66269); EN/RU/UZ/TJ are missing.
- FB «ИИ-контент» badge, #2569, checked 2026-12-28: shown on UZ and TJ, not on EN (reel 1510471184512309) and RU (30347542934936376) though the label is on in the editor; rechecked after the #6015 publish, still not shown.
- Open (agent #13, run 2026-12-25 failed): moral rule ruled 2026-12-27 (naming Allah and tying the action to Him is enough); cases 005/007/008 re-labelled; TJ #2733 name ruled «Умми»; Arabic matn added to all cases; book-name check in lint-content.py done (P520; `book` written for 39 rows on the operator's yes, 2027-01-01; 14 of 140 stay empty: the source page does not settle them); rerun 2026-12-28 FAIL (RUN-2026-12-28.md): #2733 title ruled not a defect (2026-12-28); nafs richness still missed in 003 H, 004 S.
- DONE 2027-01-01: hadith-verifier shows tag names in the UI language (RU, UZ in both scripts, TJ; HV commit 40bfeba). Arabic UI keeps the English tag: no reviewed Arabic list.
- **DONE 2026-11-12: R3 - the render record (P358, P407).** The two open parts closed by P407: a
  `.render.lock` per reel folder refuses a concurrent render, and the previous reel + render.json + SRT are
  copied to `prev\<time>\` before a re-render (last 5 kept). Lock refusal verified; stale takeover and the
  prev\ copy wait for the first real render. History: **PARTLY DONE 2026-11-04 (P358).** The sidecar now records
  the scenes actually drawn, SHA-256 of reel / narration / draft / SRT / nasheed,
  ffmpeg version and whether findings were accepted; a sidecar that cannot be
  written fails the run; "reel newer than 5 min" became "reel newer than this
  run's start". **Still open:** fixed output paths (a re-render replaces the
  previous reel of an unpublished set - published sets are safe since tidy-out
  moves them to out/published/), and a lock against two renders of one reel.
- **DONE 2026-11-12: R4 - paid verification evidence (P359, P408).** Operator's call: a tracked folder.
  verify-candidates' per-run reports now go to `verify-runs/` at the repo root (committed), the 18 earlier
  ones copied there; translate-candidates keeps each proposal and each review signature there too. History:
  **PARTLY DONE 2026-11-04 (P359).** verify-candidates
  writes its report after EVERY row (atomic), keeps a per-run copy in
  out/verify-runs/ that the next run cannot overwrite, and records both model ids
  and a SHA-256 of each text it was shown. **Still open:** it is still local disk
  (out/ is gitignored) - durable storage (DB table or a tracked folder) is the
  operator's call; translate-candidates' proposals are not covered.
- **Real render after P355/P356/P358, 2026-11-04 01:10.** muslim-2734 EN re-rendered
  with its recorded inputs under -NoReview: the reel came out byte-identical to the
  approved one (narration and SRT too); the draft default picked
  out/draft-muslim-2734-en.txt; the validator ran strict, 0 findings; the new
  sidecar was written. Not exercised: the interactive re-check prompt (P356 part 3).
- **R6 - Next 16.2.6 in an advisory range.** Already closed: 16.4.5 on 2026-11-03.
- **Public site Listen - stored narration (P362, 2026-11-04).** 15 rows x 4 languages (59 clips after #38)
  (55 clips) published from existing story.mp3 by scripts/publish-narration.py into the
  public Supabase bucket `narration`; Listen plays them on the deployed site. **Open:**
  the other ~61 rows (~245 clips, ~33k characters of matn plus lead-ins) need narrating
  once - paid ElevenLabs, waiting on the operator's priced "yes". Re-run
  publish-narration.py at every set close (CLAUDE.md). RAG was asked about and is not
  the tool for this - it retrieves text, it does not play audio.
  **2026-11-05 (P370): the tool is built** - `narrate-library.py`, dry run: 160 takes over
  42 rows, 37,319 characters; 57 (row, language) pairs held back by
  scripts/narration-exclusions.json until their text is fixed. Waits for the operator's
  yes on that count; then `--narrate --max-chars 38000` and `publish-narration.py --commit`.
  **2026-12-30: DONE** - 148 takes, 35,316 characters, every take compared with its text word by word (Scribe).
  Still without Listen, each waiting for its text: Muslim #28 (the editor's note on a second version is inside the
  matn), Tirmidhi #2616 (over the 1000-char limit; the route takes 1500 since P517), #2396, #4250, Ahmad #6626,
  Bukhari #5971, #6009, Nasai #3104 (triage 2026-11-04), and Bukhari #6446 in TJ only ("ghani" for "ghina").
  Bukhari #2554 gets its audio from its own reel.
- **Not a finding, worth recording:** HR IS deployed - hadith-reels.vercel.app and
  www.hadithreels.com - with SUPABASE_SERVICE_ROLE_KEY, ANTHROPIC_API_KEY and
  ADMIN_PASSWORD set. Earlier notes here said "HR is not deployed"; they were wrong.
  `/api/admin/verify` has no rate limit, so the admin password must be a long one.

---

## Reconciled 2026-11-01

Reconciled against `git log --since=2026-10-22` (60 commits) and `CHANGELOG.md`,
not from memory. Newer than the 2026-10-22 section below; where they disagree,
this one wins.

**Shipped since 2026-10-22:** #2307 (R142-R145), #3540 (R146-R149), #6570
(R150-R153), #3559 (R154-R157), #5185 (R158-R161), #1161 (R162-R165), #4811
(R166-R169), #6412 (R170-R173), #6406 (R174-R177). Patterns P289-P344.

**Closed since 2026-10-22, from the list below:**

- **Divine-pronoun casing check** - built, `423d543` (P298).
- **"No pre-commit hook, deliberately"** - superseded 2026-10-31: `.githooks/
  pre-commit` now rebuilds `PATTERN_INDEX.md` when `fix_patterns.md` is staged
  (`2c2186e`). It runs nothing else; the suite still gates at push.
- **FLUX a major version behind** - FLUX 3 (Edit) used in production for the
  first time on #4811; text-to-image stills still on `fal-ai/flux-2` (see below).
- **Kling 4.0 has no API** - it does now ($0.157/s 720p, `kling/v4/
  image-to-video`, self_upskilling 2026-10-31); not evaluated.

**Added 2026-10-31 / 2026-11-01, open:**

- **HV on Google Play (TWA) - IN PROGRESS 2026-11-11.** Play Console personal account created
  (developer name «Hadith Verifier», non-trader, US). Package `com.hadithverifier.app` built with
  Bubblewrap 1.27.0 in hadith-verifier/android/ (gitignored, keystore inside it; operator holds the
  passwords): app-release-bundle.aab + app-release-signed.apk, upload key SHA-256
  84:8F:70:6A:2E:D5:E6:B0:CF:50:4F:B8:74:13:83:11:42:46:4C:66:CD:F9:54:01:3E:83:6F:E6:BB:DC:FE:5B.
  minSdkVersion raised 21 -> 24 (androidbrowserhelper requires it); Bubblewrap's jdkPath set to
  the 8.3 short path (apksigner broke on «C:\Program Files»). WAITING ON (2026-11-26: identity VERIFIED by Google): an Android 10+ phone (arrives 2026-11-27) for the device check (the operator's LG runs Android 5); phone
  number check. THEN: create the app, upload the .aab to closed testing, take the Play App
  Signing SHA-256, publish public/.well-known/assetlinks.json with both fingerprints, 12 testers
  x 14 consecutive days, production. LATER: a paid tier (operator 2026-11-11: the API costs
  grow with use) - Play Billing via the Digital Goods API, trader status at that point.
- **Scene direction (operator 2026-11-15): every clip carries the feeling of its words** - name the feeling in the
  still and the Kling prompt (light, weather, camera), and take objects from internet references. First used on #31.
- **Bukhari #3197 - PUBLISHED 2026-12-06 (R334-R337, TG 397-404); library cb60ed97.** First set without Kling - compare views after a week. OPEN: explanation page (HadeethEnc 10104 is the long sermon version; fetch-explanation refuses the 2-word spelling variant); fold out/motion3197.py into scripts/ - DONE 2026-12-07 (scripts/motion-stills.py) and the TikTok Studio upload/cover/schedule/read-back steps into publish-js.py (P465); HV short - DONE (R338-R341).
- **Sahih al-Bukhari #2989 (Every Joint Owes Charity) - PUBLISHED 2026-12-20 (R430-R433, TG 559-566 (video + full-text reply per language), YT clhK2FMLhxk / 6fH1rw8eiM8 / fvTzuu2qsKg / IODNm3k2GEw; IG+FB posted by the agent, TikTok and FB AI labels by the operator); library 4356af77, slug bukhari-2989. ZAD Semester 2 Hadith no. 16 (Abu Hurairah; the duha clause is Muslim-only and was not added). text_uzbek_latin left empty (on command only). Remaining unused ZAD: 14 (4 and 20 skipped, disputed grade). OPEN: the TikTok videos did not reach the chat (device_stage_files timed out on 14 MB files); handed over from out/tt2989. UZ words with initial yo (yordam, yoki) are standard orthography; the operator listens.**
- **Sahih al-Bukhari #6502 (Whoever Opposes My Friend) - PUBLISHED 2026-12-20 (R426-R429, TG 551-558 (video + full-text reply per language), YT Ncj88gI9ZUA / dz1pYN0X14o / F4Qv1k3Aosc / xEjB6iBYluM; IG+FB posted by the agent, TikTok and FB AI labels by the operator); library 8a58071a, slug bukhari-6502. ZAD Semester 2 Hadith no. 1. text_uzbek_latin left empty (on command only). Remaining unused ZAD: 14, 16 (4 and 20 have disputed grades). OPEN: publish-js.py metaup<N> should wait for domcontentloaded plus the add-video button (the Reels composer does not reach load in 30 s; used temporary copies this set). UZ words with initial yo (yoqtirmaydi, yoqtirmayman) are standard orthography; the operator listens.**
- **Sahih al-Bukhari #5063 (three men and the Sunnah) - PUBLISHED 2026-12-17 (R402-R405, TG 512-519, YT 261Gjcai3tk / EMC0ES8sa4E / aeYrTOICzBU / e7haAZwZ7PM; TikTok and FB AI labels by the operator); library e6f0822e. Listen published (index 259 clips). matn gate PASS.** OPEN: Stage 3 UZ must be re-run (matn_verified_at cleared by the wording change); optional switch of derive-uzbek-latin.ts to the new Uzbek Latin letters (law of 2026-10-21) only on the operator's command; retention and first-2-seconds data needed to judge clip quality.
- **Sahih Muslim #2285 (moths and fire) - PUBLISHED 2026-12-15 (R398-R401, TG 508-511, YT f-j0XcNu7h4 / OCbrGgzu1eY / egu1KWifxYM / zykg7G3szrg; TikTok and FB AI labels by the operator); library 701115e5. Listen published (index 255 clips). matn gate PASS. Next: not chosen yet.** Comments: aka_lxve83 (RU) and qalbiozurda06 (TJ) on the Rajab HV short were already answered by the channel account (checked in TikTok Studio 2026-12-15) - nothing to post. OPEN library items:  Muslim #1048 UZ has a parenthesis inside a word; #5066 matn_verified_at empty (report-only).
- **HV short hv-five-nights - PUBLISHED 2026-12-08 (R354-R357, TG 425-431, Meta, YT zVO_Wm1NzPE / t0HYSheq7_k / c-Q1ZXl5eak / BAMKsNzcjL8).** The "five nights" report (first night of Rajab) - mawdu per al-Albani (Da'if al-Jami' 1902, 2852) and Ibn al-Qayyim (al-Manar 168) - against Bukhari #1145 / Muslim #758. Built from scripts/hv-short with per-short copies in out/ (hv5.py); generalising hv-short stays OPEN. TikTok from the phone 2026-12-08 (with the tester line). Tester line added to its YT/TG after publish (P472).
- **HV Android testers (P472): 7 of 12 opted in (Play Console app dashboard, 2026-12-31; was 6 on 12-23); 5 more needed, then 14 days.** Al-Mudarris (com.almudarris.app) also shows 7 of 12. Another agent looks for testers for both. group https://groups.google.com/g/hadithverifier-testers, opt-in https://play.google.com/apps/testing/com.hadithverifier.app; 12 testers x 14 days, then production and switch hv_android.py to the store link.
- **Bukhari #10 - PUBLISHED 2026-12-07 (R346-R349, TG 417-420); library 13321ac7.** OPEN: narrator table - Abdullah ibn Amr now h:'pair' (anhuma) like Ibn Umar and Ibn Abbas, DONE 2026-12-07; still 'anhu' and worth a look: Jabir ibn Abdullah, Nu'man ibn Bashir (fathers were Companions too) - DONE 2026-12-09: both h:'pair' (anhuma) in lib/refs.ts; scene variety - keep places/objects distinct across 5-6 hadiths (operator, soft rule) - a used-scenes list to check at the plan step. DONE 2026-12-09: scripts/used-scenes.py (+ --check, 5 tests), step in CLAUDE.md before generate-image.
- **Bukhari #1969 - PUBLISHED 2026-12-07 (R342-R345, TG 409-416); library 84ca5f07.** Second set without Kling; first with a moon (operator exception). OPEN: fold out/motion1969.py (overlay support) into scripts/ - DONE 2026-12-07 (scripts/motion-stills.py). P468 draft check DONE (make-drafts refuses --write on a mixed-script word).
- **Playwright MCP profile pinned 2026-11-22** (claude_desktop_config.json: `--user-data-dir` on the existing
  mcp-chrome-c52a602 profile, `--viewport-size 1400,900`). Sign-ins survived a Claude Desktop restart (YouTube Studio
  checked). TikTok's new upload page (tour overlay, off-screen cover Save) and Meta's Russian labels are handled in
  the session, not in a script.
- **Library refill held back:** Bukhari #6938 - translated by hand 2026-11-22 (operator approved; provenance human):
  «ألا تقولوه» is plural and means 'do you not consider' (Fath al-Bari: تظنونه; Khan: 'Don't you think that he says').
  Stage 3 -> needs_human: pass B read it as a prohibition ('do not say that') in EN/RU/TJ - the wording of #425,
  not of #6938. APPROVED 2026-11-23 by overrule (P428) and promoted (library 1dc461d8; narrator set to the English key Itban ibn Malik first, P344). Same Itban event as #6423 (R126-R129) - keep 2-3 weeks apart.
- **TikTok cover (P-check, 2026-11-19):** the cover Save is now clicked by its own bounding box and the dialog checked
  closed; every cover is also checked in the posts list after posting. The posted-cover editor on TikTok offers only
  frames of the video, so a missed cover means delete and re-post (#5090 UZ was re-posted 2026-11-18).
- **Kling 4.0 audio as a bed (2026-11-18):** every Kling 4.0 clip carries its own ambience (-21..-26 dB mean). Two
  RU tests of #5090 were made (nature only; nasheed + nature) - not published; the operator chose the nasheed version
  for this set. Their own-nasheed idea (ElevenLabs, a mawlid recording, Parviz Nazarov's studio) is not recorded in
  this repo or this project's chats; waiting for the operator to resend the recording.
- **Publishing after the app update (2026-11-18):** the Playwright browser came back signed out of Google, TikTok and
  Meta; Meta Business Suite now runs in English (Add video / Upload image / Next / Auto-generated captions on /
  Don't allow / Share / Done) and has a new optional Reel title field (left empty). File choosers are handled by
  page.waitForEvent('filechooser') inside run_code - the files go in, then the tool's modal is cancelled. In TikTok
  getByRole('button', {name:'Save'}) also matches "Save draft": use button.header-button for the cover Save.
- **Playwright after a Claude desktop update (2026-11-17):** the app moved to app-6.6395.0, and browser_file_upload now
  refuses files under the old app-5.11492.5\.playwright-mcp\upload folder (run_code setInputFiles still reads it). The
  browser also came back signed out of Google and TikTok. Move the upload staging folder to the new app root.
- **generate-scene.ps1 -Resume - FIXED 2026-11-23 (P429):** settings come from the sidecar, -Image not needed, -Prompt ignored.
- **Covers for all four languages (operator 2026-11-16): every platform, and different per language.** make-covers.py
  already builds EN and RU (`--langs en ru uz tj --scene en=... ru=...`, found 2026-11-16) - use it on every set. Meta takes an uploaded cover
  (Миниатюра), TikTok too (Upload cover), YouTube Shorts too (Upload file).
- **Uncovered-topics queue (operator 2026-11-13; chosen with the view analytics in mind - personal stakes
  with a named consequence).** #31 SHIPPED 2026-11-15, #6724 and the Hajj topic (#1521) SHIPPED 2026-11-16 -
  THE QUEUE IS DONE; the next pick goes back to the view analytics. (Hajj before: only R004 TJ and R005 RU,
  one language each; #1521 Hajj mabrur still has the UZ/TJ fix below). Check reel-tracker.md before each pick.
- **YouTube covers for UZ and TJ - BUILT 2026-11-06 (P374), in use from the next set.**
  Operator 2026-11-06: desktop Studio offers only three frames or an uploaded file; four
  identical covers read as one video in search. `make-covers.py --number <n>` - another
  scene per leg, the title in that language; EN/RU need none (burned-in subtitles).
  Uploaded through "Upload file".
- **Muslim #2734 - matn completed 2026-11-01** (operator chose it over Tirmidhi
  #2396 for the next reel; rule restated: sahih and hasan only). The row stopped
  after the food clause; the drink clause added from HadeethEnc 5798 (رواه مسلم |
  صحيح). Re-translated (Sonnet 5, RU/UZ/TJ hand-edited against the Arabic and
  HadeethEnc), A/B 4/4 pass/high on the edited text, Stage 4 by the operator,
  written with --apply. matn_verified_at left NULL - a human sets it.
- **Muslim #223 - matn completed 2026-11-02.** The row carried only the first
  clause (الطهور شطر الإيمان); the full matn from HadeethEnc 65004 (رواه مسلم |
  صحيح), the narrator's doubt -أَوْ تَمْلَأُ- kept and rendered "(or: fills)" in all
  four (both A/B models failed its omission). Then فَبَايِعٌ -> فَبَائِعٌ to match the
  collection at this number (en.tohed.com muslim/223): the P306/P319 gate stopped
  the render; the row was fixed, not the gate. matn_screened_at and
  matn_verified_at NULL - a human sets them. Reel rendered 2026-11-02.
- **Library refill 2026-11-06 - SIX ADDED to hadith_library** (operator approved: translate
  9, then "1да и 2 да"): Bukhari #6405 (tasbih 100 times, f31cd2b7), Bukhari #6114 (anger,
  5d0fd935), Muslim #105 (the tale-bearer, 2c56ebec), Muslim #2581 (the bankrupt,
  9c2f2409), Muslim #2589 (backbiting, c978f80c), Muslim #91 (pride, 8474d16e). Each:
  our translation from the Arabic, read side by side (fixes: TJ gloss in parentheses
  removed on #105, a Persian letter inside a TJ word on #6724, UZ «[бировни]» on #6114,
  RU parenthetical on #2589, TJ «Мардеро» on #91), signed, applied, Latin derived,
  audit 0/0, A/B 4/4, approved, promoted --no-tags, then tags (lib/tags.ts) and book
  (en.tohed.com page header) set per row; P319 MATCH on all six.
  - **Bukhari #6724 (suspicion) - APPROVED 2026-11-06 ("1да") and promoted (9b90e5b4), P319 MATCH.** A/B disagreed (pass A:
    «тайн» / «айбҳо» added to لا تحسسوا ولا تجسسوا); operator chose neutral wording in
    all four languages («Do not pry, do not spy»); re-run 4/4. Stage 4 is his.
  - **Deferred:** Bukhari #6323 (sayyid al-istighfar: UZ/TJ left the dua transliterated,
    EN clause order swapped, long; Shaddad ibn Aws added to NARRATORS 2026-11-08); Muslim #2691 (long,
    its last clause repeats #6405). Not chosen: Tirmidhi #1988, Muslim #2609 (same
    hadiths as #6724 and #6114) - all still at 'deduped' in hadith_candidates.
  - **Bukhari #6405 TJ corrected 2026-11-07** (operator: «кафи дарё» -> «кафи баҳр»; زبد البحر is the
    sea - in Tajik «дарё» reads as a river). Signed file, translate-candidates --library --apply
    --commit; Stage 3 dry run A/B 4/4 pass. matn_verified_at stays NULL (a human sets it). #6405
    is the next set: texts, drafts and scene plan approved 2026-11-07.
- **Dhikr / repentance sourcing, 2026-11-05 (operator sent two posts; Workflow L).**
  `out/source-queries-dhikr.txt`, three queries, one row passed:
  - **Bukhari #6307 - PUBLISHED 2026-11-05 (R198-R201, TG 212-215); library 9860e161.** «واللهِ إنِّي لَأستَغفِرُ
    اللهَ وأتوبُ إليه في اليَومِ أكثَرَ مِن سَبعينَ مَرَّةً». Translated from the Arabic,
    TJ «Ба Худо савганд» -> «Ба Аллоҳ савганд» (operator), signed, applied, Uzbek
    Latin derived; audit-library 0 high / 0 warn; A/B 4/4 pass/high; approved by the
    operator; promoted; book set from the page (كتاب الدعوات).
  - **Tirmidhi #3462 (Ibrahim's salam, the soil and plants of Paradise) - NOT
    admitted.** Dorar: «تفرّد به عبد الرحمن بن إسحاق أبو شيبة عن القاسم» (the
    same narrator stands in the chain of the post the operator sent); «له شاهد»
    noted, but no sahih/hasan grade from a primary source passed the gate.
  - **Musnad Ahmad #22079 (Muadh: no deed saves from Allah's punishment more than
    dhikr) - NOT admitted.** Dorar: «في إسناده انقطاع» and «روى أحمد منه هذه القطعة
    الأخيرة بإسناد منقطع» - the 'not even jihad' addition included.
  Do not re-query these two expecting a different result; a different narration
  of the same meaning would need its own query.
- **Repentance / forgiveness queue (operator 2026-11-02).** Recorded numbers:
  #4251 (repentance) is the YouTube #1 at 7.2K, #4248 (same chapter) the #4 at
  2.2K; the record (UZ #2654, 357K on Instagram) is a consequence hadith - the
  shape that works is personal stakes with a named consequence. Next: Muslim
  #2747 (Allah's joy at a servant's repentance, the lost camel). Queued, Dorar
  sahih, numbers to pass the P306/P319 gate before use (#2749 SHIPPED 2026-11-03, R182-R185): Bukhari #6306 (sayyid
  al-istighfar - Paradise for one who says it with certainty and dies that day;
  long), Muslim #2749 (if you did not sin, Allah would bring people who sin and
  seek forgiveness), Muslim #2766 (the killer of a hundred; long matn), Bukhari
  #6307 (seeking forgiveness more than seventy times a day). Already shipped:
  #4251, #4248, Muslim #2759, Tirmidhi #3540, Muslim #2749 (R182-R185), Bukhari #6307 (R198-R201,
  2026-11-05 - added 2026-11-13 after it was nearly re-made from this list; check reel-tracker.md, not this list). Dorar dropped «التائب من الذنب
  كمن لا ذنب له» (no primary-source sahih route). Query file:
  `out/source-queries-tawba.txt`.
- **Library rows that need translation work before a reel (found 2026-11-05, free review
  against the Arabic; page + matn gate MATCH for both):**
  - **Muslim #1510** (f9401679, a son cannot repay his father...): UZ «Фарзанд отасига
    жазо бера олмайди» and TJ «Фарзанд ба падар ҷазо дода наметавонад» use «жазо/ҷазо»,
    which reads as PUNISHMENT in Uzbek and Tajik; «لا يجزي» here means "cannot repay".
    EN/RU are right. Needs a corrected proposal + A/B (paid) + operator approval.
  - **DONE 2026-11-16 - Bukhari #1521** re-translated (EN after HadeethEnc 2758, without the bracketed
    additions; UZ «беҳаёлик ҳамда гуноҳ», TJ «суханони қабеҳ ... гуноҳ»; RU kept), A/B 4/4 pass on the proposed
    text before writing (verify-candidates --from-json), UZ Latin derived; operator approved. Was:
    (9f2f905f, Hajj mabrur): UZ/TJ leave «рафас ва фусуқ» as bare
    Arabic terms a viewer will not understand; EN is sunnah.com's text with bracketed
    additions ("(after Hajj free from all sins)", "with his wife"). Same path.
- **Scene plans: four NEW stills, one cover per language (operator 2026-11-03).**
  Reuse a registered clip for a slot only when he says so.
- **Telegram: a caption over 1024 is split, never trimmed (operator 2026-11-02).**
  #2747's four captions measured 1139-1172 with one tag; matn and Arabic are not
  cut (P184). The video goes with a short caption (title, source, verify link,
  tags: `out/caption-<n>-<lang>-tg-video.txt`) and the full caption follows as a
  reply message (4096 limit). IG / YT / TikTok take the full caption.
- **Tirmidhi #2396 - grade corrected sahih -> hasan 2026-11-01.** Tirmidhi:
  hasan gharib from this route; al-Albani hasan (Silsila Sahiha 1220); Zubair Ali
  Zai da'if; Dorar returned only criticism of the narrator Sa'd ibn Sinan (Ahmad,
  al-Bukhari, adh-Dhahabi, Ibn al-Qattan). The row is also partial (only the first
  clause). Not chosen for production while its grade is disputed.
- **Kids lane and the narrator lead-in (P337)** - undecided. The gate covers
  the adults lane only.
- **FLUX 3 text-to-image** - not evaluated for stills. FLUX 3 Edit
  (`blackforestlabs/flux-3/edit-image`) works and lives only in
  `out/edit_4811_f3.ps1`, not in `scripts/`.
- **Kling 4.0** - API open, not evaluated.
- **DONE 2026-11-12: Playwright 1.65.0.** HR pinned exact 1.65.0; build + `next start -p 3002` + CI's
  suite locally: 45 passed, 4 skipped; tsc clean. HV (1.59.1, its own browsers) unaffected. History:
  **OPEN 2026-11-08: Playwright 1.65.0 (2026-11-05)** - HR pins 1.64.1. Upgrade at a quiet moment and
  re-run the suite (1.65 changes TypeScript class-field initialisation). Node 22 everywhere, so its Node
  20 drop does not apply.
- **Unused paid clips:** `ad4811-bread`, `-bread2`, `-bread3` (bread3 is clean,
  unregistered); `b6412-health` retired (water from the jar's bottom, P343).

---

## Reconciled 2026-10-22

This file was written 2026-10-18 and then went four days without an update while
nine commits landed. Everything in this section was reconciled against `git log`
and `CHANGELOG.md`, not from memory. Where a status further down this file
disagrees with this section, this section is the newer one.

**Closed since 2026-10-18:**

| item | closed by |
|---|---|
| Muslim #2999 - internally clipped matn | `350d71b` (P268-P270) |
| Bukhari #6009 - re-translation defects | `f247a06` (P271-P272) |
| Bukhari #527 and #6857 - the last two A/B FAILs | `58a10ff` (P276) |
| Bukhari #1 restored; the pre-gate sweep | `bd4af8e` (P277-P279) |
| #1417 and the pre-gate backlog | `d9e465e` |
| Pass B moved gpt-5.6-terra -> gpt-6.1-sol | `cf19813` (P275) |
| The disagreement backlog, re-read under Sol | `4733385` (P280) |
| Sunan Abu Dawud #1488 - all four languages, R138-R141 | `4beccbe`, `19fbbaf` |

The FAIL table under Production queue is therefore spent: all four of its rows
are closed. The DISAGREE list was re-read under Sol in `4733385` and should be
read there rather than here.

**Added 2026-10-22, open:**

- **No `pre-commit` hook, and that is DELIBERATE as of 2026-10-22.**
  `core.hooksPath` is `.githooks` and it holds one file, `pre-push`. Everything
  gates at push: TypeScript, tag vocabulary, diacritics, `audit-docs.py`, 66
  Python tests, PowerShell parse. A pre-commit running that suite would tax
  every commit for a check the push already makes. Decided rather than
  inherited; revisit only if something starts slipping between commit and push.
- **`draft.txt` sync gate (P282) - BUILT 2026-10-22.**
  `scripts/check-draft-sync.py`, wired into `render-reel.ps1` Step 0 ahead of
  the `-ValidateOnly` exit. It compares the S block against the LIBRARY ROW,
  not the admin's blocks, which live in React state and never touch disk:
  writing-system check plus a letters-only comparison against `text_<lang>`.
  Verified four ways. This had cost the #1488 set a scare - correct Russian
  subtitles scored 0.291 because the draft still held the EN blocks.
- **Divine-pronoun casing check (P282)** - not built.
- **This file drifts and nothing notices.** `audit-docs.py` gained a retro gate
  on 2026-10-22; it has no equivalent for OPEN_ITEMS. The four days of drift
  were found by the operator asking - the same way its first four missing items
  were found on 2026-10-08.

**Rules settled 2026-10-22**, now carried in `reel-creation-pipeline.md` Step 17
and `reel-retro.md`:

- **Integrity against presentation.** A published reel is replaced for a wrong
  matn, translation, narrator, citation or divine attribute. Pacing, cover frame
  and subtitle styling are fixed forward. R138 (RU #1488) is live showing roughly
  2.5 of its 4 clips and was deliberately kept on that basis.
- **After `lg`, nothing reopens but an integrity defect.**
- **`agreement: incomplete` means re-run, never adjudicate** (P285).
- **Never smoke-test a render script against a published slug** (P288).

**Still open, carried unchanged:** #2307 TJ («Сабабкунандаи» for هاذم, and the
UZ fix built in `out/candidate-translations.json` and never applied); the
narrator mismatches (#6018, #1005, #2616; #31 and #1987 read and benign); 21 legacy
`matn_verified_at` stamps under P265; Bukhari
#1 Tier 1 confirmation, where the fetcher caps quotes at 125 characters so the
vocalised matn is still mirror-only; the weekly `self_upskilling.md` check, RUN
2026-10-22 and next due 2026-10-29 - Kling 4.0 is announced but has no API, so
v3/pro is still current; FLUX remains a major version behind; and HV `/api/health` returning 404 while the site root returns 200.

---

## Production queue
**MUSLIM #2588 — NEXT SET, PREPARED 2026-11-10 (nothing written to the DB, nothing paid).** Library row
`859b2de3` holds only «مَا نَقَصَتْ صَدَقَةٌ مِنْ مَالٍ» - the partial matn listed above. Full matn checked on
sunnah.com/muslim:2588 (book 45 no. 90, باب اسْتِحْبَابِ الْعَفْوِ وَالتَّوَاضُعِ): charity, forgiving -> honour,
humility -> raised. Proposed full Arabic + EN/RU/UZ/TJ in `out/proposed-2588-full-matn.json` (first clause keeps
the stored wording), set draft `out/set-2588.json`, five-scene plan with the operator's caravan/horse idea and
`align` anchors in `out/plan-2588.md`. Next on the operator's yes: sign -> apply, Latin, Stage 3, drafts.

**MUSLIM #2564 — PUBLISHED 2026-11-09 (R222-R225); kept below as the set's record.** Library row
`8eeb6788`, Abu Hurairah, sahih. `text_arabic` matches sunnah.com/muslim:2564c
(book 45, hadith 42) letter for letter; chapter باب تحريم ظلم المسلم
… confirmed there. Operator-approved library fix through sign → apply (no SQL
patch): UZ «қалб ва амалларингизга» → «қалбларингизга ва амалларингизга»
(قُلُوبِكُمْ plural), TJ «сурати шумо» → «суратҳои шумо» (صُوَرِكُمْ
plural); Uzbek Latin re-derived. **Stage 3 after the fix: 8/8 pass, A and B
high in all four languages** (run copy `out/verify-runs/candidate-verdicts-20261109T191451Z.json`).
`matn_verified_at` stays NULL (P265). Drafts: `out/set-2564.json` →
`make-drafts.py --write --force`, lint 0 fail in all four (1 warn: book-claim,
the book and chapter are the verified ones above). H cites the HadeethEnc.com
explanation (hadith 4555) by name, paraphrased, not quoted. Next: EN narration,
scene prompts and stills - each paid step on the operator's approval.

**A/B RUN OVER THE REMAINING SHIPPED-UNVERIFIED ROWS, 2026-10-26 — 1 FAIL, 8
DISAGREE, AND THE REPORT FILE IS GONE.** Stage 3 was run over 26 `hadith_library`
rows carrying `matn_verified_at IS NULL` that the 2026-10-17 sweep had not
covered — roughly 208 model calls. The report was written into `out/`, which is
gitignored, and the container it ran from is gone. **This entry is the only
surviving record of that run**, reconstructed from the session, not from a file.
Treat the list below as the run's reported output rather than as re-verified
fact; anything acted on should be re-read against the row first.

**FAIL — both passes refuse, and it has shipped:**

| row | reels | finding |
|---|---|---|
| Jami at-Tirmidhi #1956 | R003 | UZ omits `لَكَ` ("for you"). Pass A and pass B independently refuse the Uzbek. Pass B flags the same omission in EN, RU and TJ; pass A does not. |

#1956 is a Stage 4 question, not a fix to make here. The standing rule holds:
all four languages move together or none do. R003 is one of the earliest reels
on the channel, so a correction is also a decision about editing a published
post — see the PUBLISHED CAPTIONS rule set of 2026-10-17.

**DISAGREE — A and B split, human decides, never a third pass (P177):**
#527 (RU, UZ, TJ), #6009 (EN, RU, UZ), #2963 (UZ, TJ), #5027 (TJ), #2654 (RU),
#1417 (UZ), #1488 (TJ), #82 (TJ).

Note that #527 and #6009 were CLOSED on 2026-10-18 as FAIL rows and re-translated.
These disagreements are therefore about the CORRECTED text, not the text that
was fixed. Re-read them against the row before adjudicating, per the
2026-10-17 rule about aggregation hiding non-conflicts.

**What this run cost, and the lesson that was already written down.** The
2026-10-17 sweep over 34 library rows was recorded in this very section, with
its counts, and it was not looked for before the 26-row run was launched. The
rule now in `CLAUDE.md`'s pre-session check — "no paid run before searching for
an existing result" — was added the same day, after this. The second half of the
lesson is this entry's own existence: a paid run whose output lives only in
gitignored `out/` has been paid for twice the moment the container is recycled.
**Write the verdicts into the docs in the same session that produces them.**

**A/B SWEEP OF THE SHIPPED LIBRARY, 2026-10-17 — 16 ROWS NEED ADJUDICATION.**
First Stage 3 run over `hadith_library`: 34 rows, 35 verdicts, **19 pass / 4
fail / 12 disagree, 46% not clean.** Conventions audited clean first. Dry runs
only, nothing written. Full reasons: `out/ab-library-sweep-2026-10-17.txt`.
Background and the three classes of finding: P257.

**FAIL — both models agree, these are real and they have shipped:**

| row | reels | finding |
|---|---|---|
| Bukhari #527 | R034-R041 (8) | **CLOSED 2026-10-18 (58a10ff, P276).** TJ: أحب "most beloved" rendered «беҳтарин» (best); قُلْتُ dropped |
| Bukhari #6009 | R006-R009 (4) | **CLOSED 2026-10-18 (f247a06, P271-P272).** all four langs: يأكل الثرى (eating earth) as licking mud; فشكر الله له (Allah thanked him) as accepted/pleased |
| Bukhari #8 | R018-R021 (4) | **FIXED 2026-10-17.** `text_arabic` restored to the full matn (31 -> 184 chars), verified against sunnah.com/bukhari:8 and the local mirror. Re-translated, Latin re-derived, Stage 3 8/8 pass. Awaiting Stage 4 sign-off. The 16 published captions still carry the old short Arabic. |
| Bukhari #6857 | R098-R101 (4) | **CLOSED 2026-10-18 (58a10ff, P276).** أكل الربا loses its verb; قذف المحصنات loosened; singular قال rendered plural |

**DISAGREE — A and B split, human decides, never a third pass (P177):**
#1, #1417, #82, #574, #4248, #2628, #2963, #2759, #5027, #13, #1773, #1520.

**#8 DONE 2026-10-17.** Full matn restored and verified against two independent
sources that agree: sunnah.com/bukhari:8 (the row's own cited `source_url`) and
the local hadith-json mirror at idInBook=8. Re-translated from the corrected
Arabic. Three translator interpolations were removed before apply, each flagged
by a model and each absent from the Arabic: a bracketed noun in RU, an
intensifier on iqam as-salah in UZ, and 'true' deity plus 'month of' in TJ.
Stage 3 re-run: 8/8 pass, zero disagreement. `matn_verified_at` left null -
Stage 4 is the human gate.

**OPEN: the 16 published captions were NOT corrected.** R018-R021 shipped
2026-08-11 to four platforms in four languages and still carry the 31-char
Arabic and the reversed Hajj/fasting order. Decision not taken: edit them or
leave them. The short Arabic is a true partial quote, not a fabrication.

**Then re-check extent on the rest.** #8 was found by accident — the models
flagged "added content" and the truth was a short Arabic. Muslim #223, #2699 and
#2963 are the same shape and already recorded. Nothing in the pipeline checks
that a stored matn is the WHOLE hadith.

**A WORD-COUNT RATIO AGAINST THE MIRROR DOES NOT WORK — measured 2026-10-27,
recorded so nobody builds it twice.** The obvious cheap check is to divide our
stored word count by the matching mirror entry's and flag anything well under
1.00. It was built as a one-off (`out/extent_check.py`, reusing
verify-matn-source.py's loader) and run over twenty shipped rows plus four
candidates. It does not separate truncated from complete:

- A 0.60 threshold flags **18 of 20 shipped rows**, including every row the
  project has reviewed and accepted.
- **#8, the known truncation, sits at 0.42 — mid-pack**, above eleven rows that
  are fine.
- #5027 and #3895 shipped at **0.09**, the same band as rows that have never
  been questioned, because our matn is the saying and the mirror entry carries
  the isnad and often a longer narration around it.
- The highest shipped ratios are #6009 at 0.73 and #6423 at 0.72, so even a
  complete extract never approaches 1.00 and there is no baseline to measure
  against.

The ratio measures how much narrative frame the mirror has, not whether our
matn is whole. **Worked example, 2026-10-27:** Bukhari #3559 scores
0.10. Reading the mirror entry shows why — it carries the isnad, a description
of the Prophet's manner, our saying, and a SECOND unrelated saying about taking
the Qur'an from four named companions. Our stored Arabic is an exact and
complete quotation of the first saying. The ratio called a clean row defective
and would have sent someone to repair text that needs nothing. Anything built here has to compare our matn against the mirror's
MATN with the isnad stripped, and the mirror's own structure would have to be
trusted to do that. Still NOT BUILT, and now with a reason rather than an
absence.

**#1520 DONE 2026-10-17 - and it was NOT truncation.** Two defects: a wrong
diacritic (`lakunna` for `lakinna`, one vowel, a different word) and a cut matn
missing Aisha's question. They concealed each other, and all four translations
papered over the gap with a '(for women)' gloss that vanished on its own once
the matn was restored. Stage 3: 8/8 pass. See P259. OPEN: the Tajik uses «На»
for 'no' where «Не» is standard - needs a Tajik speaker, Stage 3 cannot see it.
#1520 can come OFF the DISAGREE list above.

**NEXT THREE, ranked by P259's gloss detector + ratio:** #1521 (gloss 'after
Hajj free from all sins', ratio 2.33), #1773 (the mabrur gloss again, already in
DISAGREE), #1894 (18-char Arabic, the shortest in the library). #574 carries a
gloss in all four languages but is probably benign - al-bardayn really does mean
Fajr and Asr.

**VOWEL 0 LIBRARY-WIDE, 2026-10-18 (P267).** #223 (one codepoint), #463 (two),
#82 (restored `إِنَّ` + accusative - was NOT a defect, the nominative was
correct without it, fixed so it stops flagging forever), #1151 (86 -> 363
chars; the stored line was a sentence in no narration, welding two halves
together and dropping `قال الله عز وجل`). All re-screened, all
`matn_verified_at` null.

- **#5971 is fine** - complete dialogue; ours has `النَّاسِ` where the mirror
  does not, matching the widely-published Bukhari wording. No action.
- The contiguity score did NOT predict severity. Read the rows, not the
  numbers.

**BUILT 2026-10-18 (P266):** `verify-candidates.py --from-json` closes the
verify-before-write gap (P264), and `audit-diacritics.py` now compares the
narrator against the mirror. No narrator misattribution found library-wide.

- **#31 READ 2026-11-05: benign.** en.tohed.com bukhari/31: 'Narrated Al-Ahnaf bin
  Qais: ... Abu Bakra met me ... I have heard Allah's Apostle saying' - Abu Bakra is
  the companion, al-Ahnaf the man he told. The library row is right. Four remain.
- **5 narrator mismatches need a HUMAN READING, not a fix:** #31 (Abu Bakra vs
  Al-Ahnaf bin Qais - companion vs immediate narrator, almost certainly fine),
  #1987 (READ 2026-11-11: settled - at-Tirmidhi gives Abu Dharr's route and Mahmud ibn Ghaylan
  calls it the authentic one, en.tohed.com tirmidhi/1987; the library row is right), #6018 and #2616 (both
  duplicate-number rows), #1005 (multiple chains). The mirror's narrator is
  the IMMEDIATE narrator while ours is the COMPANION - expect benign
  mismatches from that alone.
- The library path is now translate -> verify -> apply. Use `--from-json`
  BEFORE `--apply` on any shipped row.

**STAMP STANDARD SET 2026-10-17 (P265).** `matn_screened_at` = machine:
audit-diacritics EXACT against the mirror, found by verify-matn-source,
citation and narrator confirmed. `matn_verified_at` = a person who READS
ARABIC compared the matn to the cited source. Nobody on the project does, so
that column stays NULL. The five repaired rows are screened 2026-10-18,
verified NULL.

- **TODO: review the other 21 `matn_verified_at` rows** under this standard.
  #5185 was stamped verified with no screening behind it; others may be.
  Clearing them also returns them to the default batch selector (P257).
- **TODO: find an Arabic reader** for a one-off verification pass. The
  screening work makes that job much smaller.
- A second model reader passed an adversarial test (two historical known-bad
  rows from P142, unlabelled, both caught including a narrator error). Worth
  re-testing on 3-4 more known-bad rows before leaning on it routinely.

**#6009 CLOSED 2026-10-18 (`f247a06`, P271-P272).** The note below is the
2026-10-17 interim state, kept for the record. Matn correct
and untouched. The two sweep defects are fixed in all four: يأكل الثرى now
'eating the moist earth', and فشكر الله له now 'Allah thanked him' instead of
'accepted'/'was pleased' (the divine-act flattening, the serious one). But the
re-translation added new defects: ﷺ in the English, three additions in the
Russian, 'moist liver' dropped from the Uzbek, «бархоста» in the Tajik. Needs
one more pass WITH the operator on RU/UZ/TJ. matn_verified_at null. P264.

**P264 - NO VERIFY-BEFORE-WRITE FOR LIBRARY ROWS.** verify-candidates.py
--library reads the DATABASE, so a shipped row must be overwritten before it
can be Stage-3'd. Fix: a --from-json mode scoring out/candidate-translations.
json against the matn without touching the row. NOT BUILT. Until it exists,
say so before applying a re-translation to a shipped row.

**PUBLISHED CAPTIONS - RULE SET 2026-10-17.** Incomplete stays, incorrect gets
fixed. A partial quotation of a sahih hadith, correctly attributed, is not a
fabrication, and editing live posts across four platforms has its own risk. So
#8, #5185, #1894 and #1773 stay as published. #1520's four posts STAY (CLOSED 2026-11-21, operator): لَكُنَّ is not a wrong word but the
majority reading - Ibn Hajar (Fath al-Bari): «فالأكثر بضم الكاف خطاب للنسوة»; Qadi Iyad: both readings sound;
sunnah.com Riyad as-Salihin 1276 and HadeethEnc 2759 print لَكُنَّ. '(for women)' was the right sense.

**#1773 DONE 2026-10-17 - matn was CLEAN, translations were not.** Second false
positive from the gloss detector (after #1521): the parentheticals clarified a
complete matn. The translations inserted 'sins' and 'next umrah', and the
English had dropped إلى العمرة entirely. Re-translated; Uzbek and Tajik given
by the operator verbatim. Stage 3 8/8 - COMES OFF THE DISAGREE LIST. P263.

**RE-READ THE REMAINING DISAGREEMENTS BEFORE ADJUDICATING.** #1773 aggregated
to `disagree` while both models objected to the SAME insertion in DIFFERENT
columns - nothing was in dispute. A split across LANGUAGES is not a conflict
of judgement on a CLAIM, and P177 does not apply to it. Also: «следующей» in
Russian was the same addition as «навбатӣ» in Tajik and both models passed the
Russian, so check sibling columns by hand whenever one is flagged.

**OPEN - مبرور is rendered four ways:** EN 'the accepted Hajj', RU «мабрур»
transliterated, UZ «мақбул», TJ «мақбул». Russian is the odd one out.

**#1894 DONE 2026-10-17.** Stored 18 chars where the matn runs 370 - the
largest restoration so far. Tajik «бехудагӣ» for يرفث failed by both models
unanimously and was corrected; Uzbek «оғиз ҳидини» carried a case error no
model can see. Stage 3 8/8 pass, audit-library clean. A hand-edit of Claude's
typed ү (U+04AF) for ӯ (U+04EF) and was caught only by reading it back, so
`check_out_of_alphabet` now guards that class library-wide (WARN). P262.

**#5185 DONE 2026-10-17.** Stored 32 chars - the opening imperative only, rib
simile cut off - and it was STAMPED verified on 2026-09-05. Third stamped row
found holding defective content. Restored to 225 chars, re-translated, Stage 3
8/8 pass. Uzbek «васият қилинглар» corrected to «нисбатан яхши муомалада
бўлинглар» (the dative aimed the counsel at women rather than about them).
CLOSED 2026-10-29: Tajik «мешиканиаш» confirmed CORRECT by the operator, who
reads Tajik. Not a malformed contraction. It shipped in R161 and in the
published TJ caption and it stays. P261.

The uncomfortable part, kept deliberately: this item named a specific word in a
specific row, and it was still open while that row's TJ leg was written,
narrated, rendered, reviewed and published on four platforms. OPEN_ITEMS was
read and edited that same evening. Nobody was asked. See P321 - it cost nothing
here only because the answer happened to be "correct".

**CONVENTION SET 2026-10-17:** `text_arabic` holds ONE COMPLETE admonition from
the cited narration, never a clipped one. Where a narration carries two, store
the one the row is about in full and let the citation locate it. Applies to the
excerpt rows below - #2999 (contiguous 0.47), #1151 (0.58), #5971 (0.56) - each
of which needs the same judgement: complete admonition, or clipped?

**DIACRITIC AUDIT, 2026-10-17 - 3 ROWS NEED A TIER-1 SOURCE.**
`scripts/audit-diacritics.py --mirror "C:/QA/Hadith verification AI app/hadith-json"`
Over 72 rows: EXACT 32, PUNCTUATION 5, ORTHOGRAPHIC 19, VOWEL 3, LETTER 0, NOT
FOUND 13. Only VOWEL matters - same consonants, different reading, the #1520
class. The mirror is a scrape, so these say OUR reading and ITS reading differ,
not which is right:

| row | ours | mirror | what changes |
|---|---|---|---|
| #463 | antuqisa | antaqasa | passive vs active voice |
| #223 | at-tahur | at-tuhur | both attested readings |
| #82 | tarku (nom) | tarka (acc) | which noun is the predicate |

Not wired into the pre-push gate until these three are settled - `--strict`
would block every push. P260.

**verify-matn-source.py --mirror, FIRST EVER RUN, 2026-10-17.** 66 found, 3
partial, 3 missing of 72.

- MISSING, all Musnad Ahmad: #6576, #6626, #7936. The mirror README states
  Ahmad chapters 8-30 are absent from its source data, so these are most likely
  a mirror gap. #7936 is independently known bad (P244).
- PARTIAL: #1899 (0.80), #2616 (0.86), #5185 (0.67).
- EXCERPT, stored matn scattered rather than contiguous: #2999 (0.47), #1151
  (0.58), #5971 (0.56). #2999 already sits in PARTIAL EXTENT below - confirmed
  by a second method.
- #5185 is now flagged by THREE independent methods: en/ar ratio 0.53 with a
  17-char English, 0.67 partial here, and the A/B sweep. Worth doing early.

**A cheap signal exists: character count.** #8 FAILED only because its
translations enumerated what its Arabic did not. Rows with SHORTER Arabic
PASSED, because their translations are equally short - consistent and
incomplete, invisible to a faithfulness check by the same construction that
hides a split matn (P257). Shortest `text_arabic` among the 36 used rows, as a
work queue: #1894 (18 chars), #1005 (24), #1479 (28), #1 (34), #1417 (41), #574
(43), #1520 (43). #1894 is the top suspect. Note that #1, #1417, #574 and #1520
already sit in the DISAGREE list above - short Arabic may be the real cause
there rather than a translation defect.

**P258 BLAST RADIUS - NOT YET ENUMERATED.** `--apply` silently wrote nothing for
every `--library` row for as long as the flag existed (fixed 2026-10-17, P258).
Any library row re-translated through the sign/apply route in that window kept
its old text while the script reported success. Some of the 12 DISAGREE rows
above may be that rather than translation defects. Needs: list the library rows
whose matn was corrected after promotion and compare their translations against
the current Arabic.

**Do NOT re-run disagreements hoping for a cleaner roll.** The models are
non-deterministic (#1903 RU moved pass/pass -> A=pass/B=fail on unchanged text).
Disagreement is the output.


**LIBRARY ROWS THAT CANNOT BE PRODUCED AS THEY STAND — found 2026-10-15** while
picking a hadith for the day's reel. Five rows in one morning, out of 38 unused.

**`Musnad Ahmad #7936` — DO NOT PRODUCE.** Wrong on four counts, verified against
two independent Dorar entries:

| field | library | Dorar |
|---|---|---|
| narrator | Abu Hurairah | سخبرة الأزدي (Sakhbarah al-Azdi) |
| grade | **hasan** | al-Mundhiri: لا يتطرق إليه احتمال التحسين — cannot be raised to hasan |
| matn | ends at وظلم فعفا | continues: ثم سكت → they ask → أولئك لهم الأمن وهم مهتدون |
| wording | فعفا | فغفر |

The grade is the serious one. All four translations also invent a main clause —
“Blessed is he” / «Блажен тот» / «Бахтлидир» / «Хушбахт аст» — because the stored
Arabic is a مَن conditional with its apodosis cut off. There is no طوبى in it. See
P244: the fabrication is what made the truncation invisible.

**PARTIAL EXTENT — need a Workflow L re-pull before production:**

- `Sahih Muslim #223` — RESOLVED 2026-11-02 (full matn restored, see above). Was: carried only الطهور شطر الإيمان. The hadith continues
  through praise filling the scale, prayer as light, charity as proof, patience
  as brightness, the Qur'an as evidence for or against you. Yesterday's ZAD
  cross-check flagged #13 and #19 for partial extent and MISSED this one,
  because ZAD's own entry was equally abbreviated.
- `Sahih Muslim #2699` — only the seeking-knowledge clause.

**ONE HADITH STORED AS TWO ROWS UNDER ONE NUMBER:**

- `Jami at-Tirmidhi #2616` — one row “head of the matter is Islam… pillar is
  prayer… summit is jihad” graded *hasan*, another “charity extinguishes sin as
  water extinguishes fire” graded *sahih*. Both are clauses of the same hadith,
  with DIFFERENT grades. `verify-matn-source.py`'s own docstring cites this
  reference.
- `Sahih al-Bukhari #1469` — “no gift better than patience” (ar 61) and
  “whoever tries to be patient” (ar 36), both Abu Said al-Khudri, both sahih.

Duplicate numbers break the tracker's duplicate-check index, which keys on
hadith number. The library deserves an extent-and-attribution audit rather than
catching these one at a time; `verify-matn-source.py` already covers the
attribution half but needs a `--mirror`.

**Library rows corrected 2026-10-15** (all read back after the UPDATE —
“Success. No rows returned” says nothing about rows touched):

- `#6570.text_english` — “O Abu Hurayrah” → “O Abu Hurairah”, matching its own
  narrator field and the 49 uses across the repo. NOTE: the EN reel was rendered
  BEFORE this, so its caption still reads Hurayrah while its narration and burned
  subtitles read Hurairah. Rebuild the EN caption before #6570 publishes.
- `#13.text_russian` — added «истинно» so all four languages carry the
  completeness qualifier (EN “truly”, UZ ғақиқий, TJ ҳақиқӣ already had it).
- `#13.text_uzbek_cyrillic` and `text_uzbek_latin` — «ўз учун» → «ўзи учун»,
  operator-caught at review.


**ZAD Semester-2 Hadith — cross-checked against the library 2026-10-14.**
Source: `ZAD_Semester2_Hadith_UZ_Cyrillic_Corrected.pdf` (project docs). Text
extracts cleanly; the four scanned CourseBook PDFs do not, which is what parked
this before. 21 hadiths. The book cites COLLECTION ONLY — «Бухорий ривояти»,
«Бухорий ва Муслим ривояти» — never a number, and carries no Arabic. It is a
POINTER, not a source: anything produced from it goes through Workflow L so
Dorar supplies the number and the matn.

ALREADY OURS (4 of 21):

| ZAD | Opening | Narrator | Library row | Status |
|---|---|---|---|---|
| 13 | Аллоҳ гаплашади / ярим хурмо | Adiy ibn Hatim | Bukhari #1417 | shipped (kids, R014–R017) |
| 15 | Покланиш иймоннинг ярмидир | Abu Malik al-Ash'ari | Muslim #223 | in library, UNUSED |
| 19 | Мўминдан машаққатни кетказса | Abu Hurairah | Muslim #2699 | in library, UNUSED |
| 21 | Инсон вафот этганда | Abu Hurairah | Muslim #1631 | shipped (R114–R117) |

THREE CAVEATS, and they matter more than the counts:

1. **#13 and #19 are PARTIAL matches.** Our Bukhari #1417 carries only “protect
   yourself from the Fire, even with half a date”; ZAD has the fuller hadith
   opening with Allah speaking to each person without an interpreter. Our Muslim
   #2699 carries only the seeking-knowledge clause; ZAD has the whole hadith —
   relieving distress, easing a debtor, concealing a fault. If either is
   produced, RE-PULL the matn at full extent first.
2. **ZAD #18 is NOT Bukhari #5984**, though both concern kinship ties. Ours is
   Jubayr ibn Mut'im, “one who severs ties will not enter Paradise”; ZAD’s is
   Anas, “whoever wants his provision expanded, let him join them.” Different
   narrator, inverse framing. The false match P235’s side-by-side read exists
   to catch.
3. **Every number above came from matching narrator + wording against our own
   library**, not from the book. None of them is a citation the book made.

NOT IN THE LIBRARY — 17 sourcing candidates, in book order:

1 wilayah qudsi (Abu Hurairah, Bukhari) · 2 moderation in worship (Anas, B+M) ·
3 the moths and the fire (Jabir, Muslim) · 4 holding embers (Anas, Tirmidhi) ·
5 “I will do no more than this” (Jabir, Muslim) · 6 five prayers expiate (Abu
Hurairah, Muslim) · 7 «Эй ёшлар жамоаси» (Ibn Mas'ud, B+M) · 8 “this world is
sweet and green” (Abu Sa'id, Muslim) · 9 «ғариб ёки йўловчидек» (Ibn Umar,
Bukhari) · 10 Paradise ringed with hardship (Anas, B+M) · 11 “he has succeeded
who became Muslim” (Abdullah ibn Amr, Muslim) · 12 “whom Allah wishes good”
(Mu'awiya, B+M) · 14 every tasbih is charity (Abu Dharr, Muslim) · 16 the 360
joints (Abu Hurairah, B+M) · 17 “leave what makes you doubt” (Hasan ibn Ali,
Tirmidhi) · 18 kinship and provision (Anas, B+M) · 20 “be indifferent to the
world” (Sahl ibn Sa'd, Ahmad + Ibn Majah)

Themes worth noting against the tracker’s gap list: #17 (doubt/wara‘) and #20
(zuhd) are both uncovered, and #2 and #10 bear on the Akhlaq gap. None is a
duplicate of anything shipped.

**TRACKER ROW NUMBERS — SETTLED 2026-10-27. #6570 TAKES R150–R153.** This note
previously reserved R134–R137, then corrected itself to R138–R141. Both were
stale by the time anyone read them. The frontier is **R149** (#3540 TJ, posted
2026-10-24), the tracker appends on post, so the four #6570 rows are
**R150 EN, R151 RU, R152 UZ, R153 TJ**. Verified against the tracker rather
than carried from this note — which is the lesson: a reserved row number goes
stale the moment another set posts, so reserve nothing and read the frontier.

**#6570 PRODUCED 2026-10-14, all four languages. The hold expired 2026-10-27.**
Publishing waited on the 2-3 week Tawheed-arc spacing from #6423 (posted
2026-10-13). What was actually posted, and when, is recorded in the tracker on
posting — never here, and never ahead of it.

| Row | Lang | Duration | Size | Nasheed | Scenes |
|---|---|---|---|---|---|
| R150 | EN | 44.8s | 10.0 MB | aswati-Peaceful-Contemplation | lamp, ink, plain, kalima, garden |
| R151 | RU | 47.0s | 10.5 MB | **aswati-Victory-March** (re-rendered 2026-10-27) | lamp, ink, plain, kalima, garden |
| R152 | UZ | 53.2s | 13.5 MB | aswati-Heartfelt-Gratitude | lamp, ink, plain, **b6423-plain**, kalima, garden |
| R153 | TJ | 43.7s | 9.9 MB | vocal-nasheed-05 | lamp, ink, plain, kalima, garden |

Subtitles EN/RU only (P078). Scene order is NOT the order the clips were
generated in: the kalima was moved from third to fourth after the first EN
render put the green sheet on screen one beat BEFORE the words — see P238's
neighbour note and the EN frame check. UZ carries a sixth clip for P240.

**RU WAS RE-RENDERED, AND THE RIGHTS GATE IS WHY.** The leg shipped from the
render of 2026-10-14 on `aswati-Steady-Motivation.mp3` — the bed YouTube
Content ID claimed GLOBALLY on #3540 EN ("The Motion Wave", Abdullaerh Dee,
owner Jungle Entertainment Ventures). `audit-assets.py --check` blocks it, which
is the first real case the rights field and its single gate have caught since
they were built on 2026-10-25. Had the gate not existed, the second blocked
video of the month would have been uploaded.

Re-rendered on `aswati-Victory-March.mp3`, chosen by `pick-nasheed.py`: 1 use
overall, never in RU, and R147 (#3540 RU) was `vocal-nasheed-04`, so the
no-two-consecutive-in-one-language rule holds. 220s long, so it cannot loop
under a 47s reel — the script's third choice, `aswati-Morning-Serenity`, is
46.3s and would have looped by one second, which is why bed duration is
measured and not assumed. P211 matched the narration fingerprint and kept the
SRT, so the picture, the narration and the burned subtitles are byte-identical
and only the music moved. The rejected render is kept on disk as
`adults-ru-bukhari-6570-reel.rejected-steadymotivation.mp4`.

**The subtitle validator was SKIPPED on that re-render, deliberately.** It
compares the SRT against `draft.txt`'s S and M blocks, and those blocks are
precisely what was lost (below). Reconstructing them from the SRT in order to
feed them back would have compared the SRT against itself and proved nothing.
The render printed its own `[skip]` notice. Nothing was left unvalidated that
had not already been reviewed at the original render on 2026-10-14.

**THE GENERATED TEXT WAS RECOVERED, NOT RE-GENERATED (P246, P305).**
`draft.txt` had been overwritten by #13's generation the next day, so on publish
day the title and moral survived only as audio for UZ and TJ, and only inside
the burned subtitles for EN and RU. Re-generating was not an option on this reel
in particular: P245 re-attributed the moral in 7 of 8 generations and this is
rule 25's own test case (P239).

| block | EN | RU | UZ | TJ |
|---|---|---|---|---|
| matn (S) | database | database | database | database |
| moral (M) | `narration.srt` | `narration.srt` | Whisper over `moral.mp3` | Whisper over `moral.mp3` |
| title (C) | written fresh | written fresh | written fresh | written fresh |

UZ and TJ were transcribed with the project's own Whisper invocation from Step 5
of `render-reel.ps1` — `--model small`, `--language uz` and `tg` — then checked
against the audio duration: 13.92s of 13.95s for UZ, 10.84s of 10.92s for TJ,
so neither transcript was truncated. **The Uzbek moral is genuinely shorter than
the other three** and quotes the kalima where EN, RU and TJ say "the words of
tawheed"; that is what the audio says, not a transcription loss. ﷺ was restored
in all four morals — `cleanForTTS()` expands it before narration, so both the
SRT and the transcript carry the spoken words.

**The title had to be written fresh, and that is safe.** `draft.txt`'s C block
is the TITLE, not a closing line, and only S and M reach TTS, so no recording of
it exists in the repo, the audio, the transcript or chat history. It was never
published, so there is no artefact to stay consistent with. Written under the
generator's own rule from `app/api/generate-reel/route.ts`: at most 8 words,
drawn from the matn, naming no benefit and promising no outcome.

**The four captions were built by script, not by hand.**
`npx tsx scripts/build-caption.ts --blocks out/caption-6570.json` wrote
`out/caption-6570-{en,ru,uz,tj}.txt` — 1020 / 1019 / 982 / 981 characters, all
inside Telegram's 1024, each read back after writing. The `Hurayrah` /
`Hurairah` mismatch that this section used to list as a pre-publish task
(`text_english` was normalised after the EN reel rendered, P241) resolved
itself: the row now reads `Hurairah` and the caption is built from the row.

**EN's tag line fits only one topic hashtag** at 1020 of 1024, while RU, UZ and
TJ keep four or five. `fitTagLine` drops the English hashtags first for the
Cyrillic languages and the topic tags first for English, so the asymmetry is the
algorithm and not a defect. Instagram allows 2200 and YouTube far more, but TG
and IG share one caption by the operator's rule, so the Telegram budget governs
both. Open, unprioritised: a per-platform tag budget would recover four
hashtags on EN.

**The Uzbek kalima was checked and is correct as stored.**
`text_uzbek_cyrillic` reads «Ла илаҳа иллаллоҳ», which reads as a slip against
«илоҳ». It is not: the project's own corrected ZAD Aqeedah course material uses
«Ла илаҳа иллаллоҳ» throughout, transliterating the Arabic *ilāha*, while
«илоҳ» is the separate Uzbek noun the same book uses in «Аллоҳдан ўзга ҳақ илоҳ
йўқ». The same book also carries this very hadith, with «чин қалбидан» where we
have «ўз ичидан» — the self-versus-heart question settled on 2026-10-13 in
favour of «себя», which stands. Recorded because the suspicion would otherwise
come back a third time.

**`matn_verified_at` is set on both #6423 and #6570**, by the operator on
2026-10-15 (2026-10-16 00:54 UTC), read back after the UPDATE rather than
trusting "Success. No rows returned". The UPDATE carried
`AND matn_verified_at IS NULL` so it could not overwrite an existing date. P151
holds: the field means a HUMAN read the row against the source, so setting it is
an assertion only the operator can make.

**Nasheed spacing across the arc — RESOLVED 2026-10-15, still true after the RU
re-render.** Posted order per language runs #6423 → #13 → #6570. EN was
re-rendered 2026-10-15 17:54 onto `aswati-Peaceful-Contemplation` (was
`vocal-nasheed-06`, the same bed as #13 EN at R130) and UZ 2026-10-15 18:23 onto
`aswati-Heartfelt-Gratitude` (was `aswati-Focused-Determination`, the same bed
as #13 UZ at R132). TJ needed no change. Beds are read from the four P201
`*-render.json` sidecars, never from the session log — the chat had RU and TJ
transposed for several turns and the sidecars are what caught it.
**Rule 25's verdict is in — see P239.** It lost 3-of-4. The fifteen-rule
rewrite in `docs/proposed-rules-positive-form.md` stays on hold; what goes in
next is one rule naming the MOVE (affirmation rendered as contrast), tested
alone on the next set.


**#6570 re-verified 2026-10-14 — back to `verified`, no action outstanding.**
The Tajik kalima spacing fix dropped the row to `translated` (correct: the text
changed, so the Stage 3 verdict no longer described it). Re-run on the corrected
text: EN, RU, UZ, TJ all pass BOTH passes, 0 disagreements. UZ pass A came back
medium confidence, the only soft reading in the set. The fix was orthographic and
no verdict moved — which was the expectation, and is now measured rather than
assumed. Ready for production: green kalima frame, 2–3 weeks after #6423.

**Operator decision 2026-10-13 — the Tawheed series gets a colour arc.**
#6423's kalima scene is warm parchment under raking dawn light. For **#6570,
the second reel, the kalima frame is GREEN** — operator's call, made while
reviewing #6423's scenes. Green carries the garden association, which suits
#6570 (intercession) better than it would #6423 (the Fire forbidden). The
composite itself is now scripted: `scripts/composite-matn.py`, so only the
FLUX page prompt changes — ask for a green-toned ground rather than recolouring
the ink.

**EMPTY as of 2026-10-13. All three items shipped; the entries below replaced
what had been sitting here marked IN PROGRESS.**

| Hadith | Reels | Shipped | Theme filled |
|---|---|---|---|
| Sahih Muslim #1631 | R114–R117 | 2026-10-09 | Death / Afterlife |
| Jami at-Tirmidhi #3895 | R118–R121 | 2026-10-10 | Family / Marriage |
| Sahih al-Bukhari #5027 | R122–R125 | 2026-10-12 | Quran / Tilawah |
| Sahih al-Bukhari #6423 | R126–R129 | 2026-10-13 | Tawheed / Sincerity |

**Next pick is undecided.** What the tracker's gap list actually leaves
(2026-10-13):

- **Akhlaq / anger — ZERO reels.** The only remaining theme at zero. The
  obvious matn is «لا تغضب» (Bukhari #6116); it is not in the library yet, so it
  needs Workflow L first.
- **Zakat proper — partial.** #1417 is from Kitab az-Zakat but framed as
  sadaqah, so zakat as an obligation is still uncovered.
- **Arabic lane — ZERO reels.** A language gap, not a theme gap: no new hadith
  needed, only an AR leg on a set already made.
- **Tawheed — 8 reels (R010–R013 intentions; R126–R129 Bukhari #6423, shipped 2026-10-13).** FIRST of the arc is done; #6570 is next, 2–3 weeks out, with the GREEN kalima frame, then #3435. The four candidates verified 2026-10-12
  land here: Bukhari #6423, #6570, #6446 and Muslim #2999. They are
  `status='verified'` in hadith_candidates, which is ELIGIBLE, not promoted —
  Stage 4 and promotion to hadith_library come before any of them can be
  produced, and the operator asked for 2–3 weeks between them.

Still deferred, unchanged: #1469 and #2616 each carry the two-row collision, so
picking either means first deciding which clause. #1903 sits close to #2654's
subject (false speech) — look at it deliberately rather than by surprise.

---
## Blocks content — do not ship past these
**Two PUBLISHED rows cite a number their matn does not sit at — recorded, not
acted on, 2026-10-29.** The operator's decision was to fix only what is
unpublished; this is here so the finding is not lost rather than as a task.

- **Sunan an-Nasai #3104** (R070–R073, kids lane, four languages). The stored
  matn sits whole at **#3106**. The text is authentic and the narrator,
  Mu'awiyah ibn Jahimah, matches; the citation is two numbers off. This row has
  a history: P142 found it storing a munkar wording and it was corrected then,
  which fixed the text and left the number.
- **Sunan an-Nasai #463** (R066–R069, adults lane, four languages). The matn is
  present somewhere in an-Nasai per the mirror but not at 463. **Its real
  reference WAS established 2026-10-30: #467, offset +4** (P328). Found by
  searching the stored matn through tohed's Arabic keyword index and verifying
  the candidate with the gate's own containment test. 4% contiguous overlap
  with the cited page — the weakest of the thirteen, and consistent with the
  number simply being wrong rather than the text varying.

All three are the #3559 shape — real text, wrong citation — at lower severity,
since none resolves to a *different* hadith. Twelve published reels between
them. **The step this item said had to come first is done:** #463 → #467 and
#3104 → #3106 are both established, so reopening is now a decision about
published reels rather than an investigation. The mirror still cannot give
these numbers (P306, P311) — the matn can.

**Seven library rows match their cited page only partially — needs a reader of
Arabic, 2026-10-29.** Found by the first full sweep of
`scripts/verify-matn-number.py`. In all six where the difference falls inside
the matn rather than at its edges, the page has words our row does NOT have —
every difference is an omission on our side, not a substitution. Nothing
contradicts the source.

**Measured 2026-10-30 (P328): the number is RIGHT on all of these; only the
wording differs.** The reading above was done by eye; these are the numbers
behind it. `cover` is the longest contiguous run the stored matn shares with
the page it cites, over the matn's length:

    Sahih al-Bukhari #6009   92.7%        Sahih Muslim #2699       70.5%
    Musnad Ahmad     #6626   87.9%        Sunan Abu Dawud #3641    65.9%
    Sunan Ibn Majah  #4248   80.9%        Sahih al-Bukhari #527    64.8%
    Jami at-Tirmidhi #2307   79.2%        Sunan Abu Dawud #1488    63.8%
    Sahih al-Bukhari #5971   71.9%

The threshold is not invented. The three rows whose numbers were PROVEN wrong
score 4.1% (#463), 16.7% (#3104) and 37.0% (#6871), and #7936 scores 7.7%.
There is a clean gap between 37% and 64% with nothing in it, so cover separates
*wrong reference* from *same hadith, different wording* without a judgement
call. **What still wants an Arabic reader is the wording question** — is an
omitted `يعني` or `ليلة البدر` acceptable in a published matn — not the
reference question, which is now answered. Those two had been bundled as one
blocked item.

| row | missing from ours | note |
|---|---|---|
| Jami at-Tirmidhi #2307 | `يعني` | a transmitter's gloss, routinely dropped |
| Sahih al-Bukhari #527 | one `ثم` | connective |
| Sahih al-Bukhari #5971 | two `ثم` | the mother-three-times hadith; the repetition carries the meaning |
| Sahih Muslim #2699 | `به` | particle |
| Sunan Abu Dawud #1488 | a fragment | probably an artefact of character-level diffing |
| Sunan Abu Dawud #3641 | `ليلة البدر` | "the night of the full moon" — a real clause, trimmed |

Worth an Arabic reader's eye: **#5971** and **#3641**. The rest are almost
certainly edition or quotation-boundary variance. `out/matn-diff-for-review.txt`
holds the Arabic fragments in a form that can be shown to someone who reads it.

**CLOSED 2026-10-30: #6570 is machine-verified and passes the gate.** This
item read *"#6570 cannot be machine-verified at all"* because its `source_url`
was a Dorar SEARCH QUERY rather than a hadith page. That was a claim about the
CITATION, not about the row: the stored matn (171 normalised chars) sits
contiguously on `tohed/bukhari/6570`, so the NUMBER was right all along and
only the citation was unusable. `source_url` is now
`https://sunnah.com/bukhari:6570` and `verify-matn-number.py --number 6570
--gate` exits 0. No valid provenance was rewritten - a search query was never
a citation. It shipped as R150–R153. (P322 addendum, P327 addendum.)

**CLOSED 2026-10-30, same day: #6871 was #6675 all along — CORRECTED.** The
item above opened hours earlier saying the number needed finding *"by matn,
not by number"*, and that is exactly what found it. Searching the stored matn
«الكبائر: الإشراك بالله، وعقوق الوالدين، وقتل النفس، واليمين الغموس» through
tohed's Arabic keyword index returned **exactly one** Bukhari reference holding
it as a contiguous run, out of 24 candidates surfaced by 15 phrase windows:
**#6675**, offset **−196** — the P306 mirror-offset band (#3559 was ~162).

Corroborated by the source's own arrangement: the hadith's fourth item is
*al-yamin al-ghamus*, the false oath, and #6675 sits in Kitab al-Ayman
wan-Nudhur, **The Book of Oaths and Vows**. The page also names the row's
narrator, Abdullah ibn Amr.

The row was UNPUBLISHED (no R-row in the tracker), so the standing rule —
fix only what is unpublished — permitted the correction. `hadith_number`
6871 → 6675, `source_url` → `https://sunnah.com/bukhari:6675`, `book` →
*The Book of Oaths and Vows*. The gate passes. **`book` is now filled on all
72 rows.** The tracker's duplicate-check row and the pointer item below were
renumbered in the same commit, so no live instruction names a number the
library no longer has.

**OPEN 2026-10-30: Musnad Ahmad #7936's number is wrong and its real
reference is NOT established.** Its matn
«من أعطي فشكر وابتلي فصبر وظلم فاستغفر وظلم فعفا» covers only **7.7%** of the
page it cites — the band the three proven wrong-number rows sit in (4.1%,
16.7%, 37.0%), while the nine variance rows sit at 63.8–92.7%. So it is not
at #7936. But 15 phrase windows and **69** fetched candidate pages across
musnad-ahmad did not surface a reference that holds it. UNPUBLISHED (no
tracker line), `screened=Y verified=n`. Two possibilities and the evidence
does not separate them: tohed's Musnad Ahmad index does not cover it, or the
stored wording is not any single narration. Given HARD RULE 1, this row
should be **re-sourced from scratch** rather than renumbered — and it must
not be produced until it is.

**No gate compares a library row's Arabic to its own cited source — P306,
found 2026-10-28.**

Bukhari #3559 shipped two reels whose matn was authentic Bukhari from the right
narrator but belonged to reference 3759, 3760, because the number had been
resolved through the local mirror's `id` — which runs 162 behind
sunnah.com's reference numbering in that region. Citation, narrator, grade,
authority tier and `source_url` all looked correct, and the text was real, so
nothing downstream could fire. `matn_screened_at` had been set on 2026-09-05;
nothing had ever fetched `source_url` and compared the Arabic to it. The gate
below is the only check that distinguishes 3559 from 3759.

The gate is small: fetch the Arabic from the row's own `source_url`, normalise
diacritics and `ـ` elongation, compare to `text_arabic`, report disagreements
rather than patching them. Run it over all 71 rows before the next set — this
row was wrong in the library for roughly five months and nothing in the pipeline
could see it.

Until it exists, `matn_screened_at` records that a row was looked at, which is
much weaker than it reads, and a row whose Arabic has never been compared to its
source is unverified whatever its timestamps say.

**`stt-validate` cannot see the expanded honorific — P308, found 2026-10-28.**

The draft holds the glyph `ﷺ`; the TTS route expands it to spoken words; Whisper
transcribes the expansion. So the longest span in every reel's subtitles has
nothing in the draft to be compared against, and a mangled honorific scores
1.000 with zero findings. «доблагословит» — «да благословит» collapsed into one
non-word — reached the #3559 Russian subtitles and was caught by reading, as
«Аллахам» and «Их Адис» were before it.

Fix: expand the same honorifics the TTS route expands, per language, from the
same mapping, before comparing. Until then a similarity of 1.000 on a file
containing a spoken honorific means "the comparable part matched", and honorific
spans need an eye on them.

**#1903 العمل به — the RU matn is LOOSER than the EN, found 2026-10-16 while
producing the RU leg. NOT a blocker; decide from a source at the set boundary.**

The matn is من لم يدع قول الزور والعمل به. `qawl az-zur` is speech ONLY. The
second clause is `al-'amal` (action) bound by `bihi`, a resumptive pronoun
pointing back at qawl az-zur — so the hadith names false speech AND ACTING UPON
IT, one thing plus its execution, not two independent sins.

| column | stored text | pronoun |
|---|---|---|
| `text_english` | "false speech and acting upon it" | preserved |
| `text_russian` | «лживые слова и поступки» | LOST |

Read plainly the Russian is two coordinated adjectival nouns — false words and
[false] deeds — a broader claim than the Arabic makes. Same hadith, same library,
two extents. P220's class: translation fidelity has no automated reader, and no
gate could see this. UZ and TJ not yet checked on the same clause; check them
when those legs are produced.

**Why it was NOT fixed on the spot:** it is imprecise rather than false, so it
fails nothing the way the RU moral's «нужно Аллаху» did; the precision IS
carried, in the H block («поступки по ней»), which is where P111 rule 18 says
scholarship belongs while the matn stays as the source quotes it; and the honest
fix is a sourcing task (Dorar + Fath al-Bari on العمل به, whether it means acting
on the falsehood specifically or on sin generally), not a wording choice. Stage 3
re-verification is blocked on the OpenAI billing regardless. #3435's clause was
rewritten by three successive sessions, twice in OPPOSITE directions, each time
decided late at night without a source — that is the trap this note exists to
avoid.

If it is reopened, it is reopened from a source, and all four languages move
together or none do.


**#3435 على ما كان من العمل — REOPENED FROM A SOURCE AND RESOLVED 2026-11-27 (operator approved 18:26).**
HadeethEnc 3417 (Tier 1, "[صحيح البخاري - 3435]") gives the clause in all four of our
languages, and all four read it one way: EN "regardless of the deeds which he has done",
RU «независимо от того, какими были его дела», UZ «амали қандай бўлмасин», TJ «бо ҳар амале,
ки дошта бошад»; its sharh: Paradise even if deficient in obedience and with sins. Our four
were replaced by those clauses verbatim, together, as the note below required. The Arabic is
HadeethEnc's fully vowelled text (same letters; diacritics audit ORTHOGRAPHIC only - لاَ/لَا,
اللَّهُ/اللهُ). Main text only: Ubadah's "eight gates" addition (in Bukhari 3435 itself via Junada,
and Muslim 28) is left out, as HadeethEnc and Riyad as-Salihin 412 quote it. Promoted to the
library 2026-11-27 (29685204), source_url https://sunnah.com/bukhari:3435 (P319 MATCH),
Stage 3 8/8 pass (verify-runs/candidate-verdicts-20261127T232704Z.json). The note below is
history.

**#3435 على ما كان من العمل — DECIDED 2026-10-12. Wording stands; the row
stays `needs_human` on this clause, permanently, and that is the correct
resting state, not an unfinished task.** All four languages now render it
without resolving it (EN “with the deeds he had done”, RU «с теми деяниями,
что у него были», UZ «қилган амали билан», TJ «бо он амале ки дошт»). Three
reasons to leave it there:
  1. The EN is almost verbatim the published USC-MSA rendering on Sunnah.com,
     and pass A fails it. A model rejecting the published translation of
     Bukhari is a limit of the model, not a defect in the text.
  2. The two passes reject the wording for MUTUALLY EXCLUSIVE reasons (A:
     “regardless of”; B: “according to”) — see P225. No wording satisfies
     both, because the ambiguity is in the Arabic, not in our Russian.
  3. P224: the commentators preserve على rather than resolve it. Matching them
     is the faithful choice even though it cannot score a clean pass.
Do NOT 'fix' this clause again. Three sessions have now rewritten it — twice
in opposite directions — and each rewrite was an interpretive choice wearing
a correctness costume. If it is reopened, it is reopened from a source.

**P220's central claim was contested by Stage 3 — SOURCED 2026-10-12, see
P224. P220 was wrong and is amended.** Neither wording is the matn: the
published English (Sunnah.com / USC-MSA) reads “with the deeds which he had
done even if those deeds were few”, and al-Sabt's sharh glosses the clause by
restating it almost verbatim, adding only that he may be punished first and
enter Paradise after — which rules out “regardless” as unconditional. على is
economical and the commentators keep it so. «амалига қараб» resolves it one
way and «қатъи назар» the other; a faithful rendering resolves it neither way.
DECISION NEEDED: one neutral wording per language (“upon / with whatever deeds
he had”), applied via sign → apply and re-verified. EN and RU carry the same
resolved reading and change with it.

**«ҳақ» on #3435 — RESOLVED 2026-10-13, AND IT WAS THE TAJIK, NOT THE UZBEK.**
The Uzbek was already clean («Аллоҳдан бошқа илоҳ йўқлигига», matching
`2002-hadis.pdf` #39). The interpolation was sitting in the TAJIK — «ҳеҷ
маъбуде ба ҳақ нест ҷуз Аллоҳ» — the language nobody had checked, and it
would have shipped. Dropped via sign → apply; see P234 for what else that
apply did. Original note, kept for the reasoning:
 Both
Stage 3 passes flagged “true god” as a word not in لا إله إلا الله. The
project's own published Uzbek source settles the convention: `2002-hadis.pdf`
#39 renders the kalima «Ла илоҳа иллаллоҳ» (Аллоҳдан бошқа илоҳ йўқ) — no
«ҳақ». Classical grammar does supply بحق as the elided predicate, so the gloss
is orthodox rather than invented, but it is an interpolation and the house
reference omits it. Same book, #1052, renders sincere testimony as
«сидқидилдан» — the idiomatic one-word “sincerely”, which is also the cleanest
answer to the نفسه / “heart” question on #6570 UZ.

**The نفسه / "heart" worry on #6570 does not apply — checked 2026-10-13.** All
four stored renderings already say SELF, not heart: EN "sincerely from his own
self", RU «искренне, от самого себя», UZ «ихлос билан, ўз ичидан», TJ «холис аз
ҷониби худи ӯ» — which is what pass A asked for. «сидқидилдан» would move the
Uzbek TOWARD a heart word (сидқи + дил). Leave all four. What drifted to "heart"
on 2026-10-13 was the GENERATED Tajik moral for #6423, not a stored matn — a
generation problem, addressed by rule 25 (P233).

**ORIGINAL ITEM, superseded above:** P220 recorded «қилган амалига қараб» (“according to his deeds”)
on Bukhari #3435 as a ruling inversion, and this session corrected it to
«қандай бўлишидан қатъи назар» (“regardless of his deeds”). Pass B now says the
opposite in two languages: على ما كان من العمل means “according to / with
regard to what he had of deeds”, NOT “irrespective of”. Pass A does not flag it.
The Arabic على carries both readings and the classical commentary splits: one
line reads “whatever his deeds, even if deficient”, the other “he enters at the
rank his deeds earned”. So P220 asserted one reading as settled fact when it is
not, and graded the translator for it. RESOLVE FROM A SOURCE — Fath al-Bari on
#3435, Dorar, and the published Bukhari translations — then amend P220 to match
what the sources say. Do not resolve it by preferring a model (G1). The row
stays `needs_human` until then.

**Stage 3 COMMITTED 2026-10-12: 4 verified / 1 needs_human, 0 incomplete,
disagreement rate 20% of 5.** Bukhari #6423, #6570, #6446 and Muslim #2999
are at `status='verified'` — ELIGIBLE for Stage 4, never inserted by it (G1).
Bukhari #3435 is at `needs_human` on the deeds clause, by decision, above.
Still at `deduped`, deliberately: Muslim #28 (UNCERTAIN marker), Bukhari #99
and #6938 (variants of #6570 and the Itban group).

**Stage 3 has no `--apply` — the P177 split is still live there.**
`verify-candidates.py --commit` RE-RUNS both models and writes that fresh
roll; the verdicts a human just read in the dry run are never the verdicts
stored. Stage 2 got `--apply` for exactly this (P177, then P219's sign-off).
It matters less here — machine output stored as machine output, and the
statuses happened to reproduce across both runs tonight — but these models
are demonstrably non-deterministic: across four runs on the same text, A and
B swapped sides on #3435 RU, UZ and TJ. So `verify_a`/`verify_b` in the DB
are one roll, not the reviewed one. Fix is the same shape as P177: write the
verdicts file, then apply it.

**Translation fidelity has no automated reader (P220, 2026-10-12).** The
in-house translator put «қилган амалига қараб» — “according to his deeds” —
on Bukhari #3435, whose matn says the opposite: “whatever his deeds may have
been.” Three further fidelity defects in the same batch of three hadiths. All
four were caught by reading and by nothing else: the ruling error sat in Uzbek
Cyrillic, which P078 excludes from subtitles, and every existing gate reads
generated reel text rather than DB text — Workflow H step 9 says so outright.
Workflow I step 4 asks the operator to check against the Arabic; the operator
has said they do not read Arabic fully. Stage 3 A/B verify (Workflow K) EXISTS
and is documented — the claim that it was unbuilt was wrong (P221). It crashed
on its own `incomplete` value until today (P222). With that fixed it ran all 5
translated rows, and **pass B returned HTTP 429 on all 20 calls [**NO LONGER TRUE — SEE THE CORRECTION BELOW THIS BLOCK**]: “You have no
credits remaining” on the OpenAI account.** Every row came back `incomplete`,
which the stage correctly refuses to pass to Stage 4. Stage 3 is one billing
top-up away from being the control this needs; until then a human second reader
per batch is the only one.

**Pass A flagged Bukhari #6570 RU and UZ (2026-10-12).** نفسه is “his own
self”, not “heart”.
- RU: RESOLVED. «от своего сердца» was this session's consistency edit over
  already-faithful text; reverted to the translator's «искренне, от самого
  себя» on the operator's call, through sign → apply (not an SQL patch), and
  verified in the DB. Provenance on that field is back to `machine`.
- UZ: **CLOSED 2026-10-27, and the text it describes no longer exists.** This
  line quoted «ўз қалбининг самимиятидан» in Uzbek, «холис аз таҳти дили худ»
  in Tajik and “from his own heart” in English. A read of the row on publish
  day returns none of them: EN “sincerely from his own self”, UZ «ихлос билан,
  ўз ичидан», TJ «холис аз ҷониби худи ӯ». All three say SELF, which is what
  pass A asked for. The convention this line asked someone to decide was
  decided on 2026-10-13 and is recorded further down this same section — so
  the section carried two items contradicting each other for a fortnight, and
  the stale one said OPEN about a reel that shipped as R150–R153. Closed
  against the DATABASE row, not against the other note: a note agreeing with a
  note is not evidence.
  **The pattern, fifth instance in three days:** an item that records a
  finding and an item that records its resolution are written in different
  sessions and never reconciled, so the file accumulates pairs where the older
  half is the one a reader hits first. Resolving an item means editing the item
  that raised it, not adding a second one.

**The Tawheed run carries four viewer-confusion traps, all rowed in the
tracker’s duplicate-check index (2026-10-12).** Same handling as #6871/#2654
below — the index keys on the hadith NUMBER, so none of these flag
automatically:
- **#99 and #6570 are the same hadith**, twice in Bukhari. Pick one number and
  keep it; the other exists and a viewer will find it.
- **#3435 (Bukhari) and #28 (Muslim) are the same hadith.** Muttafaq alayh; the
  source slide says “Bukhari and Muslim” while our caption cites one.
- **#425 / #5401 / #6938** are three further entries around the Itban event we
  cite as #6423; #425 and #5401 are not even narrated by Itban.
- **The three hadiths sound like one** to a viewer. Hence 2–3 weeks apart.

**Sahih al-Bukhari #6675 must never follow #2654 without a deliberate call.** (This row cited #6871 until 2026-10-30; corrected per P328.)
Different number, same subject (al-kaba'ir). The duplicate index keys on the
number so nothing flags the pair, and NO automated check covers it — a
similarity check was written and removed on 2026-10-09 because the pair scores
0.16 against a library-wide maximum of 0.29 (P205). The mechanism is now a row
in the tracker's duplicate-check index. This item stays open only as a pointer
to that row. **Shipped 2026-11-05 (R194-R197)**; no record of the call being put to
the operator first - see the #6675 retro.

---

## Recorded, not built

**P196 — the linter only ever sees text a human already cleaned.**

**P126 — classifier blind spots.** Partly covered.

---

## Pipeline / design

- **OPEN 2026-11-10: hadith explanation pages (P387, HARD RULE 8).** Pilot #2564 built on branch
  `feature/hadith-explanation-pages`, waiting for the operator's look before it is merged. Then:
  (1) DONE 2026-11-10: the caption's link to the page (`lib/caption.ts` explainLine, Step 6 of the pipeline); (2) explanations for the hadiths already published - find each one's
  HadeethEnc id by its Arabic, run `fetch-explanation.py`; (3) an-Nawawi / Ibn Hajar adapters (Arabic
  verbatim; any translation needs an Arabic reader's sign-off, P265); (4) Uswai Hasana and Ar-Raheeq:
  check the rights first; (5) the occasion (sabab al-wurud) has no source adapter yet - `occasion`
  stays null until one is cited. (6) "Related events" pilot: Muslim #2699 (gathering to recite
  the Qur'an) with the stories «Лучший пример» pp. 281-283 points to - each from its primary source
  and only with a named sahih/hasan grading (HARD RULE 8, P389). Uswai Hasana: САД asked
  2026-11-10 (quote permission, now only "see also" - no reply needed to proceed).
  Pilot BUILT 2026-11-10: /hadith/muslim/2699 - full text + 1 related event (Bukhari, Uhud; Arabic only until
  HadeethEnc translates 65557). Not added: Umar/Abu Musa "ذكرنا ربنا" (ad-Darimi 3525: Husayn Asad - two defects)
  and Uthman ibn Abi al-As "youngest, knew most Qur'an" (Ibn Sa'd / Ibn Hisham, no grading found yet).
- **OPEN 2026-12-24: explanation pages - 80 published.** 34 of 113 published hadiths have no page: HadeethEnc has no exact match for them (run `find-hadeethenc.py --published`). Another source would need an adapter and an Arabic reader's sign-off (P265). #1145 done (HadeethEnc 10412).
- **OPEN: explanation backfill (P387; recounted 2026-11-11, P401)** - 39 of 58 published hadiths have a page. **2026-11-18:** 45 of 67 - added Bukhari #31, #1521, Muslim #1510 (HadeethEnc 3775: RU/EN only, no UZ/TJ explanation), Muslim #91 (HadeethEnc 6209, accepted variant فقال/قال). No HadeethEnc match: Bukhari #6724, Muslim #105, #1151. Arabic only at HadeethEnc (65940, no page yet): Bukhari #5090.
  Bukhari #5971 built 2026-11-11 (operator: build it, sahih; variant «ثُمَّ أَبُوكَ» recorded in the file).
  Bukhari #1 NOT built (decided 2026-11-11): HadeethEnc 4560 shows the combined wording with the clause on
  hijrah to Allah and His Messenger, which Bukhari #1 itself omits - a page titled "Bukhari #1" would print
  a wording that is not Bukhari #1's. Revisit with an adapter that can show the explanation without the matn.
  Arabic-only at HadeethEnc (no page yet): Tirmidhi #1956, Bukhari #1773, #1903. No HadeethEnc entry found
  (an-Nawawi / other sources later): Tirmidhi #3373, #3895, #2307, #1161; Bukhari #1894, #6009, #8, #527, #6423,
  #6570, #5185; Nasai #463, #3104; Ibn Majah #4248; Muslim #2749. Report: out/hadeethenc-map.tsv.
- **DONE 2026-11-10 (P391): Muslim #2699 بِهِ and Abu Dawud #1488 إليه corrected from two sources.** Still open:
  Abu Dawud #1488 `تبارك وتعالى` after ربكم is in the sunnah.com Abu Dawud text but not in HadeethEnc 5499 -
  one source, not added.

- **The closing guillemet keeps landing after our moral (P316).** The S block is
  quoted and the M block is not, so `»` belongs at the end of S; on R159 it sat
  after our sentence, attributing our words to the Prophet. This is the most
  serious formatting class in the project - the channel's whole premise is that
  the quoted words are exactly the quoted words - and it is recurring, in Russian
  especially. A gate is possible and narrow: assert that the text enclosed by
  `«...»` in the draft matches the library matn, nothing more. Related: P180.

**Re-measure the rest of the pronunciation watch-list against v4.** The ﷺ
entry is CLOSED (2026-10-09): checked on v4, all languages handle it, and
`cleanForTTS` expands it before TTS anyway so the model never sees it — the
doc had been describing a per-language distinction the code does not make.
The REST of the watch-list in `reel-creation-pipeline.md` is still scoped to
whichever model measured it, and P193 says those entries expire when the
model changes. They have not been re-run since 2026-10-04.

**Generator rules in positive form — DRAFTED 2026-10-14, HELD ON PURPOSE.**
Full proposed text for rules 7-21: `docs/proposed-rules-positive-form.md`. It is
NOT applied and must not be until **#6570 has been generated and read**. Rule 25
went in on 2026-10-13 marked NOT YET VERIFIED and #6570 is its test; applying a
fifteen-rule rewrite first collapses the two changes into one generation and
leaves no signal either way. Rules 23 and 24 looked equally sound on 2026-10-12
and lost within a day, which is exactly why what KIND of fix holds is the thing
worth measuring. P101 is the second reason for care: a generator-prompt edit that
instructed fabrication, caught only after two Russian generations had put
invented speech in the Prophet's ﷺ mouth.

The draft keeps every prohibition - each survives as the second clause of its
rule, in the DO-first house style rules 23/24/25 already use. Original note and
its reasoning below:
**Generator rules in positive form.** The prompt is now 22 rules and most of
them are NEVER. R026 is that negations reinforce what they forbid, and
Anthropic's own prompting guidance says to state what the model should DO. Both
are recorded in `self_upskilling.md` under "Practice, not tools" and neither has
been applied to the generator. P199 is evidence the prose rules are the weak
layer: rule 18 existed and was broken anyway, in the two languages furthest from
the prompt's own.

**`hr-ppd-spec.md` — designed, never built.** The per-platform posting spec was
worked out in conversation and never written to the repo. The file does not
exist. Either write it or drop this item deliberately.

---

## Platforms
**ASWATI COURTESY CREDIT - CLOSED 2026-10-27. The credit is scoped to beds whose
provenance the REGISTRY has verified, and that rule governs the Aswati beds too.**
`reel-creation-pipeline.md` section 3 reads: "Add the `Nasheed: Aswati Studio`
credit line to the description ONLY when the bed is an `aswati-*` track."

P301 is why that is now wrong. The Aswati certificate licensed a remix
platform's terms of service, not the recordings its users uploaded; ffprobe
reads the eight beds as a SoundCloud rip, the instrumental of an existing named
nasheed, and five phone voice memos from one evening, under three different
uploader names. Crediting "Aswati Studio" asserts a provenance known to be
false, and the licence requires no attribution at all — so the credit is not
merely unnecessary, it is a claim we cannot support.

It was omitted on #3540 (2026-10-24, recorded in R146's tracker note as
"correct under the licence's no-attribution clause and now moot") and omitted
again on all four #6570 legs (2026-10-27), each time by reading P301 rather
than by reading the pipeline. A rule that is correctly ignored twice is a rule
that will be followed by whoever reads it next.

**The operator chose the registry-scoped form on 2026-10-27**, and
`reel-creation-pipeline.md` section 3 now reads that way, so the instruction and
the practice agree for the first time. Currently NO bed qualifies — all 25
audio entries carry `rights.status: "unverified"` — so no reel carries a credit
line at all. The first bed to earn one will earn it by having evidence recorded
in the registry, not by having a vendor's name, and `audit-assets.py` already
reads that same field for the block decision (P237), so one field now answers
both questions.


**Check the Instagram comment Inbox.** Business Suite showed an empty comment
queue against a post with 251 comments. Comments made before the Page was
connected never backfill, so the open question is whether comments made SINCE
the connection appear. If they do not, the Page-link hypothesis is dead and the
Graph API is the only route to comment triage — which is what Agent #15 is for,
and it is blocked behind the Facebook appeal.

## Agent fleet

**15 agents scoped. Three have a loadable SKILL.md as of 2026-10-09** —
`reel-producing` (with a four-case eval corpus), `stt-validating` and
`tts-validating`. All three existed for weeks in `agents/`, which is not a path
anything loads from; moved to `.claude/skills/` (P206). `asset-auditing` is the
one built as scripts, and it works — it is what blocked the m2759 render until
the clips were classified.

**`reel-producing` evals RUN for the first time on 2026-10-09** (record:
`.claude/skills/reel-producing/evals/RUN-2026-10-09.md`). Passes v1 on paper —
3 of 4 cases with every required finding, zero `must_not_flag` hits — but the
pass is PROVISIONAL: case 001 was answered after its defects had been read in
the README's coverage table, so discounting it gives 2 of 3, below the bar.
Re-run 001 cold to settle it.

Still open for `reel-producing`:

  - Scripts: step 7 DONE (`scripts/pick-nasheed.py`, 2026-10-09). The step 4
    block parser was DECLINED on 2026-10-10, deliberately. Merging
    lint-content's parser (keeps line numbers, for reporting) with
    stt-validate's (returns narrated S+M, for comparison) refactors two
    working scripts to serve a programmatic v2 agent that does not exist.
    Built `scripts/check-parser-agreement.py` instead, which answers the
    question the merge was really for: do the two read a draft the same
    way? They do — verified on the shipped draft and on five adversarial
    inputs (duplicate label, a label-shaped line inside C, tight and loose
    label spacing, a preamble before any label, blank-line separation).
    Both already open with utf-8-sig, so the BOM trap is covered in both.
    Revisit the merge only if v2 is actually being built.
  - Step 2b pass B EXERCISED FOR THE FIRST TIME on 2026-10-09, R114 (Muslim
    #1631 EN): a different model, given the matn and the blocks and nothing
    else, as P120 requires. It earned the gate immediately — it caught a
    defect pass A had INTRODUCED, a corrected moral that dropped
    يدعو له entirely while fixing rule 3. Still ad-hoc, not scripted,
    and run once; the skill's A/B split is demonstrated, not routine.
  - Case 004 may be missing a required `attribution_boundary_open`: it has the
    same construction as 001, which requires it.
  - The adults lane still has no E2E checklist, which the skill names as a
    precondition for driving that lane.

**The roadmap has been found incomplete three times**, each time missing the
agent for whatever had just happened: it had no agent that PRODUCES a reel until
#13 was added on 2026-08-31, having been written with an orchestrator that would
have had nothing to dispatch; #14 came after a competitor question; #15 after a
viewer objection arrived in the Instagram comments. CLAUDE.md step 8 says to
assume a fourth gap exists. That is a standing instruction, not a resolved item.

**The unbuilt agent marked Tier 1** — highest daily return of anything unbuilt
— is the one that takes a hadith number, language, style and mascot, writes the
four blocks, checks them against the recurring-defect table, pulls the matn from
the correct DB column, writes draft.txt, runs lint-content.py, picks a least-used
nasheed, assembles the render command and then STOPS. Every one of those steps
was done by hand across four languages on 2026-10-05, and the two defects that
mattered most that day — a missing attribution and commentary inside a
quotation — were caught by reading, which is the step this agent explicitly does
not replace.

**Nothing here is scheduled.** The fleet is a roadmap with dates from the
original post-Hajj plan, all of them passed. Decide whether to build the Tier 1
agent or to mark the roadmap as aspirational and stop counting against it.

---

## Queue — Tawheed run (verified 2026-10-12)

Four hadiths from a ZAD Academy Aqidah semester-2 chapter, checked against
Dorar and sunnah.com before anything was written to the library. The theme
sits at ⚠️ with only R010–R013, so these would take it to ✅.

**SPACING, per the operator: 2–3 weeks between them, NOT back to back.**
Four shahada hadiths in a row read as one long repeat; the channel's strength
is variety across themes. Interleave other themes between them.

**CLEARED — three of the four:**

1. **Sahih al-Bukhari #3435 / Sahih Muslim #28** — Ubadah ibn as-Samit.
   Whoever testifies to tawhid, to Muhammad ﷺ as His slave and messenger, to
   Isa as His slave and His word cast to Maryam, and to Paradise and the Fire
   as true — Allah admits him to Paradise according to his deeds. Grade
   SAHIH in both. Dorar carries both wordings with mutual takhrij.
2. **Sahih al-Bukhari #6423 — SHIPPED 2026-10-13 as R126–R129.** — Itban ibn Malik. “No servant will come on the
   Day of Resurrection saying La ilaha illallah, seeking thereby the Face of
   Allah, but Allah will have forbidden the Fire to him.” 177 chars, the short
   direct form. CORRECTED 2026-10-12 from #425, which this file previously
   carried: Dorar shows #425 is narrated by Mahmud ibn ar-Rabi' al-Ansari and
   is the LONG narrative about Itban's eyesight and the Prophet ﷺ praying in
   his house. The error came from a commentary footnote citing #425 for a
   phrase inside that story. #6938 is a third, longer Itban variant.
3. **Sahih al-Bukhari #6570 AND #99** — Abu Hurairah. The most fortunate of
   people with the Prophet's ﷺ intercession is the one who said
   “La ilaha illallah” sincerely from his heart. It appears TWICE in Bukhari:
   #6570 in Kitab ar-Riqaq and #99 in Kitab al-Ilm. Either cites correctly;
   #6570 is the usual reference for intercession. Flag for the duplicate-number
   index, which already tracks three collisions.

**REJECTED — do not publish:**

4. **Jami at-Tirmidhi #3585** — “the best supplication is that of the Day of
   Arafah, and the best thing I and the prophets before me said is
   La ilaha illallah wahdahu la sharika lah…”, narrated from the grandfather
   of Amr ibn Shu'ayb (Abdullah ibn Amr). The ZAD slide grades it hasan after
   al-Albani. The chain is CONTESTED and the weight is against it:
   at-Tirmidhi himself called it gharib from this route and named Hammad ibn
   Abi Hamid as not strong; Ibn Hajar, adh-Dhahabi, Ibn al-Mulaqqin and
   al-Manawi weakened it. Al-Albani gave hasan li-ghayrihi and al-Mundhiri
   sahih al-isnad, which is why it circulates widely.
   **This channel exists to flag weak hadith spreading on social media.**
   Publishing one that Ibn Hajar and adh-Dhahabi weakened, on the strength of
   a single hasan li-ghayrihi, would undercut the premise it is built on. The
   fact that it is popular is the reason to leave it alone, not to run it.

PARTLY IN THE LIBRARY NOW — corrected 2026-10-27, checked row by row with
`list-library.py --row`. **#6423 and #6570 ARE library rows** and have both
shipped. **#3435, Muslim #28 and Bukhari #99 return no row** and still need
Workflow L plus translations. The original note, true on 2026-10-12, said
none of them existed; it was read as current twice after it stopped being
true. **Sourced 2026-10-12 via Workflow L** (`upload-candidates.py --queries`,
Dorar only, no API key): 3 queries → 6 rows in `out/candidates-dorar.json`,
39 daif/empty dropped, 0 duplicates. Keep **bukhari #3435, #6423, #6570**;
the other three rows are Muslim/longer variants of the same three hadiths.
Still to do: `--commit` to hadith_candidates, then Workflow I for the four
translations, which are ours and not the source's (P178).

---

## Assets
**THE ASWATI BEDS SIT TOO QUIET IN THE MIX — operator, by ear, 2026-10-16.**
Only the `aswati-*` tracks; the `vocal-nasheed-*` beds and `light-of-my-heart-bg`
are fine at the same setting. The adults mix is fixed at narration 1.4 / nasheed
0.12 (P171), one level for every bed, so a quieter master lands under-audible
while a louder one is right. Raise the Aswati ones a little.

Not applied yet, deliberately: #1903 EN shipped on `light-of-my-heart-bg`, and
changing the gain mid-set would mix the four languages of one reel differently.
#1903's RU/UZ/TJ are being kept off Aswati beds so the question does not touch
this set at all.

Two ways to do it, and the second is better:
  - Normalise the eight files in place — simplest, but it edits licensed
    masters and records nothing about why.
  - Add a per-bed gain to the registry and have `render-reel.ps1` multiply 0.12
    by it. The registry is already the place a human records what a bed IS
    (P168), the reason gets written down beside the value, and the originals are
    untouched. It also gives the unplaced `aswati-Victory-March` somewhere to
    record its tone, which the Aswati note below says it needs.

Measure before setting numbers: integrated LUFS per bed, not a guessed multiplier.

**Kids-lane nasheed beds.** The eight Aswati tracks registered 2026-10-05 are
ADULTS ONLY. The kids rotation is unchanged and still thin. Separate search.

**Aswati per-track licence certificates.** Eight of them, from Aswati Studio
— Account — Your licenses, into `out/backgrounds/licenses/`. Section 1 of
their licence calls these the proof; only the terms snapshot is saved so far.
Note `out/` is gitignored, so that folder is not backed up by the repo — a
copy exists on D:\licenses.

**Aswati beds are live — and the showcase reply is CLOSED (2026-10-12).**
Twelve reels across R114—R125 (2026-10-09 to 10-11) on seven of the eight
beds. Only Victory-March is still unplaced: it is the sole 0-use bed, so the
picker recommended it on all four legs of #5027 and it was overruled on tone
every time — a quiet hadith will never take a triumphal march, so it will keep
surfacing until something places it or the registry records its tone.
The link went to Al-Mutawari for the aswati.co/showcase wall:
youtube.com/@SahihHadithReels, credited as SahihHadithReels. That closes the
commitment made in the 2026-10-10 reply. YouTube is the only platform carrying
the “Nasheed: Aswati Studio” credit line — Telegram, Instagram and TikTok
captions have none, which is fine: their licence section 4 requires no
attribution at all.

**The contemplative beds are spent.** Of 17 adults-eligible, the four calm
ones went to #1631 and the remaining unused are Focused-Determination,
Victory-March and Steady-Motivation — all driving. Four tone overrides were
needed across these two sets and every one was a guess from the FILENAME,
which is what P168 exists to warn against for lane eligibility. Either
source calm beds or listen to the three and record what they actually are.

---

## Ideas, scoped but not scheduled
**PARKED - verified-reel catalog + annual awards for OTHER authors - operator idea, 2026-11-08.**
Collect hadith/Islamic short videos by other creators on hadithreels.com and run a yearly
contest by nomination (best reel per language UZ/TJ/RU/EN/AR, kids, presentation of the
hadith, visuals without people, audience choice). Entry condition: the hadith passes
hadithverifier.com - the angle no existing Islamic video app has (Mahfil, Islamly, QTok host
"halal" content but verify nothing; all small).
- Not an own video platform: authors keep the video on YT/IG/TikTok, we list links -> near-zero
  hosting. Own app only if the catalog + contest prove an audience.
- Money: tech ~$0-20/month on the current stack; prizes optional (e.g. 5 x $100) - from a
  sponsor (Islamic bank, halal brand, publisher, Arabic school), donations or a grant. NOT from
  entry fees: a prize pool funded by the entrants is maysir in many scholars' view - ask a
  scholar first. US contest rules (official rules; paid entry -> lottery law) - check with a
  lawyer before launch.
- Real cost is operator time: ~5-10 h/week in contest season (outreach, review, jury, disputes,
  responsibility for others' content).
- Why parked: HR, seerah audiobooks, Al-Mudarris and HV already take the time; an awards run
  needs an audience to attract entrants.
- Zero-cost step that can start any time: monthly "hadith of the month from another author" -
  verify through HV, feature with the author's permission and a credit. Builds the contacts and
  tests interest; it is what grows into the awards.
- Revisit when: the seerah audiobooks and Al-Mudarris are launched, OR the channels grow
  markedly, OR a sponsor offers the prizes.

**Use LATER SEGMENTS of a nasheed as separate beds — operator idea, 2026-10-16.**
Every reel starts the bed at 0:00, so only the first 20-70s of each file is ever
heard. Measured durations, all 17 adults-eligible beds (ffprobe, same session):

| Bed | Length | Segments @45s |
|---|---|---|
| aswati-Victory-March | 220.0s | 4 |
| aswati-Heartfelt-Gratitude | 206.9s | 4 |
| path-to-jannah-bg | 156.9s | 3 |
| light-of-my-heart-bg | 150.0s | 3 |
| vocal-nasheed-07 | 148.3s | 3 |
| aswati-Rising-Hope | 93.4s | 2 |
| aswati-Steady-Motivation | 89.9s | 1 |
| aswati-Focused-Determination | 88.4s | 1 |
| aswati-Peaceful-Contemplation | 56.0s | 1 |
| vocal-nasheed-03 | 50.9s | 1 |
| aswati-Gentle-Reflection | 49.6s | 1 |
| vocal-nasheed-02 | 47.6s | 1 |
| aswati-Morning-Serenity | 46.3s | 1 |
| vocal-nasheed-01 | 43.5s | 0 |
| vocal-nasheed-06 | 37.9s | 0 |
| vocal-nasheed-05 | 19.1s | 0 |
| vocal-nasheed-04 | 16.3s | 0 |

25.4 minutes of audio in total. The idea is worth doing but it is **1.5x, not 3x**:
17 beds -> 26 segments at 45s, and 8 of the 26 come from two files. The range is
16s to 220s, not the 20-60s it feels like.

**FOUND WHILE MEASURING, AND MORE URGENT: four beds are SHORTER than the reels
they carry.** `-stream_loop -1` is on the nasheed input, so they repeat.
`vocal-nasheed-04` is 16.3s and carried R096, a 69.2s reel — 4.2 plays of the
same vocal phrase. `vocal-nasheed-05` (19.1s) carried R131; `-06` (37.9s) and
`-01` (43.5s) loop on anything average-length. Nothing measures this and no gate
mentions it. Decide whether those four are retired, reserved for short reels, or
accepted; right now they are drawn like any other bed.

**What segmenting needs — it is not just `-ss`:**
  1. **Offsets are listened to, not computed.** A 45s cut into a vocal nasheed can
     start mid-word. Each offset is a human judgement, so it belongs in the
     registry next to `verified`: `"segments": [0, 48, 96, 144]`, with a note on
     what was checked.
  2. **A segment must be as identifiable as a bed.** `.last-used.json`, the
     tracker's Nasheed column and the P201 sidecar all key on filename. Without
     an identity like `aswati-Victory-March.mp3@96`, the no-repeat rule cannot
     tell two segments apart and the asset-reuse counts become wrong.
  3. **`-ss` together with `-stream_loop -1` must be TESTED.** Whether the loop
     restarts at 0 or at the offset is unknown, and guessing about a flag's
     interaction is how P214 happened.
  4. **Do it with P249's fix.** Both rewrite the picker's state; doing them
     separately means touching the same code twice and re-testing it twice.
**BETTER VARIANT, operator's: SPLIT THE FILES instead of seeking into them.**
`light-of-my-heart-bg-s1.mp3`, `-s2`, `-s3` as three separate beds. This removes
every objection above: **no code change at all** — no `-ss`, no `-stream_loop`
interaction to test — and identity comes free, because a segment IS a filename,
so `.last-used.json`, the tracker's Nasheed column, the P201 sidecar and the
asset-reuse audit all keep working untouched. The picker sees distinct beds and
its avoid logic applies with no change. Each segment gets its own registry entry:
its own `verified` (a human listened to THAT segment, which is the honest claim),
its own measured `gain`, its own note.

If it is ever built, four decisions:
  1. **No segment shorter than 70s.** The longest adults reel to date is 69.2s, so
     a 70s floor means `-stream_loop` never repeats and the looping defect above
     dies with it. Divide evenly rather than cutting fixed chunks: Victory-March
     3x73s, Heartfelt-Gratitude 2x103s, path-to-jannah 2x78s,
     light-of-my-heart 2x75s, vocal-nasheed-07 2x74s. Five beds -> eleven
     segments, 17 adults beds -> 23.
  2. **Retire the parent** (`lanes: []`) once split, or the same audio is drawable
     twice: the parent's first 75s IS segment 1. `audit-assets.py --check`
     already blocks an empty-lane bed, so the mechanism exists.
  3. **Name them `-s1/-s2/-s3`**, not `-beg/-mid/-end`: "mid" is meaningless at
     two segments and breaks at four. P197 is why naming conventions get decided
     once rather than per file.
  4. **Split points are chosen by ear.** A cut can land mid-word.

**LICENCE GATE, and it is the reason this is parked rather than scheduled.** Four
of the five long beds are Aswati, and splitting is editing a licensed master.
Their licence section 1 calls the per-track certificates the proof of licence and
only the terms snapshot is saved so far — read the terms on derivative edits
before cutting those four. `path-to-jannah-bg` and `vocal-nasheed-07` are Pixabay
and permissive, so a two-bed / four-segment pilot is available with no licence
question at all.

**Reopened 2027-01-02 on the operator's yes:** the Aswati licence page allows editing (aswati.co/license), so the licence gate is gone; results are in the nasheed item at the top.

**Operator's call 2026-10-16: PARKED.** An idea, not a requirement — if the
licence forbids it or it turns into a lot of change, the beds stay as they are.
Reconsider only if bed variety becomes an actual complaint.



**HV: verify a hadith from a video or reel link.** **2026-11-11: phase 1 LIVE in the bot (P405, P406)** -
decisions and design in hadith-verifier/REEL_LINK_CHECK.md (Scribe, no scraping, 3/user/day, 30/day).
The transcript is shown with every answer, as this item asked. TikTok links: oEmbed lost the caption (P406), so
every video LINK gets "send the file"; Scribe's own URL fetch is an operator decision (REEL_LINK_CHECK.md).
**Still open:** (a) the link field
on the site's Analyze tab; (b) DONE 2026-11-12 (P411): the video caps are counted in Supabase across instances. The text below is the
2026-10-09 proposal, kept for the reasoning. Proposed 2026-10-09. The
reverse of the text/screenshot verifier: a lot of reels recite the hadith aloud,
and checking one today means copying it out by hand.

Build it in two phases, and the first one is mostly not speech at all:

  - **Phase 1 — caption path.** Paste a link, pull the post's CAPTION, run the
    EXISTING text verifier. No transcription, no new verdict logic. Most reels
    carry the hadith or at least the citation in the caption, so this covers
    the majority of real cases with the component that already works.
  - **Phase 2 — ASR, only if phase 1 shows demand.** For genuinely
    caption-less recitation. ARABIC FIRST: the matn is fixed and the register
    constrained, so a near-match is actual evidence. Output must read
    “possible match — confirm” and never a verdict, and the transcript must be
    shown so the human sees what it heard.

**Why not ASR-first.** Transcription is lossy and the matching that follows is
built on its output, so errors compound into the one thing HV must never emit:
a confident wrong verdict on a sound narration. The evidence is in this repo —
Whisper needed hand correction on FOUR consecutive RU sets of our own clean,
single-voice, no-background TTS audio, and UZ and TJ are where it is weakest.
A stranger's phone video with a nasheed bed is a much harder input than
anything we have fed it. The fuzzy-match step afterwards is the same problem
that defeated check_twin_wording on clean text (P205), with worse signal.

**Build it with agent #15, not beside it.** Both answer “someone posted a
hadith, is it sound” — #15 from comments, this from posts. One shared path:
candidate text -> library match -> human confirms. Two separate ones means two
places for a verdict to be wrong.

---

## Tools

- **Turbopack warns "Encountered unexpected file in NFT list
  ./app/api/telegram/post/route.ts".** Cosmetic: a build WARNING, not an error.
  The Vercel build succeeds and the route works in production (message_ids 168,
  169, 170). Cause: the route resolves a path against `process.cwd()` and reads
  it at runtime, which Next's file tracer cannot follow statically, so it pulls
  `next.config.js` into that route's trace list. Declaring `runtime = 'nodejs'`
  does NOT silence it (tried 2026-10-29). The documented lever is
  `outputFileTracingExcludes` in `next.config.js`. Deliberately not applied: it
  is a config change to silence a warning on a route that works, and the noise
  breaks nothing. Do not re-investigate the cause - it is written here.
**CORRECTION 2026-10-16 — STAGE 3 PASS B WORKS. The no-credits note above is
stale, and nothing but this line says so.** `verify-candidates.py` was run twice
tonight against Bukhari #1903 and `gpt-5.6-terra` answered every call, at high
confidence, both times. Whatever exhausted the OpenAI account has been topped up.
Stage 3 is available now, not "one billing top-up away".

**`--library` EXISTS AND HAD NEVER BEEN USED.** `verify-candidates.py --library`
(L315) verifies rows in `hadith_library` rather than candidates. That matters
more than it sounds: **the library predates the sourcing pipeline, so most of its
rows have never been A/B verified at all.** 35 of 70 rows have been used in
reels; #1903 was one of them, shipped in four languages tonight, and its first
ever A/B run was after EN and RU had already published.

What that first run found on #1903, both models agreeing, 0% disagreement:
  - `text_uzbek_cyrillic` — «амал» is generic action, losing the referential
    به that ties the deed to the falsehood. An OMISSION.
  - `text_tajik` — «амали бад», "a general bad deed", a word that is in no
    part of والعمل به. An ADDITION, and worse.
  Both corrected, `text_uzbek_latin` regenerated via derive-uzbek-latin (P097),
  re-verified pass/pass on both models.

**RU IS A LIVE DISAGREEMENT ON THE SAME CLAUSE — DO NOT RE-ROLL IT.** On the
first run both models passed `text_russian` at high confidence; on the second,
against UNCHANGED text, B failed it at high confidence for the same reason it
failed UZ. That is the non-determinism recorded for #3435. The design is explicit:
disagreement is the output Stage 3 exists to produce and is never resolved by a
third pass or by preferring one model, and P177 is the trap of re-running until
the answer is nice. RU stands as `disagree` / needs_human, and it has SHIPPED.

**~~UZ's four published captions quote the pre-correction matn.~~ ALREADY FIXED - entry was stale, confirmed 2026-10-26.** Telegram and Instagram both read «Ким ёлғон сўз ва унга амал қилишдан воз кечмаса…» and both carry an edit marker, so they were corrected at the time and this note outlived them. YouTube was never affected: that description format carries a one-line summary and the moral, not the matn (P105). TikTok carries the corrected wording as well, confirmed from the post itself on 2026-10-26, so all four platforms are clean and nothing is outstanding. This entry was passed to the operator as a correction task before any post had been looked at - the second mistake, after two stale entries had already been found in this file the day before. Having established that the file carries closed items, the next item taken from it should have been checked first. The check needed one screenshot and cost four. Original note: The row was fixed
about an hour after the UZ reel went out, so TG/IG/YT/TikTok still read «амалдан»
while the library and the audio read «унга амал қилишдан». Same shape as #6570's
Hurayrah. The burned audio cannot change; the captions can be edited in place.

**NEXT STEP, and it is a real one: run `--library` over the rest.** 34 other used
rows have never been through Stage 3. #1903 failed two of four languages on its
first exposure. Do it in D5-sized batches and read the disagreement rate.

**The ASSISTANT's hand-written translations have no G3 guard.** Found 2026-10-16
on #1903 RU. `translate-candidates.py` translates every language from
`text_arabic` and REFUSES to fall back to another translation (G3, L479), and
prints `from: text_arabic (never another translation)` on each run. The generator
writes S/M/H/C per language from that language's own column. So the pipeline
never pivots through English. But when the assistant rewrites a defective block
by hand in chat — which happened for RU's M and H — it worked from the ENGLISH
text, and «стол» (EN's "table" for the meal) came across as an idiom that does
not carry in Russian. The operator caught it. Same shape as `-Scenes` having a
registry gate since P121 while the random-pick path still has none: the
disciplined route is guarded and the ad-hoc one is not. There is no script to
put a guard in, so the remedy is a rule: a hand-written block starts from the
Arabic matn and that language's own stored text, never from another language's
rendering.

**Cyrillic captions put the period INSIDE the closing guillemet.** «…питьё.»
where Russian puts it after the quotation mark: «…питьё». It comes from the stored
matn carrying its own trailing period plus `buildCaption`'s wrapper, so it
affects EVERY RU/UZ/TJ caption shipped, not one reel. Cosmetic, and the fix is a
choice between stripping the terminal period in the wrapper (one place, affects
all languages) or dropping it from the stored matn columns (many rows, and the
matn is quoted source text). Not urgent; decide once rather than per reel.

**P249 — the nasheed picker. WRITE TIMING FIXED 2026-10-25; the KEYING is still open.** Both records now land in STEP 7b, after the final merge returns 0 and after P154's three checks that it produced a new file. An aborted render no longer burns the slot, and `-ValidateOnly` no longer rewrites a sidecar while promising to write nothing - which it had been doing, including during the checks run on 2026-10-24. That sidecar is evidence: it is what established which bed a published reel carried after a Content ID claim was attributed to the wrong one, and a record a failed run can write is not evidence. STILL OPEN: the state is keyed by LANE, so there is no per-set or per-language rule and the #6570/#13 clash mechanism is live. That changes what the picker CHOOSES rather than when it writes, so it wants its own change with someone watching; every recent set passes `-Nasheed` explicitly, so the selection path barely runs. Original note: `.last-used.json` keeps one bed per
LANE and is written at pick time, so an aborted render burns the slot and a
re-render of a published reel silently changes its bed while the sidecar and the
tracker column are rewritten to match. No per-reel or per-language rule exists in
the picker at all — that is the #6570/#13 clash mechanism, still live. Workaround:
pass `-Nasheed` explicitly for every language of a set. Fix: write the state after
the render returns 0, key it by slug+lang, and read the set's `*-render.json`
sidecars. Demonstrated three times in one evening on #1903 EN.

**~~P250 — the FLUX still prompt is recorded nowhere.~~ FIXED 2026-10-25.** `generate-image.ps1` writes `assets/still-prompts/<name>-still.json`: prompt, model, image size, inference steps, safety tolerance, the request id, both timestamps, every variant with its file and url, and the seed when fal returns one. `chosen` is left null - the script cannot know which variant a human will pick, and a guess would put a wrong answer where a blank is the honest one. The folder is tracked and is NOT under `out/`, which is gitignored: a sidecar beside the images would vanish on a clean checkout, which is the loss itself. #1903's four prompts stay lost. Original note:
`generate-image.ps1` writes no sidecar, and `animated-reel-scene-prompts.md` is a
methodology doc rather than a log. #1903's four still prompts are LOST — not in
the sidecars, not in that doc, not in the transcript. Every earlier set got away
with it because the registry note was composed in the same session that generated
the stills. Fix: `generate-image.ps1` writes `<name>-still.json` with prompt,
negative prompt, model, variants returned and which was chosen.

**~~NO PREFLIGHT — every precondition is checked at render time.~~ RESOLVED 2026-10-24, and the item overstated what was missing.** Step 0 already validated the audio registry and ran `check-draft-sync` (P282); the scene clips were the only precondition still checked inside Step 6, after Step 4 concatenates the narration and, on en/ru/ar, after Whisper. That check now also runs in Step 0, so `-ValidateOnly` genuinely covers the render path. It VALIDATES ONLY - Step 6 still resolves and still gates, so this can fail earlier, never differently. A comma-bearing clip name is now named as P302 (a `-Scenes` list that bound as one string) rather than reported as a missing file, which is how the Tajik leg of #3540 presented: six present clips printed as one missing filename, at [3/5], with the narration already built. Original note: On 2026-10-16
#1903 EN failed twice for reasons knowable in under a second: the four clips were
unregistered (registry gate, after Whisper had already run) and the narration did
not match `draft.txt` (stt lint, at the SRT pause, after ffmpeg had concatenated).
A `-Check` mode on `render-reel.ps1` that validates registry membership,
narration-against-draft and scene resolution BEFORE any slow or paid work would
have caught both at the start. This is the highest-value unbuilt thing in the
render path.

**~~`reel-creation-pipeline.md` adults checklist has no registration step.~~ RESOLVED 2026-10-16 — a registration warning was added inside Step 13 (no renumbering), and Step 13's stale `normalized`-only claim was corrected for P217. See P253 for the wider problem.** Original note:
Step 12 watch, Step 13 stage, Step 14 render — asset-registry registration appears
in none of the sixteen, though the gate has blocked renders since P121/P237. The
publishing procedure was the same kind of gap and was written down 2026-10-16;
this one is still open. Adding a numbered step renumbers 13–16, so the likely fix
is a note inside Step 13 rather than a new step.


**~~Random scene selection has no registry gate.~~ STALE - it has had one since P237.** `render-reel.ps1` draws from the registry-approved list rather than checking after the draw, and dies if fewer than three approved clips exist for the lane. Verified by reading the script on 2026-10-24 while picking work from this file. Original note: `render-reel.ps1` without
`-Scenes` globs `out\backgrounds\new\normalized\*.mp4` and draws three at
random, with no call to audit-assets. `-Scenes` has had that gate since P121,
and the nasheed picker got one in P168; this path never did, so an
unregistered or retired clip in that folder can reach a reel. Found while
fixing P217, deliberately not widened into it. Low urgency - every recent set
renders with explicit `-Scenes` - but it is the same class as P121 and P168.

**Kling 3.0 evaluation.** CLOSED 2026-10-11 — evaluated and ADOPTED. One still,
one prompt, both models, 10s each, at the #5027 set boundary. 3.0 casts
physically coherent directional light where 2.6 gives a flat warm patch; it also
reads motion instructions more aggressively, so camera moves want conservative
phrasing. Default switched in `generate-scene.ps1`. Both models preserved real
Arabic composited onto the still through 10s — see the Practice note in
`self_upskilling.md`. Blockers cleared on the way: P214 (audio-off guard scoped
to `v2\.6`) and P215 (no clip's prompt was ever stored).

---

## External / blocked

**Facebook Page** — avatar, bio, cross-post toggle still unset.

**Agent #15 (comment triage) - NEXT after the Bukhari #1145 set (operator 2026-12-08: "доделай ролик а потом агент. не забудь").**
All platforms: FB, IG, YouTube, TikTok (+ Telegram if comments are on). Plan agreed:
(1) DONE 2026-12-08 v1: scripts/comments/collect.js (TikTok Studio, YouTube Studio inbox, Business Suite IG/FB inbox; read only; first run 74 comments). v2 DONE (77b4726; checked 2027-01-01: no noise lines in the last three digests, nested IG replies opened). Cannot be collected: TikTok auto-hides some comments (hateful; not in Studio list or search) - also open hidden/filtered; expand nested IG replies (View replies); IG parse picks up View-replies/likes lines as author/when. Was: browser collector, no API - Meta Business Suite comment inbox, YouTube Studio comments, TikTok Studio
comments (READ only; TikTok uploads stay on the phone, P467) -> one out/comments-<date>.json, questions and
objections flagged, a draft reply per comment in the commenter's language; replies posted only on the operator's "да";
(2) YouTube Data API - CODE READY 2026-12-09: scripts/comments/yt_api.py (read only, API key, commentThreads.list allThreadsRelatedToChannelId, answered flag, 3 tests); key in .env.local 2026-12-09, first run 49 comments in 3 days (Studio inbox showed ~10), daily digest uses it for YT; replying needs OAuth (later);
(3) Graph API for FB/IG once the developer account is unblocked;
(4) DONE - scheduled task "HR comments daily digest" (7:47 ET): collects, triages, drafts replies, reports; posts only what the operator approves. Left: (3).
Trigger case: IG comments on the hv-five-nights short (2026-12-08) asking "тўқимами?" - answered by hand.

**Agent #15 (comment triage), step 1: the Meta app.** BLOCKED behind the
Facebook account appeal. The account was disabled after being created and
registered as a developer the same day.

---

## Recently closed








