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
2027-01-01 08:46 ET - daily cross-check
audit: doc audit: 521 reels, pattern frontier P536, newest reel row 2027-01-01 (R518-R521), 0 days old - exit 0, no drift
comments digest: ran 07:50 ET, succeeded; out/comments-2027-01-01.json written, then moved to out/_archive/misc by today's tidy
comments digest: out/views/comments-triage.json MISSING - no counts, waiting list or disputes available to this run
views report: 2026-12-31 (1 day old), all sources ok; growth TG +30, YT +21265, TT +167, IG +647, FB +544; best UZ, worst EN
tool review: Last checked 2026-12-26, Next due 2027-01-02 (tomorrow); next run tonight 18:41 ET - pushes block if it fails
CI HR: run 722 success, c8c163e (= HEAD)
CI HV: run 255 success, beae955 (= HEAD); auto-fix agent run 9 skipped, no failure to act on
patterns: HR frontier P536; HV's fix_patterns.md already holds two higher numbers with one gap - next free number is in today's email; no collision above 500
HV: uncommitted .gitignore, AGENTS.md, next-env.d.ts - another chat's work, left untouched
HV: a stale .git/objects/maintenance.lock is left behind (git fetch warning)
fixed this run: nothing - audit clean and no stale number, date, version or id proven
needs Farhod: 1) why comments-triage.json was not written; 2) the tidy moved comments-<date>.json out of out/, so the next digest loses its baseline
<!-- STATUS:END -->
