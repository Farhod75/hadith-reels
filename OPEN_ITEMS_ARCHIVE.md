# Open items - archive

Closed entries moved out of OPEN_ITEMS.md by scripts/archive-open-items.py, word for word.
- **Sahih al-Bukhari #2320 - PUBLISHED 2026-12-24 (R454-R457, TG 601-604, YT YqeHt6_lasM / JmA1yHJV0fk / E5PxgW2-Nps / vY2G9YJ0BlY, IG+FB by publish-run.mjs; TikTok posted and FB AI labels set by the operator 2026-12-24); library f9818437, slug bukhari-2320. Next reel number: R458.**
- **Sahih al-Bukhari #6514 - PUBLISHED 2026-12-23 (R446-R449, TG 588-592, YT IOqpoJ-1-d4 / WXf2H2HSYYc / Qd9zXjqQWr4 / 4gIV-P9g8fw; IG+FB by the agent; TikTok posted and FB AI label set by the operator 2026-12-23); library 4d4fdeba, slug bukhari-6514. Next reel number: R450.**
- **Sahih al-Bukhari #660 - PUBLISHED 2026-12-22 (R442-R445, TG 580-587, YT yhz5Infukis / cj5QMFdMjJA / sGtvEkI4Onc / RjKDek1nhNQ; IG+FB by the agent; TikTok and FB AI labels by the operator); library d4a4689d, slug bukhari-660. Next reel number: R446.**
- **Sahih al-Bukhari #5999 - PUBLISHED 2026-12-22 (R438-R441, TG 572-579, YT lPw9DTKDujE / IJy6WdGnCwc / RgWw8rU0zUQ / LUMZMK3--n0; IG+FB by the agent, TikTok and FB AI labels by the operator); library 7cb3e41e, slug bukhari-5999. Next reel number: R442.**
- **Sahih al-Bukhari #5641 - PUBLISHED 2026-12-22 (R434-R437, TG 567-571); TikTok posted from the phone and FB AI label set by the operator. Next reel: R438.**
- **DONE 2026-12-22: list-library.py / used-scenes.py fixed (P502). ZAD Semester 2 Hadith is used up except the skipped nos. 4, 14, 20 (no. 18 = Bukhari #5986, shipped 2026-11-22).**
- **DONE 2026-11-04: R7 - the side-effecting API routes took requests from anyone (P353).**
  `/api/admin/verify` set nothing, so the admin password guarded the page and not
  one route behind it. Confirmed LIVE: an empty POST to the production
  `/api/telegram/post` answered "caption required" - the bot token was configured
  on Vercel and the next request with a caption would have posted to the channel.
  Stop-gap the same night: TELEGRAM_*, ELEVENLABS_*, OPENAI_API_KEY removed from
  Vercel (FAL_KEY was never there) and redeployed; re-probed: 503 on both domains.
  Fix: lib/admin-session.ts - signed HttpOnly SameSite=Strict cookie from a correct
  password, checked first in telegram/post, tts, generate-reel, generate-video,
  render-reel. `next dev` on localhost passes (the pipeline scripts), never Vercel.
  CI runs admin-session.spec.ts and tts-route.spec.ts since 2026-11-04 (the
  operator added them to ci.yml by hand - .github/workflows/ is protected from
  remote writes).
- **DONE 2026-11-04: R1 - a failed ffmpeg stage could hand the next stage yesterday's file (P355).**
  Narration concat, each clip normalize and the background concat now delete their
  output first and stop on a non-zero exit. scripts/lib/test_render_reel_stages.py.
- **DONE 2026-11-04: R2 - subtitle validation could be skipped (P356).** A missing
  draft stops an EN/RU render (and the set's out\draft-<slug>-<lang>.txt is the
  default); stt-validate --strict exits 3 for findings so -AcceptSubtitleFindings
  can no longer accept a crash; the SRT saved at the review pause is re-validated.
  Not yet exercised by a real render - the first interactive EN/RU render after
  this will be the first run of the re-check prompt.
- **DONE 2026-11-12: R5 - approval stamps are not bound to the revision they approved (P409).**
  A trigger on hadith_library clears matn_verified_at when the five verified text columns change
  without it, and stores matn_verified_sha256; the review digest now covers the source Arabic.
  Baseline: the 17 rows verified on 2026-11-12 got the hash of their current text.
  Migration applied 2026-11-12 (17 verified, all hashed).
- **DONE 2026-11-04: R8 - /api/tts builds write paths from request fields (P354).**
  lang, style, section allowlisted, slug `^[a-z0-9][a-z0-9-]*$`, and the resolved
  directory must sit inside out/work. Refused with 400 before any provider call.
- **DONE 2026-11-04: R9 - /api/tts silently cut the text at 1000 characters (P354).**
  Now 413 with the length, nothing narrated; the admin page's own silent cut at
  800 removed. Latent only: the longest of 112 narrated blocks on disk was 640.
- **DONE 2026-11-12: R10 - promotion is three separate writes (P410).** One transaction now:
  `public.promote_candidate()` (supabase/migrations/20261112_promote_candidate_rpc.sql) inserts the
  library row, the audit row and the candidate's stamp, locking the candidate and refusing one that is not
  'approved'. promote-candidates.py calls it. Migration applied 2026-11-12, probed through the API.
- **DONE 2026-11-04: R11 - verify-candidates: a missing language read as pass; a failed write exited 0 (P357).**
  A candidate missing a language rolls up 'incomplete' (--from-json and --library
  still score what is there); each write must update exactly one row; any failed
  write -> exit 1 and no WRITTEN footer. scripts/lib/test_verify_candidates.py.
- **DONE 2026-11-11: R12 - CI runs Playwright against the deployed URL, not the commit; no pytest in CI (P404).**
  ci.yml now serves its own build with `next start` on :3002 and runs the E2E suite against it;
  the admin-guard 401 tests (which skip on localhost) still run against the live site; a
  Python step runs `pytest scripts/lib`. Rehearsed locally on a production build: 47 passed, 4 skipped.
- **DONE 2026-11-04: HV admin queue was public (P364, hadith-verifier e7a5832).** Found by
  the plan review, not Sol: HV `/api/queue` answered GET/PATCH/DELETE to anyone through
  the service-role key (anonymous GET on production: 200, ~152 KB). HR's P353 guard
  ported (cookie `hv_admin`); production re-probed: 401. CI #217 asserts the 401 on
  every push. **Operator step open:** add `ADMIN_PASSWORD` to the HV Vercel project and
  redeploy - until then sign-in answers 503 and the queue stays closed (safe).
  P365 (same day): HV pre-push E2E started no server - fixed, 15/15.
- **DONE 2026-11-12: HV `/api/tts` was callable by anyone (P366 2026-11-04, P411).**
  Cross-origin 403, 30 calls per caller per 10 min per instance (429), voice from
  `lang` only; the 600-char cap was already there. **DONE 2026-11-12 (P411):** the
  30-per-10-min quota is counted in Supabase `rate_counters` across all instances; memory is the fallback.
- **Listen for Bukhari #7536 PUBLISHED 2026-11-26** (operator «да»; 4 clips from the reel takes, TJ with шитобон; index 167).
- **DONE 2026-11-25 (operator approved each): Partial matns in the library.** Bukhari #6019 (all four clauses), #1419 (the question + `do not delay until the throat`), #10 (the muhajir clause) completed in all languages; Stage 3 pass on all four after A's notes (TJ `Пурсида шуд`; EN/UZ `stingy`/`бахил` for شحيح; RU past tense); P319 MATCH; matn_verified_at left for a reader (P265). **#10 TJ had the Muslim definition under `Муҳоҷир`** - fixed. Muslim #2588 was already full (published R226). Original note: Rows whose Arabic or translation is a
  fragment of a longer hadith, found while choosing sets and NOT yet checked
  against a Tier 1 page: Bukhari #6019 (neighbour + guest + speech - only the
  neighbour clause stored; to be done later in full, all four languages, via
  Stage 2/3), Bukhari #1419, Muslim #2588 (only "charity does not decrease wealth"; two more
  clauses), Bukhari #10 (the muhajir clause missing). A library-wide check needs
  the source page's matn element; the 2026-10-31 attempt counted page Urdu as
  matn and its numbers were not reported.
