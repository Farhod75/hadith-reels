#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
translate-candidates.py - Stage 2 of the sourcing pipeline.

Reads hadith_candidates at status='deduped', translates the ARABIC MATN into
EN / RU / UZ-Cyrillic / TJ, and writes the result back with per-field
provenance. Dry-run by default (P519): lists what would be translated, makes no
model call and writes no file. --translate (paid) proposes to a JSON file for
human reading; the DB is written only with --commit.

WHY FROM THE ARABIC, ALWAYS
  P075 built the current Tajik column by translating text_uzbek -> text_tajik.
  That is a translation of a translation, and its errors compound: «Неки» for
  «Некӣ» (R037) and the P050 Russian-fallback class both live downstream of it.
  Guardrail G3 requires native Tajik generated from the matn. This script will
  refuse to translate a candidate that has no text_arabic rather than fall back
  to another language column.

WHAT IT DOES NOT DO
  It does not verify. Stage 3 does that, with two independent passes, and the
  design (D2) requires pass B to be a DIFFERENT model from the one used here -
  a model must not be the sole verifier of its own output.
  It does not fill text_uzbek_latin. That is derived from the canonical
  Cyrillic by scripts/lib/uzbek-translit.ts (deriveBothScripts), which is
  already tested for okina vs tutuq and apostrophe folding. Reimplementing it
  in Python would produce a second, subtly different set of okina bugs.
  It does not promote. Stage 5 does that, after the human gate.

USAGE
  python scripts/translate-candidates.py                    # dry run: the plan only, free
  python scripts/translate-candidates.py --row 527 --translate   # PAID: proposals to JSON
  python scripts/translate-candidates.py --row 527          # one hadith_number
  python scripts/translate-candidates.py --lang tj          # one language
  python scripts/translate-candidates.py --limit 10         # D5 batch size
  python scripts/translate-candidates.py --commit           # write to DB
  python scripts/translate-candidates.py --sign             # P219: sign the review
  python scripts/translate-candidates.py --apply --commit   # ship the signed file

  Review out/candidate-translations.json before ever passing --commit.

Requires in .env.local:
  NEXT_PUBLIC_SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY, ANTHROPIC_API_KEY
"""

import argparse
import datetime as dt
import hashlib
import json
import os
import shutil
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

MODEL = 'claude-sonnet-5'
MAX_TOKENS = 1500
ANTHROPIC_URL = 'https://api.anthropic.com/v1/messages'
ANTHROPIC_VERSION = '2023-06-01'

OUT_PATH = os.path.join('out', 'candidate-translations.json')
REVIEW_PATH = os.path.join('out', 'candidate-translations.reviewed.json')
# P408 (Sol R4): every proposal and every review signature also kept per run in
# verify-runs/ (tracked in git), beside verify-candidates' verdicts. out/ is
# overwritten by the next run and never committed.
RUNS_DIR = 'verify-runs'


def keep_run_copy(src, prefix):
    """Copy src to verify-runs/<prefix>-<UTC stamp>.json; returns the new path."""
    stamp = dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    os.makedirs(RUNS_DIR, exist_ok=True)
    dst = os.path.join(RUNS_DIR, f'{prefix}-{stamp}.json')
    shutil.copyfile(src, dst)
    return dst

# P234: statuses that record a HUMAN RULING rather than a position in the
# pipeline. --apply never overwrites one. Bukhari #3435 sits at needs_human
# permanently by decision (the على ما كان من العمل clause, see OPEN_ITEMS), and
# a one-field Tajik correction silently promoted it to 'translated'.
TERMINAL_STATUS = ('needs_human', 'rejected', 'promoted')

URL_KEYS = ('NEXT_PUBLIC_SUPABASE_URL', 'SUPABASE_URL')
SERVICE_KEYS = ('SUPABASE_SERVICE_ROLE_KEY', 'SUPABASE_SERVICE_KEY',
                'SERVICE_ROLE_KEY')
ANTHROPIC_KEYS = ('ANTHROPIC_API_KEY',)

# Column per language. text_uzbek_latin is deliberately absent - derived, not
# translated (D4: Cyrillic canonical).
TARGETS = {
    'en': 'text_english',
    'ru': 'text_russian',
    'uz': 'text_uzbek_cyrillic',
    'tj': 'text_tajik',
}

# ---------------------------------------------------------------- prompts

# The fabrication rules are the point of this block. A model asked only for a
# "formal and reverent" register will smooth a terse matn into something
# fuller - the same length-pressure failure as P116, where forbidding invented
# FACT, COMPARISON and SOURCE still left invented IMPORTANCE open.
COMMON_RULES = """You are translating a single hadith matn from Arabic. This is
religious text and the translation will be published.

