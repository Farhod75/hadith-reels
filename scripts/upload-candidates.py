#!/usr/bin/env python3
# scripts/upload-candidates.py
# ============================================================
# Stage 0→3 upload runner.  [sourcing-pipeline-design.md]
#   queries → search_dorar → dedup vs LIVE library → hadith_candidates
#
# Dorar is public + authoritative, so this produces REAL graded candidates
# with no API key. daif dropped at the source; grade already confirmed.
#
# Dry-run (default):  python scripts/upload-candidates.py
# Persist:            python scripts/upload-candidates.py --commit
# Diagnose parser:    python scripts/upload-candidates.py --debug
#
# Writes a review checkpoint to out/candidates-dorar.json either way.
# Stdlib only.
# ============================================================
import os
import sys
import json
import argparse
import hashlib
import urllib.request
import urllib.error

_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_here, "lib"))
sys.path.insert(0, _here)
from source_dorar import search_dorar, fetch_dorar  # noqa: E402
from dedup import find_duplicates, normalize_arabic  # noqa: E402
from source_sunnah import build_source_url  # noqa: E402
from narrator_ar import to_english  # noqa: E402  (P344: Dorar narrator -> NARRATORS key)


def load_env(path=".env.local") -> dict:
    env = {}
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip().strip('"').strip("'")
    except FileNotFoundError:
        pass
    return env


def read_text_lines(path: str) -> list:
    """Read a text file tolerant of encoding. Arabic query files written via
    PowerShell `echo > file` come out UTF-16/BOM, not UTF-8 — handle both."""
    with open(path, "rb") as f:
        raw = f.read()
    for enc in ("utf-8-sig", "utf-16", "utf-8"):
        try:
            return raw.decode(enc).splitlines()
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace").splitlines()