- **Tirmidhi #1987 - PUBLISHED 2026-11-11 (R230-R233, TG 249-252); library c8ffd22e.** Listen for #1987 and for Muslim #2588 PUBLISHED 2026-11-17 (8 clips, operator yes; why they were not published earlier was not traced).
- **DONE 2026-11-12: Scene tooling from #1987 (P402, P403 -> P412).** scripts/edit-still.ps1 (Kontext, sidecar
  in assets/still-prompts, mode kontext-edit); generate-image / generate-scene / edit-still refuse a -Name
  whose prefix is not the library's collection for that number (scripts/lib/SetName.ps1). History: (1) A repo script for a FLUX Kontext still edit
  (`fal-ai/flux-pro/kontext`, image_url + prompt, sidecar under assets/still-prompts); it ran once as
  out/explain-src/edit1987.ps1. (2) generate-image.ps1 and generate-scene.ps1 refusing a `-Name` whose
  prefix is not the set's collection (b Bukhari, m Muslim, t Tirmidhi, ad Abu Dawud, ij Ibn Majah).
- **Muslim #91 - PUBLISHED 2026-11-13 (R234-R237, TG 253-256); library 8474d16e.** UZ «оёғ кийими» ->
  «оёқ кийими» corrected in the DB at publish and TG 255's caption edited (P416). Listen for #91 waits for the
  operator's yes. The UZ narration was rendered from the uncorrected text - not re-checked for this word.
- **Bukhari #31 - PUBLISHED 2026-11-15 (R238-R241, TG 257-260); library c1e0da62.** Listen for #31 PUBLISHED
  2026-11-15 (4 clips; line found stale 2026-11-21). Listen for #91 PUBLISHED 2026-11-15 (4 clips).