ABSOLUTE RULES:
- Translate ONLY what the Arabic says. Add no clause, no explanation, no
  connective that is not in the source.
- Do not supply an attribution the matn does not carry. If the Arabic does not
  say who spoke, your translation does not either.
- Do not add comparisons, similes or imagery. If the matn has none, neither
  does the translation.
- Do not elevate. Do not add "greatest", "most important", "foundational" or
  any ranking the Arabic does not state. A short hadith stays short. Brevity
  is not an invitation to supply significance.
- Preserve the honorific ﷺ exactly where it appears, as the glyph.
- Companion honorifics: use the form standard in the TARGET language, written
  out in full, never abbreviated to "(р)" and never invented fresh.
    en: "may Allah be pleased with him" / "...with them both"
    ru: «да будет доволен им Аллах» / «да будет доволен ими обоими Аллах»
    uz: «розияллоҳу анҳу» / «розияллоҳу анҳумо»
    tj: «розияллоҳу анҳу» / «розияллоҳу анҳумо»
  Never carry the Uzbek/Tajik Arabic form into English or Russian, and never
  render it in Uzbek as a paraphrase («Аллоҳ ундан рози бўлсин»).
- No parenthetical glosses. A bracketed clarification is an addition even when
  it is defensible: «сухани дурӯғ (шаҳодати бардурӯғ)» states the translator's
  reading of قول الزور, not what the matn says. Translate the term and stop.
- رَسُولُ اللهِ is the Messenger of Allah: Аллоҳнинг Расули / Расули Аллоҳ /
  Посланник Аллаха. Never "envoy", never «элчи», never «посол».
- Keep proper names as names.
- If any part of the Arabic is unclear to you, output the marker
  [UNCERTAIN: your note] inline at that point rather than guessing. Abstaining
  is correct; a plausible invention is not.

OUTPUT: the translation only. No preamble, no quotation marks, no notes."""

LANG_RULES = {
    'en': """Target: English.
Formal, plain, reverent. Match the register of a scholarly hadith translation,
not devotional prose.""",

    'ru': """Target: Russian (Cyrillic).
Formal and reverent. Use Аллах for the divine name - never Бог. Watch case
endings: "любимо Аллаху" (dative) and "любимо Аллахом" (instrumental) are both
grammatical but mean different things; choose the one the Arabic requires.
Every character must be Cyrillic - a Latin letter inside a Cyrillic word is
invisible on screen and has shipped before.""",

    'uz': """Target: Uzbek in CYRILLIC script (this is the canonical script).
Use Аллоҳ for the divine name - never Худо. Use ҳ, қ, ғ, ў correctly per Uzbek
convention, not their Russian equivalents. Do not output Latin script; the
Latin column is derived from this one by a separate transliterator.""",

    'tj': """Target: Tajik in Cyrillic script, as NATIVE TAJIK - not a