def read_library(url: str, key: str) -> list:
    endpoint = f"{url}/rest/v1/hadith_library?select=id,collection,hadith_number,text_arabic"
    req = urllib.request.Request(
        endpoint, headers={"apikey": key, "Authorization": f"Bearer {key}", "Accept": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def syn_number(number: str, matn: str) -> str:
    """Stable hadith_number; if Dorar gave none, derive one from the matn so the
    UNIQUE(collection, hadith_number) key can't collapse distinct hadiths."""
    return number if number else "auto-" + hashlib.sha1(normalize_arabic(matn).encode("utf-8")).hexdigest()[:10]


def with_sunnah_link(source_urls, collection: str, number: str) -> dict:
    """PURE: add a sunnah.com deep link beside whatever Dorar gave us.

    P322. Workflow L sources by SEARCH, so the only URL Dorar yields is a search
    query. `promote-candidates.pick_deeplink` prefers a `sunnah` key and falls
    back to `dorar`, so with no sunnah key the promoted library row ends up
    citing a search query - which is not a page, cannot be fetched, and makes the
    row permanently unverifiable. That is how #6570 shipped: it is the single
    dorar.net source_url among 71 library rows, and the one row
    verify-matn-number.py can only ever report as SKIP. Since P319 the matn gate
    BLOCKS a render on SKIP, so without this every Workflow L candidate would be
    unrenderable from the moment it was promoted.

    This asserts NOTHING about whether the number is right. It makes the claim
    CHECKABLE: a sunnah.com page can be fetched and compared, and if Dorar's
    number is not sunnah.com's reference the gate reports MISMATCH - which is
    P306 being caught instead of shipped. An unverifiable row cannot even be
    wrong, which is the worse state of the two.

    Only for a real number. A synthetic `auto-...` number (syn_number, for a
    Dorar card with no citation) has no page, so no link is invented for it. The
    nine slugs `canonical_collection` can emit are exactly sunnah.com's own, so
    the collection needs no translation - verified against all 71 library rows,
    65 of which already carry this form.
    """
    out = dict(source_urls or {})
    if out.get("sunnah"):
        return out
    if collection and number and str(number).isdigit():
        out["sunnah"] = build_source_url(collection, str(number))
    return out


def to_row(cand: dict, dd: dict) -> dict:
    """PURE: candidate + dedup result → hadith_candidates row."""
    status = "needs_human" if (dd["fuzzy_hits"] and not dd["hard_hit"]) else "deduped"
    number = syn_number(cand.get("hadith_number", ""), cand["text_arabic"])
    return {
        "collection": cand["collection"],
        "hadith_number": number,
        "narrator": to_english(cand.get("narrator")),
        "grade": cand["grade"],
        "grading_source": cand["grading_source"],
        "grade_confirmed": cand.get("grade_confirmed", True),
        "source_urls": with_sunnah_link(cand.get("source_urls", {}),
                                        cand["collection"], number),
        "text_arabic": cand["text_arabic"],
        "status": status,
        "dedup_hard_hit": dd["hard_hit"],
        "dedup_fuzzy_hits": dd["fuzzy_hits"],
    }


def drop_ref_duplicates(rows: list):
    """PURE: (kept, dropped) - at most one row per (collection, hadith_number).

    P487. The table's unique key is the citation, not the text. Two Dorar cards with
    different matn can carry one citation (or two numbers can come back from one query,
    as Muslim 2284 and 2285 did), and PostgREST rejects the WHOLE batch with HTTP 409
    when one citation appears twice in it - ignore-duplicates only covers rows already
    in the table. First row wins; the rest are reported, not inserted."""
    seen, kept, dropped = set(), [], []
    for r in rows:
        k = (r["collection"], str(r["hadith_number"]))
        if k in seen:
            dropped.append(r)
            continue
        seen.add(k)
        kept.append(r)
    return kept, dropped


def insert_candidates(url: str, key: str, rows: list) -> int:
    endpoint = f"{url}/rest/v1/hadith_candidates"
    data = json.dumps(rows, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        endpoint, data=data, method="POST",
        headers={
            "apikey": key, "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "Prefer": "return=minimal,resolution=ignore-duplicates",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status


# ── Stage-0 JSON → hadith_candidates row (P175) ──────────────────────────────
# Deliberately NOT to_row(). to_row() is the Dorar-search path: it writes
# text_arabic only and discards every translation — which is precisely the
# thing that makes a HadeethEnc candidate worth uploading at all.
#
# No syn_number() here either. A HadeethEnc candidate reaches this stage with a
# Dorar-resolved collection + number (source-candidates.py resolves
# citation_pending before writing the JSON). Minting auto-<sha1> would only
# defer the failure: P174 refuses synthetic numbers at promotion, so the row
# would land in the table and then be permanently unpromotable.
_LANG_COLS = {
    "text_english":        "en",
    "text_russian":        "ru",
    "text_uzbek_cyrillic": "uz",
    "text_tajik":          "tg",
}


def translation_origin(c: dict):
    """(provenance, source_field) of an entry's translations. P523: with no
    translation_source every row was credited to HadeethEnc, also a
    sunnah.com one. Only a source the entry itself names is credited."""
    named = (c.get("translation_source") or "").strip()
    urls = c.get("source_urls") or {}
    text = " ".join(urls.values() if isinstance(urls, dict) else urls)
    if named:
        return named, "hadeethenc" if "hadeethenc" in named else "translation_source"
    if "hadeethenc.com" in text:
        return "hadeethenc.com", "hadeethenc"
    if "sunnah.com" in text:
        return "sunnah.com", "sunnah"
    return "unknown", "unknown"


def json_to_row(c: dict, now_iso: str):
    """Map one candidates.json entry to a hadith_candidates row.
    Returns (row, None) on success, or (None, "skip reason")."""
    coll = (c.get("collection") or "").strip()
    num = str(c.get("hadith_number") or "").strip()
    if not coll or not num:
        return None, "no citation (collection/hadith_number empty)"
    if num.startswith("auto-"):
        return None, f"synthetic number {num} — not a citation"
    if c.get("citation_pending"):
        return None, "citation_pending still true — Dorar did not resolve it"
    if c.get("matn_intro_stripped") is False:
        return None, ("isnad intro present in text_arabic but not strippable — "
                      "trim it by hand and re-run (P179)")

    ar = (c.get("text_arabic") or "").strip()
    if not ar:
        return None, "no text_arabic"

    if "sunnah.com" in str(c.get("source_urls") or "") and not c.get("narrator"):
        return None, "no narrator - Dorar did not name one; fill it in candidates.json (P532)"

    src, src_field = translation_origin(c)
    meta = {}
    row = {
        "text_arabic":     ar,
        "narrator":        to_english(c.get("narrator")),
        "collection":      coll,
        "hadith_number":   num,
        "grade":           c.get("grade"),
        "grading_source":  c.get("grading_source"),
        "grade_confirmed": bool(c.get("grade_confirmed")),
        "source_urls":     c.get("source_urls") or [],
        # 'translated', not 'verified': the text exists but has NOT been through
        # the Stage 3 A/B pass. promote-candidates.py reads status='approved'
        # only, so the human gate stays exactly where it is.
        "status":          "translated",
    }
    for col, lang in _LANG_COLS.items():
        val = (c.get(col) or "").strip()
        if not val:
            continue
        row[col] = val
        # Per-language provenance, because only ~38% of HadeethEnc rows carry
        # all four languages. A scalar source field would lie about the other 62%.
        meta[col] = {"at": now_iso, "provenance": src,
                     "source_field": src_field, "lang": lang}
    if not meta:
        # P424: since P178 the HadeethEnc adapter carries no translations, so a
        # HadeethEnc candidate arrives with the Arabic only. It now enters at
        # status='deduped' - the status translate-candidates.py (Stage 2) reads -
        # instead of being skipped, which had left it no path into Stage 2.
        row["status"] = "deduped"
        return row, None

    row["translation_meta"] = meta
    # text_uzbek_latin is deliberately left NULL. It is derived from the
    # canonical Cyrillic by scripts/derive-uzbek-latin.ts, which already owns
    # the tested deriveBothScripts + normalizeLatinApostrophes (P097). A second
    # transliterator in Python would be a second thing to keep correct.
    return row, None


def run_from_json(path: str, commit: bool, allow_fuzzy: bool) -> int:
    """--from-json path. Self-contained: own env, own POST, own exit code."""
    import datetime
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

    env = {**load_env(), **os.environ}
    url = env.get("NEXT_PUBLIC_SUPABASE_URL")
    key = env.get("SUPABASE_SERVICE_ROLE_KEY")
    if not url or not key:
        print("Missing NEXT_PUBLIC_SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY in .env.local")
        return 1

    try:
        with open(path, encoding="utf-8") as f:
            cands = json.load(f)
    except FileNotFoundError:
        print(f"not found: {path}")
        print("   run:  python scripts/source-candidates.py --provider hadeethenc --refs out/source-refs.txt")
        return 1
    if not isinstance(cands, list):
        print(f"{path} is not a JSON list of candidates")
        return 1

    print("=" * 60)
    print(f"  --from-json {path}   ({len(cands)} entries)   {'COMMIT' if commit else 'DRY RUN'}")
    print("=" * 60)

    rows, skipped = [], 0
    for c in cands:
        qs = c.get("queue_status")
        if qs == "duplicate":
            print(f"   skip {c.get('collection')} {c.get('hadith_number')}: hard duplicate of library row")
            skipped += 1
            continue
        if qs == "review_fuzzy" and not allow_fuzzy:
            hits = (c.get("dedup") or {}).get("fuzzy_hits") or []
            top = hits[0]["score"] if hits else "?"
            print(f"   skip {c.get('collection')} {c.get('hadith_number')}: fuzzy {top} — pass --allow-fuzzy to override")
            skipped += 1
            continue
        row, reason = json_to_row(c, now_iso)
        if row is None:
            print(f"   skip {c.get('collection')} {c.get('hadith_number')}: {reason}")
            skipped += 1
            continue
        langs = " ".join(k.split("_", 1)[1] for k in row.get("translation_meta", {})) or "none -> deduped (Stage 2)"
        print(f"   -> {row['collection']} {row['hadith_number']} [{row['grade']}]  langs: {langs}")
        rows.append(row)

    print("-" * 60)
    print(f"   ready: {len(rows)}   skipped: {skipped}")
    if not rows:
        return 0
    if not commit:
        print("   DRY RUN — nothing written. Re-run with --commit.")
        return 0

    body = json.dumps(rows, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        f"{url}/rest/v1/hadith_candidates",
        data=body, method="POST",
        headers={
            "apikey": key,
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            # return=representation so a zero-row insert cannot report success:
            # P096's lesson, one table over.
            "Prefer": "return=representation,resolution=ignore-duplicates",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            inserted = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        print(f"   insert failed: HTTP {e.code} {e.read().decode('utf-8', 'replace')[:500]}")
        return 1

    print(f"   inserted: {len(inserted)} of {len(rows)} "
          f"({len(rows) - len(inserted)} ignored as existing citations)")
    for r_ in inserted:
        print(f"      {r_.get('candidate_id')}  {r_.get('collection')} {r_.get('hadith_number')}")
    print("   NEXT: derive text_uzbek_latin, then Stage 3 verify, then the human gate.")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--queries", default="out/source-queries.txt")
    ap.add_argument("--from-json", metavar="PATH",
                    help="upload candidates from a Stage-0 JSON (out/candidates.json) "
                         "instead of searching Dorar — keeps the translations")
    ap.add_argument("--allow-fuzzy", action="store_true",
                    help="--from-json only: also upload rows Stage 1 marked review_fuzzy "
                         "(default: skip them — G2, a human admits those)")
    ap.add_argument("--commit", action="store_true", help="insert into hadith_candidates")
    ap.add_argument("--max-per-query", type=int, default=20)
    ap.add_argument("--debug", action="store_true", help="print raw Dorar response for the first query")
    ap.add_argument("--show-drops", action="store_true", help="print why candidates were dropped")
    args = ap.parse_args()

    # P175: --from-json is its own path — different input, different mapping,
    # different table semantics. Exits before the Dorar-search flow below.
    if args.from_json:
        sys.exit(run_from_json(args.from_json, args.commit, args.allow_fuzzy))

    env = {**load_env(), **os.environ}
    url, key = env.get("NEXT_PUBLIC_SUPABASE_URL"), env.get("SUPABASE_SERVICE_ROLE_KEY")
    if not url or not key:
        print("❌ Missing NEXT_PUBLIC_SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY in .env.local")
        sys.exit(1)

    try:
        lines = read_text_lines(args.queries)
        queries = [l.strip() for l in lines if l.strip() and not l.startswith("#")]
    except FileNotFoundError:
        queries = ["إنما الأعمال بالنيات", "الطهور شطر الإيمان"]
        print(f"ℹ {args.queries} not found — using sample queries.")

    if args.debug and queries:
        raw = fetch_dorar(queries[0])
        blob = (raw.get("ahadith") or {}).get("result", "") if isinstance(raw, dict) else ""
        print("DEBUG keys:", list(raw.keys()) if isinstance(raw, dict) else type(raw))
        print("DEBUG result length:", len(blob))
        print("DEBUG snippet:\n", blob[:900])
        return

    print("📚 Reading live hadith_library (dedup baseline, read-only)...")
    library = read_library(url, key)
    print(f"   {len(library)} rows.")

    seen, rows, dropped = set(), [], []
    hard = fuzzy = 0
    for q in queries:
        try:
            res = search_dorar(q)
        except Exception as e:
            dropped.append({"query": q, "reason": f"dorar error: {e}"})
            continue
        dropped += [{"query": q, "reason": r} for r in res["dropped"]]
        for cand in res["candidates"][: args.max_per_query]:
            kid = normalize_arabic(cand["text_arabic"])
            if kid in seen:
                continue  # cross-query dedupe
            seen.add(kid)
            dd = find_duplicates(cand, library)
            if dd["hard_hit"]:
                hard += 1
                continue  # already in library
            if dd["fuzzy_hits"]:
                fuzzy += 1
            rows.append(to_row(cand, dd))

    rows, ref_dups = drop_ref_duplicates(rows)
    for r_ in ref_dups:
        print(f"   skipped, same citation twice in this batch: {r_['collection']} {r_['hadith_number']}")

    os.makedirs("out", exist_ok=True)
    with open("out/candidates-dorar.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)

    print("━" * 44)
    print(f"📥 rows ready: {len(rows)}  → out/candidates-dorar.json")
    print(f"   fuzzy-flagged (needs_human): {fuzzy}")
    print(f"   skipped, already in library (hard dup): {hard}")
    print(f"   dropped (daif/empty/errors): {len(dropped)}")
    if args.show_drops and dropped:
        from collections import Counter
        cats = Counter(d["reason"].split(":")[0].strip() for d in dropped)
        print("   drop reasons:")
        for reason, n in cats.most_common():
            print(f"      {n:>3}  {reason}")
    if args.commit and rows:
        try:
            st = insert_candidates(url, key, rows)
            print(f"✅ COMMIT: inserted into hadith_candidates (HTTP {st}; duplicates ignored).")
        except urllib.error.HTTPError as e:
            print(f"❌ insert failed: HTTP {e.code} — {e.read().decode()[:300]}")
    else:
        print("🧪 DRY RUN — re-run with --commit to insert into hadith_candidates.")
    print("━" * 44)


if __name__ == "__main__":
    main()