- **Jami at-Tirmidhi #2518 (Leave What Makes You Doubt) - PUBLISHED 2026-12-20 (R422-R425, TG 547-550, YT 6RJguiS7ADw / wLMo0PLdvTk / N_kagFOyZYI / NC3j7pGwndg; IG+FB posted by the agent, TikTok and FB AI labels by the operator); library c25c197e, slug tirmidhi-2518. ZAD Semester 2 Hadith no. 17. text_uzbek_latin left empty (new Latin law, on command only); book field null (backfill later). Narrator Hasan ibn Ali now a key in refs.ts and narrator_ar.py. Remaining unused ZAD: 1, 4, 14, 16, 20 (4 and 20 have disputed grades). UZ narration word "yolgon" (written with initial yo) was checked in the transcript only; the operator listens.**
- **Sahih Muslim #15 (Will I Enter Paradise?) - PUBLISHED 2026-12-20 (R418-R421, TG 539-546, YT Jyo_0y-SyNk / uiA-eOSSUrw / rnf1LFPBtnw / DD332RrLJSc; IG+FB posted by the agent, TikTok and FB AI labels by the operator); library 283c029f. ZAD Semester 2 Hadith no. 5. Same number as Bukhari #15 (P497, P147): duplicate-index row needed; review-sheet.py stills and translate-candidates --row still number-keyed. Muslim #2733 (Umm ad-Darda) found but not staged; needs narrator key in lib/refs.ts and narrator_ar.py. text_uzbek_latin left empty (new Latin law, on command only); book field null (backfill later). Telegram: confirm the Comments button on TG 539-546.**
- **Sahih al-Bukhari #71 (understanding of the faith) - PUBLISHED 2026-12-18 (R414-R417, TG 531-538, YT fnTV2UEJoxE / 1XNNM4kQwSA / 6HPyR3jTx8Y / aNCIHk0n4Vw; TikTok and FB AI labels by the operator); library eaad1d83. ZAD Semester 2 Hadith no. 12. text_uzbek_latin left empty (new Latin law, on command only). Remaining unused ZAD after Muslim #15: 1, 4, 14, 16, 17, 20.**
- **Sahih Muslim #1054 (enough and content) - PUBLISHED 2026-12-18 (R410-R413, TG 527-530, YT Gra_NiSqxwA / h33LekxIQqQ / LH5CCbj2m58 / Vsu2FQ3o-Ag; TikTok and FB AI labels by the operator); library 1b5be561. ZAD Semester 2 Hadith no. 11. text_uzbek_latin left empty (new Latin law, on command only).**
- **Sahih Muslim #2742 (sweet and green world) - PUBLISHED 2026-12-18 (R406-R409, TG 520-526, YT tcdvXIRIbaM / y36wv0-WSNw / j1fSmqwxjrw / yO9PrN2sp_o; TikTok and FB AI labels by the operator); library 3abdb849. text_uzbek_latin left empty (new Latin law, on command only).**
- **Sahih al-Bukhari #5066 - PUBLISHED 2026-12-14 (R394-R397, TG 500-507 (video + full-text reply per language), YT RICBhoLHDqQ / Nhk4pqdaCWI / qPlvpICAru8 / DRF98NleqwE, TikTok and FB AI labels by the operator from the phone); library 34f1a6df. Listen for #5066 PUBLISHED 2026-12-15 (4 clips, index 251). matn_verified_at not set (audit 2026-12-15, report-only). Next: ZAD no. 8.** FIXED 2026-12-15 (P489): publish-js.py focuses the YouTube title through the DOM; worked on all four #2285 uploads.
- **Sahih Muslim #233 - PUBLISHED 2026-12-13 (R390-R393, TG 496-499, YT LKTe-LYiPSY / 3O_vVwWTrY8 / 7bPzwIJ9PI4 / CFPF8_y3a8Y, TikTok all four from the phone, FB AI label from the FB app); library 43d8103b. Next: ZAD no. 7.**
- **Sahih Muslim #2822 - PUBLISHED 2026-12-12 (R386-R389, TG 492-495, YT 3xDmigy_YuE / I1mH_Shee2I / xwaGu5GZygw / s6oj9NCQG_A, TikTok all four from the phone, FB AI label to set); library 130f7f1a. Next: ZAD no. 6, Muslim #233.**
- **Sahih al-Bukhari #7512 - PUBLISHED 2026-12-12 (R382-R385, TG 484-491, YT KzUATgDbOms / 0Eow16YW230 / CJHAEE56k64 / Ie50nmrMx-4, TikTok all four from the phone, FB AI label to set); library c9f08106. Next: ZAD no. 10, Muslim #2822.**
- **Sahih al-Bukhari #6416 - PUBLISHED 2026-12-11 (R378-R381, TG 476-483, YT DwvnfdA0YtE / asRnhJgfNY4 / NmbiPU3NMtM / fbR9A7Ihwp0, TikTok all four from the phone, FB AI label set); library ab484d0f.**
- **Musnad Ahmad #6576 - PUBLISHED 2026-12-11 (R374-R377, TG 464-471, YT o2_KOVq6mUk / vc6moSuIiO4 / of24Rh64Pqw / fX1nIkYH7yA, TikTok all four from the phone); library fd509542. Facebook AI label set by the operator (FB app: reel -> Edit video -> AI label on).**
- **Bukhari #7563 - PUBLISHED 2026-12-10 (R370-R373, TG 460-463, YT y4Z_c1JOLwo / jyj1io3ssaw / Rw-FAgW9ciE / 6Ac93xVlATg, TikTok all four from the phone); library 7e877eee.**
- **DONE 2026-12-10: Tirmidhi #2616 two-row collision.** Row 690858b0 now holds the FULL matn (tohed + hadith-json mirror agree), four translations signed/applied, verify pass; excerpt row 9fe9a007 removed with the operator's approval (archived). verify-matn-number.py drops tohed's editorial 'سورة ... آية N' citations before matching (P478). matn_verified_at set 2026-12-11 after the operator read the full RU text and approved it. Too long for a 60 s reel - goes to hadithreels.com as a full page (operator rule 2026-12-11).
- **Bukhari #1469 - PUBLISHED 2026-12-10 (R366-R369, TG 452-459, YT d0_qPfie2xM / QgwLiUJKn3I / fhKWRsqOeAE / uHuRFNmgFzc, TikTok all four from the phone); library 5ccdd3a6, excerpt row removed (P474). Scene idea kept: hospital waiting room (b1469-today stills) for an illness/loss hadith.**
- **Bukhari #1419 - PUBLISHED 2026-12-09 (R362-R365, TG 444-451, YT dRN_MLXwLME / EFCEXeYqNw4 / 88mAAvRcGQs / dOU1VN6-8lE, TikTok all four from the phone); library e70e6a3a.**
- **Bukhari #1145 - PUBLISHED 2026-12-08 (R358-R361, TG 436-443, YT svn5FRjkUa0 / WAiPCP2452o / eQX0Uphx0-c / FQnUsocgzuA); library bafac251.** TikTok posted from the phone 2026-12-09 (all four).
- **Muslim #2956 - PUBLISHED 2026-12-07 (R350-R353, TG 421-424); library 205337c1.** TG 421 (EN) doubled quotes (P471) corrected by the operator in Telegram 2026-12-07.
- **HV short «Rajab is the month of Allah» (fabricated) - PUBLISHED 2026-12-06 (R338-R341, TG 405-408).** generalise scripts/hv-short to any fabricated hadith - DONE 2026-12-09 (hv_short.py + shorts/<slug>.json); TikTok: PC uploads get no reach (P467) - post from the phone, or automate the phone (adb + scrcpy) if the operator sets it up; the 8 zero-view PC posts (#2699, #3197) were deleted and re-posted from the phone on 2026-12-06 - compare their views with the phone-posted HV short.
- **Muslim #2699 - PUBLISHED 2026-12-06 (R330-R333, TG 389-396); library b91dc905, full matn.** TikTok scheduled from TikTok Studio for 20:00 ET - compare views with phone uploads.
- **Muslim #2691 - PUBLISHED 2026-12-05 (R326-R329, TG 381-388); library 3dc5a3a5.** HadeethEnc explanation page a421ac3. TikTok posted by hand from the phone.
- **al-Bukhari #15 - PUBLISHED 2026-11-30 (R322-R325, TG 373-376); library 480b31c5.** TikTok posted by hand from the phone.
- **al-Bukhari #3435 - PUBLISHED 2026-11-28 (R318-R321, TG 365-372); library 29685204.** TikTok posted by hand from the phone.
- **al-Bukhari #6019 - PUBLISHED 2026-11-27 (R314-R317, TG 357-364); library 0258a8cd.** TikTok posted by hand from the phone.
- **Muslim #2589 - PUBLISHED 2026-11-26 (R310-R313, TG 349-356); library c978f80c.** TikTok posted by hand from the phone.
- **al-Bukhari #5997 - PUBLISHED 2026-11-26 (R306-R309, TG 341-348); library 620cbbf4.** TikTok posted by hand from the phone.
- **al-Bukhari #7536 - PUBLISHED 2026-11-25 (R302-R305, TG 333-340); library bc0728b6.** TikTok posted by hand from the phone.
- **Tirmidhi #3479 - PUBLISHED 2026-11-25 (R298-R301, TG 329-332); library c0d58e8c.** No HadeethEnc
  explanation yet. Listen PUBLISHED 2026-11-25 (index 163). First set with the Al-Mudarris line (P433).
- **Bukhari #6306 - PUBLISHED 2026-11-24 (R294-R297, TG 321-328); library 1e8f5019.** Explanation page
  live. Listen PUBLISHED 2026-11-25 (with #3479, index 163). IG covers: operator to set from the phone.
- **Muslim #2631 - PUBLISHED 2026-11-23 (R290-R293, TG 317-320); library 961eb91b.** Explanation page
  live (AR/EN/RU/TJ). Listen PUBLISHED 2026-11-23 (4 clips, index 155).
- **Muslim #2664 - PUBLISHED 2026-11-23 (R286-R289, TG 309-316 video + full-text replies); library d2095e20.** Explanation page
  live (AR/EN/RU/UZ/TJ). Listen PUBLISHED 2026-11-23 (4 clips, index 151).
- **DONE 2026-11-25 (P441): ElevenLabs pronunciation dictionary (P440, 2026-11-25):** TJ dictionary live (давон, дастонатро: 0/3 and 2/3 plain -> 3/3 with). UZ next when a word breaks. TTS_INSTRUCTIONS are not sent since P102, so a
  mispronounced UZ/TJ word is fixed only by rewording. A PLS/alias dictionary on eleven_v4 could fix it without
  changing the text - check that v4 accepts one, then test on давон/вачаб.
- **DONE 2026-11-25 (P437): render-set.py aligns on a stale narration.mp3 after a re-narration** (#2664 UZ): the first render stops at the
  scene-length gate, the second passes. Concatenate story+moral in render-set before measuring.
- **Muslim #1048 - PUBLISHED 2026-11-23 (R282-R285, TG 305-308); library d9ad6c04.** Explanation page live (AR/EN/RU).
  Library RU matn corrected before narration. Listen PUBLISHED 2026-11-23 (4 clips, index 147).
- **Bukhari #5986 - PUBLISHED 2026-11-22 (R278-R281, TG 301-304); library 8b190018.** Explanation page live
  (AR/EN/RU/UZ/TJ). First set rendered with P426 (UZ and TJ lowered to -28 LUFS automatically). Listen for #5986
  PUBLISHED 2026-11-22 (4 clips, index 143).
- **Muslim #2592 - PUBLISHED 2026-11-19 (R274-R277, TG 297-300); library 855855d0.** Third set from the 2026-11-18
  refill (33 rows unused). Explanation page live (AR/EN/RU/TJ). TikTok covers checked in the posts list. Listen published
  2026-11-19 (4 clips, index 139).
- **DONE 2026-11-21 (P427): tidy-out.py kept archiving out/parse_platform.py** - now scripts/parse-platform.py. (a tool every set uses) as a one-off script. Move it into
  scripts/ or add it to KEEP_EXACT.
- **DONE 2026-11-22 (operator): library duplicates.** Removed Muslim #2609 (same hadith as Bukhari #6114, published
  R214-R217) and Bukhari #6682 (same words as #7563, which stays); their candidates set to rejected with the reason.
  Backup: out/_archive/library-removed/2026-11-22-2609-6682.json. Kept: Bukhari #1469 x2 and Tirmidhi #2616 x2 are
  different excerpts of one long hadith, not duplicates. #2616 grade settled 2026-11-23: both rows sahih (row 690858b0
  was hasan) - HadeethEnc 4303 sahih bi-majmu' turuqih, al-Albani Sahih at-Tirmidhi 2616, at-Tirmidhi hasan sahih. The
  longer Tabarani wording (with man aslama salima) is the one al-Albani weakened (Da'ifa 5436) - not this text.
- **Muslim #1914 - PUBLISHED 2026-11-19 (R270-R273, TG 293-296); library 411a7f60.** Second set from the 2026-11-18
  refill (34 rows unused). Explanation page live (AR/EN/RU). TikTok covers checked in the posts list. Listen published
  2026-11-19 (4 clips, index 135).
- **Bukhari #6116 - PUBLISHED 2026-11-19 (R266-R269, TG 289-292); library 45420bf4.** First set from the 2026-11-18
  library refill (35 rows unused). Explanation page live. Listen published 2026-11-19 (4 clips, index 131).
- **Bukhari #5090 - PUBLISHED 2026-11-18 (R262-R265, TG 285-288); library e60c8969.** Library row fixed first (Arabic
  missing «تربت يداك», EN «you will prosper»). Listen for #5090 PUBLISHED 2026-11-18 (4 clips).
- **DONE 2026-11-21 (P426, operator «да»): UZ bed level (2026-11-18):** render-set.py now brings every leg louder
  than -27 LUFS to -28 after it renders. the auto gain keeps UZ at a 15.7 dB voice-over-bed gap and Opa Johann reads ~5 dB
  louder than the other voices, so the UZ leg came out loud with the nasheed buried. #5090 UZ was re-rendered at
  gain 1.32 (gap 10 dB) and lowered 5 dB to -28.1 LUFS on the operator's ear. Proposed: a UZ gap target near
  RU/TJ and a final loudness match across the four legs. Operator to decide.
- **Muslim #1151 - PUBLISHED 2026-11-17 (R258-R261, TG 277-284); library 90701b8f.** Picked on the view analytics;
  first set with every language on scribe-srt.py (P422/P423), all eight clips on Kling 4.0. Listen for #1151 PUBLISHED
  2026-11-17 (4 clips).
- **Muslim #1510 - PUBLISHED 2026-11-17 (R254-R257, TG 273-276); library f9401679.** First set with UZ/TJ subtitles
  (P422) and on Kling 4.0 (P421). Listen for #1510 PUBLISHED 2026-11-17 (4 clips).
- **DONE 2026-11-17 (P423): scribe-srt.py for EN/RU** - operator approved; render-reel uses it for en/ru/uz/tj.
- **Muslim #105 - PUBLISHED 2026-11-17 (R250-R253, TG 269-272); library 2c56ebec.** Picked on the view analytics
  (stakes with a named consequence). Four made covers on every platform. Listen for #105 PUBLISHED 2026-11-17 (4 clips).
- **Bukhari #1521 - PUBLISHED 2026-11-16 (R246-R249, TG 265-268); library 9f2f905f.** Listen for #1521 PUBLISHED 2026-11-16 (4 clips). Four made covers on every platform.
- **Bukhari #6724 - PUBLISHED 2026-11-16 (R242-R245, TG 261-264); library 9b90e5b4.** Listen for #6724 PUBLISHED 2026-11-16 (4 clips). All four legs published to IG+FB, YouTube and TikTok by Playwright on the operator's PC.
- **Muslim #2564 - PUBLISHED 2026-11-09 (R222-R225, TG 240-243); library 8eeb6788.** Listen published (4).
- **Bukhari #6405 - PUBLISHED 2026-11-09 (R218-R221, TG 236-239); library f31cd2b7.** Next: Muslim #2564
  (EN rendered 2026-11-09, TG on the operator's command; RU/UZ/TJ to narrate and render). Listen for #6405 waits
  for the operator's yes.
- **Bukhari #6114 - PUBLISHED 2026-11-08 (R214-R217, TG 232-235); library 5d0fd935.** Next set: #6405
  (Kling running 2026-11-08).
- **Muslim #223 - PUBLISHED 2026-11-07 (R210-R213, TG 228-231).** Matn history below
  (completed 2026-11-02). m223-sadaqa shows a hand - do not reuse that clip.
- **Muslim #2581 - PUBLISHED 2026-11-06 (R206-R209, TG 220-227); library 9c2f2409.** The
  bankrupt. Near subject in the library: #2589 (backbiting) and #105 (the tale-bearer).
- **Muslim #2734 - PUBLISHED 2026-11-06 (R202-R205, TG 216-219).** History below.
- **Muslim #2747 - PUBLISHED 2026-11-02 (R178-R181, TG 188-195).**
  Dorar -> candidate c8d24303 -> library e7f5e920 (Book of Repentance), A/B 4/4
  pass/high, P306/P319 gate MATCH. TJ "маркаб" -> "шутур" at the operator's
  request (A/B pass). Published the same day at the operator's request, ahead
  of #2734 and #223.
- **DONE 2026-11-05: published fields corrected (P368, P371).** YouTube: " #Shorts" removed
  from the 8 titles by the operator. TikTok: no change needed - the no-Arabic rule was
  withdrawn (P371) after the operator showed the Arabic rendering correctly.
- **Bukhari #6675 - PUBLISHED 2026-11-05 (R194-R197, TG 208-211).** Third set from the
  triage. Same subject as #2654 (al-kaba'ir), 37 days later; the deliberate call the
  item below asks for has no record of being put to the operator before A/B (retro). Listen published.
- **Bukhari #5984 - PUBLISHED 2026-11-04 (R190-R193, TG 204-207).** Second set from the
  triage. A/B disagree on 'ties of kinship' settled from Muslim #2556 (operator approved).
  Next candidate checked (page + gate MATCH, no spend): Bukhari #6675 (four major sins) -
  overlaps the shipped #2654 / #6857 theme.
- **Bukhari #38 - PUBLISHED 2026-11-04 (R186-R189, TG 200-203).** First set from the
  library triage (out/_triage.json: 75 rows, 27 READY, 11 BLOCKED; skipped: Ibn Majah
  #4250 disputed grade, Tirmidhi #1987 fragment, Tirmidhi #2616 too long for a reel).
  RU matn corrected first (A/B 4/4). Next from the triage: full-hadith rows only.
- **Muslim #2749 - PUBLISHED 2026-11-03 (R182-R185, TG 196-199).** Dorar ->
  candidate 2c978c61 -> library a783064f (Book of Repentance), A/B 4/4 pass/high,
  P306/P319 gate MATCH ("ولجاء" at this number; HadeethEnc 5454 has "وجاء").
  matn_verified_at NULL - a human sets it. Muslim #2748 is the same meaning from
  Abu Ayyub (duplicate index).
- **DONE 2026-11-03: quote_missing is HIGH (P352, operator).** Every EN/RU render
  stops until the SRT quotes the matn - Whisper never emits quotation marks.
- **DONE 2026-11-02: `aswati-Heartfelt-Gratitude` out of rotation.** Operator chose
  removal over EN/RU only: registry `lanes: []`, file kept (P141), pick-nasheed no
  longer offers it. The two unpublished reels that carried it - muslim-2734 UZ and
  muslim-223 EN - re-rendered 2026-11-03 on `aswati-Rising-Hope` (trims 0.95 / 0.83,
  out/r_rebed.ps1), operator approved. Old renders kept as `-reel-hg.mp4`.
- **DONE 2026-11-17 (P422): UZ/TJ have subtitles and the subtitle gate** - scribe-srt.py writes them from
  our text with Scribe v3 timings; stt-validate.py runs on them. First set to ship with them: the next one.
- **DONE 2026-11-11 (P397): Tracker stats prose disagrees with itself** - both cells rewritten from
  the rows and gated by `audit-docs.py check_breakdowns()`.
- **DONE 2026-11-08: HV on Next.js 16.4.5** (P379, bd19198). Found on the way, all pre-existing:
  - **FIXED 2026-11-08 (P381) - HV admin queue got no new rows since 2026-05-11.** Live check PASSED 2026-11-08 21:57Z: the operator's analysis on hadithverifier.com landed in flagged_posts (fabricated, CRITICAL, 4 sources, analysis saved). /api/analyze inserts a `references`
    field; flagged_posts has `sources`, not `references`. supabase-js returns the error instead of
    throwing, so the try/catch never sees it. Fix: map to `sources` and check `{ error }`, with a test
    that the row lands. 2689 rows, newest 2026-05-11.
  - **FIXED 2026-11-08 (P382) - Google Analytics was absent from HV since 2026-05-01** (dc67176 rewrote app/layout.tsx without
    <GoogleAnalytics>); the CSP in next.config.js would also block googletagmanager. The 4 GA tests fail
    on main for this reason.
  - **FIXED 2026-11-08 (P383) - stale HV tests:** the queue tests now ask the server whether it is
    `next dev` (tests/fixtures/server-mode.ts) instead of assuming it from "localhost"; one BASE_URL
    default for all three specs; the voiceId TTS test (real ElevenLabs call) replaced.
  - **FIXED 2026-11-08 (P383) - hydration warning:** `suppressHydrationWarning` on <html>/<body>.
    Duplicate CSP `media-src` removed too.
  - **WATCH - HV `next dev` reload loop** (235 GET /, 2026-11-08, operator's browser): not reproduced
    in a clean browser (one navigation in 42 s). If it comes back, note the browser and extensions.
- **DONE 2026-12-09: npm audit fix (no --force).** 6 prod advisories (cross-spawn critical, ws high via @remotion/renderer, terser moderate) -> `npm audit --omit=dev` 0. Lock only: remotion 4.0.540 -> 4.0.549, transitive playwright-core 1.64 -> 1.66 (@playwright/test stays 1.65.0). tsc clean, remotion compositions list, pytest 358 passed, Playwright suite 50 passed / 4 skipped, overlay chromium launches.
- **DONE 2026-11-03: Next.js November security release.** HR next 16.2.6 -> 16.4.5
  (published 2026-11-03, seven medium advisories; no 16.2.x backport), eslint-config-next
  the same; npm audit fix (no --force) -> prod audit 0 vulnerabilities (was 12: remotion's
  zod, postcss, ws, fast-uri, extract-zip, browserslist). 16 moderate remain in eslint
  dev deps (minimatch), fix needs --force - left. tsc, build, 95 tests green. The local
  dev server (3002) must be restarted to run on 16.4.5.
- **DONE 2026-11-03: @anthropic-ai/sdk 0.95.2 -> 1.4.0** (API version 2026-10-21). tsc and build
  green; a one-message probe through 1.4.0 (new Anthropic({ apiKey }), content found by type)
  returned "OK". .env.local holds ANTHROPIC_API_KEY only, so 1.x's both-credentials TypeError
  cannot fire. Was: Only
  app/api/generate-reel/route.ts and scripts/translate-tajik.ts use the SDK; neither sends
  temperature/top_p/top_k or Text Completions. The Python scripts call the API over raw
  HTTP with their own anthropic-version and are not affected.
- **DONE 2026-11-03: HV next 14.2.5 -> 14.2.35** (HV e813e1b) + npm audit fix (no --force):
  production audit 6 (5 high, 1 critical) -> 2 (1 high, 1 critical).
- **DONE 2026-11-08 (bd19198, found stale 2026-11-11): HV -> Next 16 migration.** HV and HR both on
  next 16.4.5 / React 19.2.4; `npm audit --omit=dev` 0 in both. The text below is the history.
  Was: The two advisories left - next itself (critical among
  them: RSC deserialization DoS, rewrites request smuggling, image-optimizer DoS) and its
  bundled postcss - are fixed only in Next 15/16; npm offers only --force to next@16.4.5.
  A major migration (React 18 -> 19, App Router changes) with its own test pass, not a
  dependency bump. HV has no middleware and runs on Vercel, which narrows but does not
  close the exposure.
- **DONE 2026-11-03: per-set out/ scripts moved into scripts/ (operator's item 2).** mix-gap.py,
  tg-post-set.py, register-clips.py, render-set.py, approve-candidate.py, make-drafts.py, and
  Dorar narrators arriving as NARRATORS keys (narrator_ar.py). Each checked against the
  set it replaces (muslim-2749 / 2747 numbers, ids and drafts reproduced exactly). Still by
  hand, on purpose: the SRT fix (the review IS the point), stills and motion prompts.
- **DONE 2026-11-03 (turbopackIgnore on the path.resolve; build clean): Build warning, telegram/post route:** `path.resolve(root, videoPath)` makes Next trace
  the whole project into the server output. ("HR is not deployed" was wrong - see the Sol audit section, 2026-11-04.)
- ~~**HV has no `/api/health` route**~~ - **BUILT 2026-10-22 (P291).** Live and
  returning `{"status":"ok","db":"reachable","ms":197}`. It confirms Supabase
  answered, not merely that the deployment is serving, and reports no
  environment detail. `CLAUDE.md` step 4 points at it again.
- ~~**`/api/test` is a public debug endpoint**~~ - **REMOVED 2026-10-22
  (P291).** Returns 404. It had exposed `hasSlack` and the first 30 characters
  of `SLACK_WEBHOOK_URL` - short of the token, so no credential, but an
  unauthenticated debug surface on a production domain.
- **#2999 CLOSED 2026-10-18 (`350d71b`, P268-P270)** - internally clipped: three clauses cut from the middle
  and end (`وَلَيْسَ ذَاكَ لِأَحَدٍ إِلَّا لِلْمُؤْمِنِ`, and `فَكَانَ خَيْرًا لَهُ`
  after BOTH `شَكَرَ` and `صَبَرَ`). Stamped 2026-09-04. Needs the same
  treatment as #1151.
- **DONE 2026-11-12 (P413, migration applied: 51 screened, all hashed): stale screening stamps.** A trigger clears
  `matn_screened_at` when text_arabic changes without it and stores `matn_screened_sha256`
  (supabase/migrations/20261112_matn_screened_binding.sql). History: Nothing linked `matn_screened_at` to the
  text it screened, so an `UPDATE text_arabic` leaves it attesting to a string
  that is gone - #8, #1520 and #1894 all carried a Sept 5 stamp for Arabic
  replaced this morning. Fix: store a hash of the screened text and flag any
  row whose current text does not match. NOT BUILT.
- **CLOSED 2026-10-30: OPEN_ITEMS is cross-referenced at render time (P321).**
  `render-reel.ps1` STEP 0 greps this file for the hadith number it already
  derives for the P319 gate, and prints every matching line as a NOTE. Warn-only
  and never blocking: most open items are not defects in the row, and blocking
  on them would train the operator to look past the message. Proven against
  #5185, where it prints the lines that were sat on all evening, and against a
  number this file does not mention, where it says so.
- **DONE 2026-11-11 (P400): No gate reads the S/M seam (P315).** `lint-content.py check_seam()` now warns. Original note: `lint-content.py` fires
  `duplicate-block` only when two blocks are IDENTICAL, so a moral that repeats
  the STORY'S CLOSING SENTENCE passes clean - and then gets burned into a
  subtitle. On R158 cue 6 read "So treat women well. Treat women well.", which
  also merged the Prophet's words with ours. `stt-validate.py` cannot catch it
  either: it compares the SRT against the draft, so a faithful rendering of a bad
  draft scores 1.000. The check that would work is mechanical - compare the last
  sentence of S against the first sentence of M per language and flag a shared
  clause - and it belongs in `lint-content.py` beside the existing structural
  checks. Until it exists, read the seam by hand on every leg.
- **CLOSED 2026-10-31 (P333): `@playwright/test` 1.60.0 -> 1.64.1, pinned exact;
  `ci.yml` unpinned to `ubuntu-latest`.** Done as this item asked - its own
  session, its own push. Baseline 30/30 on 1.60.0, 30/30 on 1.64.1, `tsc` clean.
  The acceptance command above was run as written and without `--with-deps`:
  both exit 0 and print real `linux64` URLs. The predicted chromium revision
  1248 is the one that downloaded. First CI run on the new label is the push
  that carried this - if it is red, revert `runs-on` before anything else.
- 2026-10-28 — R154—R157 shipped, Sahih al-Bukhari #3559, four languages,
  four platforms each. The set REPLACED two already-published reels: the
  library row cited Bukhari #3559 while storing a different hadith's matn, and
  because the words were in the narration and the burned subtitles no caption
  edit could reach them, so all eight posts were deleted and all four languages
  reproduced. P306—P310 recorded, plus a P306 addendum. The screening note that
  had cleared this hadith described a source page that does not exist and has
  been replaced in the tracker.
- 2026-10-28 — Telegram publishing automated. `/api/telegram/post` gained a
  `sendVideo` path that uploads the reel itself, guards the repo boundary and
  the 1024-character video-caption cap, and no longer double-appends the Arabic
  line; `scripts/post-telegram.py --lang <l> --slug <s>` posts a rendered reel
  in one command, with `--dry-run`. Deliberately NOT wired into
  `render-reel.ps1`: the project's rule is human approval before every publish,
  so what changed is the cost of deciding, not the decision. STILL BLOCKED on
  `TELEGRAM_ALERT_BOT_TOKEN` and `TELEGRAM_CHANNEL_CHAT_ID`, which exist in
  Vercel and not in `.env.local`; pulling them needs `vercel login`, which is
  interactive.
- 2026-10-10 — P213 closed. `lint-content.py` now flags an abbreviated
  companion honorific in a NARRATED block (S or M). A check, not an
  expansion: (RA) is gender-neutral written and gendered spoken, so
  cleanForTTS cannot resolve it and the draft must. Verified on the real
  R118 defect, on the spelled-out form, on an abbreviation confined to H
  and C, and on the Russian «(р.а.)».
- 2026-10-10 — P210 and P211 fixed; R118—R121 shipped, Tirmidhi #3895,
  four languages, four platforms each.
- 2026-10-09 — Tirmidhi #1899 reviewed and cleared. The Tajik was never
  wrong; the diacritic check is a heuristic and that sentence legitimately has
  none of ӣүҳқғҷ. The actual defect was EN and RU rendering الوالد as
  “parent” against FATHER in the Arabic, Uzbek and Tajik — now aligned.
- 2026-10-09 — P197 closed. `audit-assets.py --names` built, and all three
  misnamed sets renamed: b2628->m2628, b4248->ij4248, b4251->ij4251. 17 files,
  11 registry keys, 18 tracker lines; three prose lines left alone on purpose.
- 2026-10-09 — duplicate-number check added to audit-library.py; it found
  Tirmidhi #2616 and Bukhari #1469 doubled on first run, confirming what an
  earlier session had recorded and OPEN_ITEMS carried as unverified. Both are
  now rows in the tracker's duplicate-check index.
- 2026-10-09 — P200 fixed: `scripts/restore-srt-casing.py`, wired into
  render-reel.ps1 ahead of the validator.
- 2026-10-05 — R110—R113 shipped, Sahih Muslim #2759, four languages, four
  platforms each.
- 2026-10-05 — P199 generator rules 21—22 and the `quote-addition` lint check.
- 2026-10-05 — P201 per-reel nasheed sidecar.
- 2026-10-05 — eight Aswati beds registered; adults-eligible beds 9 -> 17.
- 2026-10-04 — P198 FLUX 2 adopted as the stills default.
- **DONE 2026-12-23: Russian matns audited for meaning** - all 122 library rows covered: 99 by the 11-01 and 11-25 audits, 23 later rows by A/B on their candidates. History: #6412's row read "Две блага,
  которыми пренебрегают" - wrong gender, and "neglect" for maghbun (loss).
  Corrected 2026-11-01. `audit-library.py` checks script and form, not sense.
  Library-wide RU-vs-Arabic pass run 2026-11-01 (72 rows, 8 findings). Fixed by
  id the same day after A/B (Sonnet 5 + GPT-6.1 Sol, 16/16 pass,
  `out/proposed-ru-fix-1101.json`) and the operator's Stage 4:
  - #1419 (unpublished) RU, UZ, TJ - all three had added "the best charity"
    from the question and dropped "fearing poverty and hoping for wealth"
    (HadeethEnc 4252). UZ Latin re-derived. The stored matn is still the
    partial one (see above).
  - **Published, corrected after release - the posts keep the old text:**
    #574 all four languages, the gloss "(Fajr and Asr)" removed from the
    matn (it is the translator's note, cf. HadeethEnc 4198); #1773 RU grammar
    ("искупление того", "принятому хаджу"); #6423 RU construction ("Ни один
    раб не явится ... без того, чтобы Аллах не запретил").
  - Kept: #6009 (P271). Tirmidhi #1987 full Arabic restored 2026-11-10 and published 2026-11-11 (R230-R233). Since closed:
    Musnad Ahmad #7936 was retired 2026-11-25.
- **Sahih al-Bukhari #6094 - PUBLISHED 2026-12-23 (R450-R453, TG 593-600, YT LG4y6VFtWS4 / ffLiWLQQ4QE / 1WAhqqMBiFM / -m2rmYeDhv0; IG+FB by the agent; TikTok posted and FB AI label set by the operator 2026-12-23); library 6a3c86ba, slug bukhari-6094. Next reel number: R454. Muslim #2607 stays in candidates as the parallel (do not publish separately). Library rows #99, #6056, Muslim #28 and #6064 look unused but repeat published hadiths.**
- **CLOSED 2026-12-24 - Library meaning audit 2026-11-25** (all findings fixed or kept by the operator) (verify-candidates --library, 87 rows not yet verified: 69 pass, 16 disagree, 2 fail; out/audit-meaning-findings.txt).
  - DONE: **Musnad Ahmad #7936 RETIRED** - not at Ahmad 7936; the text is al-Tabarani 7/138 (6613) via Sakhbara al-Azdi, graded weak (al-Dimyati, al-Mundhiri, al-Haythami: a matruk narrator), and all four translations added `Blessed is he`. Row deleted with operator approval; full copy in library-retired/ahmad-7936.json.
  - DONE: **Musnad Ahmad #6576** - matn completed (`he mentioned the prayer one day` + the second half), grade sahih -> hasan (Darussalam: isnaduhu hasan); Stage 3 pass, P319 MATCH.
  - DONE (operator approved; Stage 3 pass; #1488 Listen re-narrated from the new text and republished, 4 clips, Scribe-checked `to Him` in every language; index 163): Abu Dawud #1488 omits `إليه` (raises his hands **to Him**) in all languages; Tirmidhi #1956 omits `لك` (charity **for you**).
  - KEPT (operator confirmed 2026-11-26): Bukhari #6938 `ألا تقولوه` as `do you not consider` (Hijazi قال = ظن); one-model interpretive notes on #1417, #1521, #2963, #4248, #5027, #2396, #2699, #527, #5984, #6009.
- **DONE 2026-12-24 (P508): YouTube through publish-run.mjs ran live.** All 4 Shorts of Muslim #2733 published. Google asked "Verify it's you" at the first upload; the operator ran `--verify`, entered the password, and the rerun published.
- **Sahih Muslim #2733 - PUBLISHED 2026-12-24 (R458-R461, TG 605-612, YT 4ta3SVwbkvg / gbvQ0mrLU7w / 8rPTfit0QM0 / Qky3quyWf88, IG+FB by publish-run.mjs, FB AI labels set; TikTok posted by the operator); library beff32fe, slug muslim-2733. Next reel number: R462.**
- **Sahih al-Bukhari #6491 - PUBLISHED 2026-12-25 (R462-R465, TG 613-620, YT Cvzm8ZdPNU4 / 83jevWphppg / _iPTb67bl88 / kGKHAG7yM7A, IG+FB by publish-run.mjs; FB AI labels set and seen on all four reel pages; TikTok posted by the operator); library 25e0f624, slug bukhari-6491. Next reel number: R466.**
- **Sahih al-Bukhari #6005 (Care for an Orphan) - PUBLISHED 2026-12-26 (R470-R473, TG 630-633, IG+FB and YT by publish-run.mjs, FB AI labels checked; TikTok by the operator); library 29beffdb, slug bukhari-6005. Next reel number: R474.**
- **Sahih Muslim #102 (Whoever Cheats Is Not of Us) - PUBLISHED 2026-12-25 (R466-R469, TG 621-629, YT Hhpof8w4K4Q / kaX9fWcccMY / xC9d-Bv_-4k / nWHAoOijvFM, IG+FB by publish-run.mjs; TikTok by the operator); library 1abab506, slug muslim-102. FB AI badge seen on EN and RU 2026-12-26 (P513 closed).**
- **Sahih al-Bukhari #528 (A River at Your Door) - PUBLISHED 2026-12-26 (R474-R477, TG 634-641, YT yj7jnLy94tU / 0HFNwxdeR4o / 7UqfeTWnpOw / j790sEopxQ0, IG+FB by publish-run.mjs; TikTok by the operator); library babbe107, slug bukhari-528. HadeethEnc 4968. FB AI badge seen on all four (2026-12-26).**
- **Sahih al-Bukhari #2078 (The Merchant Who Pardoned) - PUBLISHED 2026-12-27 (R478-R481, TG 642-645, YT 6zbQR9lES5M / 28qN16RhPMI / _uBq5NpCoXc / ycZ3O7XhlsU, IG+FB by publish-run.mjs; TikTok by the operator); library 64bebff8, slug bukhari-2078. No HadeethEnc explanation. FB reels EN 1372775554917099, RU 2718051911991835, UZ 1171284012351611, TJ 1832850131312962: check the AI badge on UZ and TJ.**
- **Sahih Muslim #2569 (I Was Ill and You Did Not Visit Me) - PUBLISHED 2026-12-27 (R482-R485, TG 646-653, YT BVPDXMHsRAo / PikYV2dtams / r6SXRWDFTzs / J5abLZcg4jk, IG+FB by publish-run.mjs; TikTok by the operator); library 529f06eb, slug muslim-2569. No HadeethEnc explanation. FB AI badge: check EN 1510471184512309 and RU 30347542934936376; #2078 UZ 1171284012351611 and TJ 1832850131312962 still show none (label is on). translate-candidates.py calls the paid API even without --commit. Scribe word check landed (P518); add a word to tts/heard-words.json when one is caught by ear. Next reel: R486.**
- **Sahih al-Bukhari #6015 (The Rights of the Neighbor) - PUBLISHED 2026-12-28 (R486-R489, TG 654-657, YT emv3mc-hALM / 8Fv4MvJRtfs / GacJchRH5Bo / ySN79rDycEE, IG+FB by publish-run.mjs; FB AI labels set and seen on all four; TikTok posted by the operator); library 0da2f472, slug bukhari-6015. HadeethEnc: variant match 4965, not attached. Next reel: R490.**
- **Sahih al-Bukhari #6465 (The Most Beloved Deeds) - PUBLISHED 2026-12-28 (R490-R493, TG 658-661, YT PdfLDL96j7I / yGRhL_IAWWY / MS5nhCnZQco / 7Q7aBBtgu90, IG+FB by publish-run.mjs; FB AI labels set on all four, badge seen on EN, UZ, TJ, not yet on RU 2736401620145786; TikTok by the operator); library 94e3a984, slug bukhari-6465. Next reel: R494.**
- **Sahih al-Bukhari #2449 (Ask Pardon Today) - PUBLISHED 2026-12-29 (R494-R497, TG 662-669 (video + full-text reply per language), YT nXQ7hwlyfRA / 3xp0ybE6phA / t95Gs8Qvrf4 / qqVlrbGUhQc, no claims; IG+FB by publish-run.mjs; TikTok by the operator); library 224856b1, slug bukhari-2449. Next reel: R498.**
- **Sahih al-Bukhari #33 (Three Signs of a Hypocrite) - PUBLISHED 2026-12-29 (R498-R501, TG 670-673, YT B-QSjFG-rxA / jNGvaKf4TvU / z7r8-3EfW9g / YzX8nuEKYPM, no claims; IG+FB by publish-run.mjs; TikTok by the operator); library 71d9a29d, slug bukhari-33. Explanation page: HadeethEnc 65123, Arabic only. Next reel: R502.**
- **Sahih al-Bukhari #6000 (A Hundred Parts of Mercy) - PUBLISHED 2026-12-30 (R502-R505, TG 674-681 (video + full-text reply per language), YT Pvq4IenvqMs / 5EQD_GpRrJ8 / r_K18juFKCE / Mlk3QfRbgPU, no claims; IG+FB by publish-run.mjs; TikTok by the operator); library 3cbb2111, slug bukhari-6000. Next reel: R506.**
- **Sahih al-Bukhari #2072 (Food from the Work of Your Own Hand) - PUBLISHED 2026-12-30 (R506-R509, TG 682-685, YT a2Y1cHSn-To / pvMgY-kghR4 / 9FeC0gD5OW8 / sRKGwanrvtE, no claims; IG+FB by publish-run.mjs; TikTok by the operator); library 46c94668, slug bukhari-2072. Next reel: R510.**
- **Sahih al-Bukhari #2554 (Every One of You Is a Shepherd) - PUBLISHED 2026-12-31 (R510-R513, TG 686-693, YT xxJw8EhJ18U / u-hEqzuOQ88 / PuEkKfHZqS8 / EetEMRrIpmc, no notices; IG+FB by publish-run.mjs, AI badge seen on all four; TikTok by the operator); library f6da7138, slug bukhari-2554.**
- **Sahih al-Bukhari #2441 (Allah Conceals and Forgives) - PUBLISHED 2027-01-01 (R518-R521, TG 698-705, YT -VAHJSAiFMM / BEgxClDVyJM / Kd-atGQS5OE / YKcWu8M1Pc4, no notices; IG+FB by publish-run.mjs, FB AI badge seen on all four: EN 1603517384960030, RU 1617435633522300, UZ 1899431441252210, TJ 1083279768130842; TikTok by the operator); library 3d20dc07, slug bukhari-2441.**
- **Sahih al-Bukhari #6077 (The Better One Says Salam First) - PUBLISHED 2026-12-31 (R514-R517, TG 694-697, YT Wk7We3nV_yY / mbo0ASfBff8 / zIqNXg4V6-k / a-5ZgFm9JGw, no notices; IG+FB by publish-run.mjs, FB AI badge seen on all four: EN 2007001193615385, RU 1894800731650617, UZ 1864583781519183, TJ 1532746918783131; TikTok by the operator); library b5065495, slug bukhari-6077.**
- **Sahih al-Bukhari #6407 (Like the Living and the Dead) - PUBLISHED 2027-01-01 (R522-R525, TG 706-709, YT PeZdZspmBnA / T1p7jfFGi2E / 5OZHUlDbW0c / yaWgo_rYh9s, no notices; IG+FB by publish-run.mjs, FB AI badge seen on all four: EN 2117115742992176, RU 1188699166850845, UZ 1903872834829434, TJ 1023864370387666; TikTok by the operator); library 78efa4e6, slug bukhari-6407. Next reel: R526.**
- **Sahih al-Bukhari #6488 (Nearer Than Your Sandal Strap) - PUBLISHED 2027-01-01 (R526-R529, TG 710-713, YT -b52c1r2DRI / jaxaRSodxlw / fPFKwVoiHwk / h6ISOO-zYUw, no claims; IG+FB by publish-run.mjs, FB AI badge seen on all four: EN 1084737451312423, RU 2076164106403699, UZ 2248357559398341, TJ 2626231344537314; TikTok by the operator); library e6046872, slug bukhari-6488. Next reel: R530.**
- **Sahih al-Bukhari #6478 (One Word Without Thinking) - PUBLISHED 2027-01-01 (R530-R533, TG 714-721, YT i2t0gpSd5kI / CIHBvJIawj8 / Ikw_TmMkedo / Lw84SQGUnZI, no notices; IG+FB by publish-run.mjs, FB AI badge seen on all four: EN 2519075065568561, RU 1541911974483099, UZ 1165986786440027, TJ 1210322814808459; TikTok by the operator); library 5bb8b9ec, slug bukhari-6478.**
- **HV short hv-rajab-27 (27th night of Rajab) - PUBLISHED 2027-01-02 (R534-R537, TG 722-729, YT Ofi_1Hb75FA / 1pXkB2gr7_s / aSN9NRYgLCw / E8BRheG24Y4; IG+FB, FB AI badge seen on all four: EN 1704875514506979, RU 1509485967918359, UZ 1072077229270277, TJ 3384519378423125; TikTok by the operator).**