transliteration of Uzbek or Russian.
Use the Tajik letters properly: ҷ (not ж), ӣ (long i, e.g. некӣ not неки),
ӯ (long u), ҳ, қ, ғ. Use Persian-derived Tajik vocabulary and constructions.
Use Аллоҳ for the divine name. A Tajik reader must not be able to tell this
was produced by a machine reading Arabic.""",
}

# ---------------------------------------------------------------- helpers


def load_env(path='.env.local'):
    env = {}
    if not os.path.exists(path):
        return env
    with open(path, encoding='utf-8') as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith('#') or '=' not in line:
                continue
            k, v = line.split('=', 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def pick(env, names):
    for n in names:
        if env.get(n):
            return env[n]
        if os.environ.get(n):
            return os.environ[n]
    return None


def now_iso():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')


def sb_get(base, key, table, params):
    url = f'{base.rstrip("/")}/rest/v1/{table}?' + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={
        'apikey': key, 'Authorization': f'Bearer {key}',
        'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))


def sb_patch(base, key, table, match, payload):
    url = f'{base.rstrip("/")}/rest/v1/{table}?' + urllib.parse.urlencode(match)
    body = json.dumps(payload, ensure_ascii=False).encode('utf-8')
    req = urllib.request.Request(url, data=body, method='PATCH', headers={
        'apikey': key, 'Authorization': f'Bearer {key}',
        'Content-Type': 'application/json', 'Prefer': 'return=representation'})
    with urllib.request.urlopen(req, timeout=30) as r:
        rows = json.loads(r.read().decode('utf-8'))
    # P258: PostgREST answers 200 with [] when the match selects no row, so a
    # PATCH that touched nothing is indistinguishable from one that worked and
    # the caller prints 'written'. --apply reported writing four columns of
    # Bukhari #8 and wrote none - it aimed a hadith_library id at
    # hadith_candidates. A write that matched no row is a failure, everywhere.
    if not rows:
        raise RuntimeError(
            f'PATCH {table} matched no row ({match}) - nothing was written')
    return rows


def translate(api_key, arabic, lang):
    """One call, one language. Never chained off another translation."""
    system = COMMON_RULES + '\n\n' + LANG_RULES[lang]
    body = json.dumps({
        'model': MODEL,
        'max_tokens': MAX_TOKENS,
        'system': system,
        'messages': [{'role': 'user', 'content': arabic}],
    }, ensure_ascii=False).encode('utf-8')
    req = urllib.request.Request(ANTHROPIC_URL, data=body, headers={
        'x-api-key': api_key,
        'anthropic-version': ANTHROPIC_VERSION,
        'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.loads(r.read().decode('utf-8'))
    parts = [b.get('text', '') for b in data.get('content', [])
             if b.get('type') == 'text']
    return '\n'.join(parts).strip()


# ---------------------------------------------------------------- main


def _review_digest(results):
    """P219: hash exactly what ships - candidate_id + proposed text.

    P409 (Sol R5): and the Arabic each translation was made from. The signature
    used to cover the proposed text only, so a sign-off still matched after the
    source matn under it had changed - an approval not bound to what it approved.
    A review signed before P409 no longer matches: re-read and --sign again.

    Order-independent, so re-sorting the file is not a change. Any edit to any
    translated character, or to the Arabic, is.
    """
    h = hashlib.sha256()
    for r in sorted(results, key=lambda x: str(x.get('candidate_id'))):
        h.update(str(r.get('candidate_id')).encode('utf-8'))
        h.update(b'\x1ftext_arabic\x1f')
        h.update((r.get('text_arabic') or '').encode('utf-8'))
        proposed = r.get('proposed') or {}
        for f in sorted(proposed):
            h.update(f.encode('utf-8'))
            h.update((proposed[f] or '').encode('utf-8'))
    return h.hexdigest()


def sign_review(path=OUT_PATH):
    """P219: record the digest of the text the operator just read."""
    try:
        with open(path, encoding='utf-8') as fh:
            results = json.load(fh)
    except FileNotFoundError:
        print(f'  not found: {path} - run a dry run first')
        return 1
    if not results:
        print(f'  {path} is empty - nothing to sign')
        return 1
    digest = _review_digest(results)
    rec = {'reviewed_sha256': digest, 'signed_at': now_iso(),
           'rows': len(results), 'source': path,
           'refs': [r.get('ref') for r in results]}
    with open(REVIEW_PATH, 'w', encoding='utf-8') as fh:
        json.dump(rec, fh, ensure_ascii=False, indent=2)
    run_copy = keep_run_copy(REVIEW_PATH, 'candidate-translations-reviewed')
    refs = ', '.join(str(r.get('ref')) for r in results)
    print(f'  signed {len(results)} row(s): {refs}')
    print(f'  sha256 {digest}')
    print(f'  -> {REVIEW_PATH}  (run copy: {run_copy})')
    print('  --apply will refuse if the file changes after this point.')
    return 0


def apply_from_json(base, key, path=OUT_PATH, library=False):
    """
    P177: write the REVIEWED translations to the DB. No model calls.

    Dry run and commit were two separate invocations, each generating its own
    text, so the JSON you read was never the JSON that shipped. Three rolls on
    Bukhari #2654 gave three different Uzbek openings and re-introduced a
    parenthetical gloss the previous roll had removed. A review gate that
    reviews a discarded artifact is not a gate.

    Hand-edit the JSON before applying - that is the point. A correction
    belongs in the reviewed text, not in an SQL patch after the write.

    Handles BOTH tables. --library was deferred here - "not worth folding in
    until something needs it" - while the signature silently dropped it. When
    something did need it, --library --apply aimed a hadith_library id at
    hadith_candidates, matched no row, and reported success (P258). A
    documented scope limit with no runtime guard is not a scope limit.
    """
    try:
        with open(path, encoding='utf-8') as fh:
            results = json.load(fh)
    except FileNotFoundError:
        print(f'  not found: {path} - run a dry run first')
        return 1
    if not results:
        print(f'  {path} is empty - nothing to apply')
        return 0

    # P219: the reviewed file is only the shipped text if nothing rewrote it
    # between the review and the apply. P177 stopped the SAME process from
    # generating twice; it never stopped a DIFFERENT one from rewriting this
    # path. A second dry run, left running in another terminal, finished
    # mid-review and rewrote it - and --apply shipped rows nobody had read,
    # including a row still carrying its [UNCERTAIN] marker. A fixed path is
    # not an identity. Require the digest the operator signed.
    digest = _review_digest(results)
    try:
        with open(REVIEW_PATH, encoding='utf-8') as fh:
            signed = json.load(fh)
    except FileNotFoundError:
        print(f'  REFUSING: {path} carries no sign-off.')
        print('  Read the JSON, then:  --sign   and then:  --apply --commit')
        return 3
    if signed.get('reviewed_sha256') != digest:
        print('  REFUSING: this file changed after it was signed off.')
        print(f'    signed : {signed.get("reviewed_sha256")} at '
              f'{signed.get("signed_at")}')
        print(f'    on disk: {digest}')
        print('  Something rewrote it after the review (P219). Re-read it and')
        print('  --sign again. Never apply text you have not read.')
        return 3

    table = 'hadith_library' if library else 'hadith_candidates'
    width = 74
    print('=' * width)
    print(f' stage 2 APPLY - {len(results)} candidate(s) from {path}')
    print(f' no model calls. the reviewed text is the text written. -> {table}')
    print('=' * width)

    written = failed = 0
    for r in results:
        ref = r.get('ref', '?')
        cid = r.get('candidate_id')
        proposed = r.get('proposed') or {}
        if not cid or not proposed:
            print(f'  SKIP {ref}: no candidate_id or no proposed text')
            failed += 1
            continue
        # P234: a reviewed file that carries ONE corrected field used to
        # replace translation_meta with {} and force status='translated'.
        # Correcting a single Tajik clause on Bukhari #3435 therefore erased
        # that row's entire per-field provenance - which fields a human had
        # touched and why, including the P224 sourcing notes, recoverable from
        # nothing but a backup - and flipped a status that was a DECISION, not
        # a pipeline position. #3435 rests at needs_human permanently and by
        # ruling; 'translated' made it look eligible for Stage 3 and promotion.
        # Read the row first and write only what was actually reviewed.
        if library:
            # P258: mirror the normal --library write (P151). translation_meta
            # is not a library column, and a re-translation is UNVERIFIED until
            # Stage 3 passes - so the stamp comes off. Writing a field must
            # never leave a row claiming a human checked translations that did
            # not exist when they checked it. That was the #2616 mistake.
            payload = dict(proposed)
            payload['matn_verified_at'] = None
            match = {'id': f'eq.{cid}'}
            note = ', matn_verified_at cleared - run Stage 3'
        else:
            try:
                cur = sb_get(base, key, 'hadith_candidates',
                             {'candidate_id': f'eq.{cid}',
                              'select': 'status,translation_meta'})
                cur = cur[0] if cur else {}
            except Exception as e:  # noqa: BLE001
                print(f'  {ref}: could not read current row ({e}) - REFUSING to write')
                failed += 1
                continue

            payload = dict(proposed)
            # MERGE provenance; a field absent from the reviewed file keeps its own.
            meta = dict(cur.get('translation_meta') or {})
            meta.update(r.get('translation_meta') or {})
            payload['translation_meta'] = meta
            # A terminal status is a human ruling. Writing a field does not revoke it.
            if cur.get('status') in TERMINAL_STATUS:
                print(f"  {ref}: status '{cur['status']}' left as is "
                      f'(a decision, not a pipeline position)')
            else:
                payload['status'] = 'translated'
            payload['updated_at'] = now_iso()
            match = {'candidate_id': f'eq.{cid}'}
            note = ''
        try:
            sb_patch(base, key, table, match, payload)
            print(f'  {ref}: written ({", ".join(sorted(proposed))}){note}')
            written += 1
        except Exception as e:  # noqa: BLE001
            print(f'  {ref}: WRITE FAILED: {e}')
            failed += 1

    print('-' * width)
    print(f'  written: {written}   failed: {failed}')
    print('  status=translated for pipeline rows; a terminal status is kept.')
    print('  Re-derive Uzbek Latin if the Cyrillic changed.')
    print('  Stage 3 verifies; Stage 4 is the human gate.')
    # P219: a sign-off is good for exactly one apply.
    if not failed:
        try:
            os.remove(REVIEW_PATH)
        except OSError:
            pass
    print('-' * width)
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(
        description='Stage 2 - translate candidate matn into EN/RU/UZ/TJ.')
    ap.add_argument('--row', help='one hadith_number only')
    ap.add_argument('--sign', action='store_true',
                    help='P219: record the sha256 of the reviewed JSON. '
                         '--apply refuses unless the file still matches it')
    ap.add_argument('--apply', action='store_true',
                    help='P177: write out/candidate-translations.json to the DB '
                         'as-is, with NO model calls - the reviewed text is the '
                         'text that ships')
    ap.add_argument('--lang', choices=sorted(TARGETS), action='append',
                    help='limit to these languages (repeatable)')
    ap.add_argument('--limit', type=int, default=10,
                    help='batch size (D5: small, human-digestible)')
    ap.add_argument('--overwrite', action='store_true',
                    help='retranslate fields that already have text')
    ap.add_argument('--commit', action='store_true',
                    help='write to the DB. Without this, nothing is written.')
    ap.add_argument('--translate', action='store_true',
                    help='P519: call the paid model and write the proposals to the '
                         'review JSON. Without this or --commit: plan only')
    ap.add_argument('--library', action='store_true',
                    help='translate rows in hadith_library instead of candidates '
                    '(P151: for rows whose matn was corrected after promotion)')
    args = ap.parse_args()

    langs = args.lang or list(TARGETS)

    # P219: signing only reads the reviewed file - no keys needed.
    if args.sign:
        return sign_review()

    env = load_env()
    base = pick(env, URL_KEYS)
    key = pick(env, SERVICE_KEYS)
    api_key = pick(env, ANTHROPIC_KEYS)
    if not base or not key:
        print('FAILED: need Supabase URL + service-role key in .env.local')
        return 2
    # P151: a corrected matn needs re-translating, but the row is already in
    # hadith_library and will never appear in hadith_candidates again. Six matn
    # corrections on 2026-09-04 left three library rows with null translations
    # and no supported way to refill them.
    # P177: --apply writes the reviewed JSON and returns. No model calls, no
    # row query - the text under review is the text that ships.
    if args.apply:
        # P219: the --commit help text says nothing is written without it.
        # That was false on this path - --apply wrote regardless.
        if not args.commit:
            print('  --apply writes to the DB. Add --commit.')
            return 2
        return apply_from_json(base, key, library=args.library)

    # P219: --apply and --sign make no model calls, so the model key is
    # only needed past this point. Demanding it earlier would block
    # applying reviewed text on a machine with no ANTHROPIC_API_KEY.
    paid = args.translate or args.commit
    if paid and not api_key:
        print('FAILED: need ANTHROPIC_API_KEY in .env.local')
        return 2

    table = 'hadith_library' if args.library else 'hadith_candidates'
    if args.library:
        # No status column in the library. Default to rows whose translations
        # are missing, which is exactly the post-correction case.
        params = {'select': '*', 'limit': str(args.limit),
                  'order': 'hadith_number.asc'}
        if args.row:
            params['hadith_number'] = f'eq.{args.row}'
        else:
            params['text_russian'] = 'is.null'
    else:
        params = {'select': '*', 'status': 'eq.deduped',
                  'limit': str(args.limit), 'order': 'created_at.asc'}
        if args.row:
            params['hadith_number'] = f'eq.{args.row}'
            params.pop('status')
    try:
        rows = sb_get(base, key, table, params)
    except Exception as e:  # noqa: BLE001
        print(f'FAILED reading {table}: {e}')
        return 2

    if not rows:
        print("no candidates at status='deduped'"
              + (f' for hadith_number={args.row}' if args.row else ''))
        return 0

    # P519: a dry run used to call the paid model and overwrite the review file.
    if not paid:
        print(f'DRY RUN - no model calls, no file written. {len(rows)} row(s):')
        for row in rows:
            todo = [l for l in langs if (row.get('text_arabic') or '').strip()
                    and (args.overwrite or not (row.get(TARGETS[l]) or '').strip())]
            print(f'  {row.get("collection")} #{row.get("hadith_number")}: '
                  + (', '.join(todo) if todo else 'nothing to translate'))
        print('  Add --translate (paid) to write the proposals for review.')
        return 0

    width = 74
    print('=' * width)
    print(f' stage 2 translate - {len(rows)} candidate(s)  '
          f'[{"COMMIT" if args.commit else "DRY RUN"}]')
    print(f' model: {MODEL}   from: text_arabic (never another translation)')
    print('=' * width)

    results = []
    for row in rows:
        ref = f'{row.get("collection")} #{row.get("hadith_number")}'
        arabic = (row.get('text_arabic') or '').strip()

        if not arabic:
            print(f'  SKIP {ref} - no text_arabic. G3 forbids falling back to '
                  f'another language column.')
            continue

        print(f'\n  {ref}')
        proposed, meta = {}, dict(row.get('translation_meta') or {})

        for lang in langs:
            col = TARGETS[lang]
            if (row.get(col) or '').strip() and not args.overwrite:
                print(f'    {lang}: already present, skipping (--overwrite to redo)')
                continue
            try:
                text = translate(api_key, arabic, lang)
            except urllib.error.HTTPError as e:
                print(f'    {lang}: HTTP {e.code} - {e.read().decode("utf-8")[:200]}')
                continue
            except Exception as e:  # noqa: BLE001
                print(f'    {lang}: {e}')
                continue

            proposed[col] = text
            meta[col] = {'provenance': 'machine', 'model': MODEL,
                         'source_field': 'text_arabic', 'at': now_iso()}
            flag = '  [UNCERTAIN]' if '[UNCERTAIN' in text else ''
            print(f'    {lang}: {text[:64]}{"..." if len(text) > 64 else ""}{flag}')
            time.sleep(0.4)

        if not proposed:
            continue

        results.append({'candidate_id': row.get('candidate_id') or row.get('id'), 'ref': ref,
                        'text_arabic': arabic, 'proposed': proposed,
                        'translation_meta': meta})

        if args.commit:
            payload = dict(proposed)
            payload['translation_meta'] = meta
            if args.library:
                # P151: a re-translation is UNVERIFIED until Stage 3 passes.
                # Clearing matn_verified_at prevents a corrected row carrying a
                # verification stamp for translations nobody has checked - the
                # exact mistake made on #2616 on 2026-09-04.
                payload.pop('translation_meta', None)   # not a library column
                payload['matn_verified_at'] = None
                match = {'id': f'eq.{row["id"]}'}
                done = 'written, matn_verified_at cleared - run Stage 3'
            else:
                payload['status'] = 'translated'
                payload['updated_at'] = now_iso()
                match = {'candidate_id': f'eq.{row["candidate_id"]}'}
                done = 'written, status=translated'
            try:
                sb_patch(base, key, table, match, payload)
                print(f'    -> {done}')
            except Exception as e:  # noqa: BLE001
                print(f'    -> WRITE FAILED: {e}')

    os.makedirs('out', exist_ok=True)
    with open(OUT_PATH, 'w', encoding='utf-8') as fh:
        json.dump(results, fh, ensure_ascii=False, indent=2)
    run_copy = keep_run_copy(OUT_PATH, 'candidate-translations')

    print('\n' + '-' * width)
    print(f'  {len(results)} candidate(s) translated -> {OUT_PATH}  (run copy: {run_copy})')
    if args.commit:
        if args.library:
            print('  WRITTEN to hadith_library. matn_verified_at CLEARED -')
            print('  these translations are unverified until Stage 3 passes.')
        else:
            print('  WRITTEN. status=translated. Uzbek Latin is still empty -')
            print('  derive it with uzbek-translit.ts, then Stage 3 verifies.')
    else:
        print('  DRY RUN - nothing written. Read the JSON, then --commit.')
    print('  A translation is machine output. The human gate is Stage 4.')
    print('-' * width)
    return 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
