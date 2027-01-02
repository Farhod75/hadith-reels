# Agent status

One page where the scheduled tasks meet. Written by "Doc drift check" once a day (23:19 ET) from the results of
the other tasks; other tasks and chats read it and do not edit it. Each run replaces the block below.
This repo is public: no comment authors, no comment text, no personal data here.

## Who writes what

| Task | When (ET) | Leaves its result in | May change in git |
|---|---|---|---|
| HR comments daily digest | daily 7:47 | `out/comments-<date>.json`, `out/views/comments-triage.json` | nothing |
| Doc drift check | daily 23:19 | this file, email | this file; stale numbers, dates and ids in docs of HR and HV |
| Views report | every 2 days 12:43 | `out/views/<date>-report.md` | nothing |
| HR weekly tool review | Friday 18:41 | `self_upskilling.md`, email | `self_upskilling.md` only |

Never changed by a task: hadith text, translations, grades, narrators, rules, code, tests, tracker rows,
pattern bodies, and the Last checked / Next due dates outside a real tool review.

<!-- STATUS:BEGIN -->
2027-01-01 23:19 ET - daily cross-check
audit: doc audit: 533 reels, pattern frontier P542, newest reel row 2027-01-01 (R518-R533), 1 day old - exit 0, no drift
comments digest: ran 07:50 ET, succeeded; out/comments-2027-01-01.json written (37 items: YT 9, TT 14, IG 14, none answered)
comments digest: out/views/comments-triage.json MISSING for the 2nd day - no counts, waiting list or disputes for this run
comments digest: its own note says no previous comments-*.json was found to diff against, so those 37 are not all new
views report: 2027-01-01 (same day), all sources ok; growth TG +13, YT +6549, TT +386, IG +1433, FB +1388; best UZ 6996, worst EN 731
tool review: ran 18:41 ET; Last checked 2027-01-01, Next due 2027-01-08 - pushes not blocked
CI HR: run 735 success, 3130ce7 (= HEAD)
CI HV: run 256 success, 40bfeba (= HEAD); auto-fix agent run 10 skipped, no failure to act on
patterns: HR frontier P542 is now past HV's highest (P540); no collision above 500; next free number is in today's email
cross-check: views CSV ends at R525 - R526-R533 went out 19:44 and 22:41 ET, after the 12:43 ET collection, so not a gap
HV: uncommitted .gitignore, AGENTS.md, next-env.d.ts - another chat's work, left untouched
repos: stale .git/objects/maintenance.lock in both (HV's dated 2027-01-01 13:46) - harmless, not removed by this task
fixed this run: nothing - audit clean and no stale number, date, version or id proven
needs Farhod: 1) comments-triage.json still not written by the digest; 2) today's digest ran without a baseline
<!-- STATUS:END -->
