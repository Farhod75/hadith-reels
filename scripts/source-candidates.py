#!/usr/bin/env python3
# scripts/source-candidates.py
# ============================================================
# Stage 0 → Stage 1 batch runner.  [sourcing-pipeline-design.md §5]
#   refs → fetch (Sunnah) → parse + drop daif → dedup vs LIVE library → JSON
#
# READ-ONLY: reads hadith_library for the dedup baseline; writes proposals to
# out/candidates.json for human review. NO writes to hadith_library or
# hadith_candidates (that insert is a later, gated step).
#
# Usage:
#   python scripts/source-candidates.py --source mock                # keyless plumbing test
#   python scripts/source-candidates.py --source live --refs out/source-refs.txt
#   python scripts/source-candidates.py --provider hadeethenc --refs out/he-refs.txt
#
# refs file: one "collection:number" per line (e.g. bukhari:1), # for comments.
# With --provider hadeethenc the refs are HadeethEnc ids instead (e.g. 66511).
#
# P172: HadeethEnc is keyless, so this path works without Sunnah API issue
# #3675. It gives no hadith NUMBER, so Dorar supplies the citation as well as
# the grade; a candidate whose citation never resolves is dropped rather than
# promoted uncitable.
# P178: it does NOT supply usable translations, despite what this comment said
# for three days. Measured over seven candidates, its renderings passed 0 of 5
# in Russian and 0 of 5 in Uzbek against 8 of 8 in-house, expanding
# interpretively — «бегуноҳ» (innocent) attached to قتل النفس changes the
# ruling. Discovery, Arabic matn and deep link only.
# Stdlib only: os, sys, json, argparse, urllib.
# ============================================================
import os
import re
import sys
import json
import argparse
import urllib.request

_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_here, "lib"))
sys.path.insert(0, _here)
from source_sunnah import fetch_hadith, parse_sunnah_hadith, API_BASE, MOCK_BASE  # noqa: E402
from narrator_ar import to_english  # noqa: E402  (P532)
from source_dorar import fetch_dorar, parse_dorar, confirm_grade  # noqa: E402
from dedup import find_duplicates, canonical_collection  # noqa: E402
# P178: fetch_langs is deliberately not imported. It pulled four language
# payloads per candidate for translations that are no longer carried; the only
# thing it still fed was parse_hadeeth's Arabic fallback, and this path fetches
# in Arabic directly. It stays in source_hadeethenc.py for manual use.
from source_hadeethenc import (fetch_hadeeth as he_fetch,      # noqa: E402
                               parse_hadeeth as he_parse)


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


def parse_ref(ref: str):
    if ":" not in ref:
        raise ValueError(f"bad ref '{ref}' (expected collection:number)")
    c, n = ref.split(":", 1)
    return c.strip().lower(), n.strip()


def load_refs(value, provider="sunnah", source="mock"):
    """P527: a refs file, or the refs themselves ("bukhari:6000,muslim:2752").
    Sample refs only for a mock run without --refs; anything else that is not
    found raises ValueError instead of quietly fetching other hadiths."""
    path = value or "out/source-refs.txt"
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            return [l.strip() for l in f if l.strip() and not l.startswith("#")]
    if value:
        parts = [p.strip() for p in value.split(",") if p.strip()]
        shape = r"\d+" if provider == "hadeethenc" else r"[A-Za-z]+:\d+[a-z]?"
        if parts and all(re.fullmatch(shape, p) for p in parts):
            return parts
        raise ValueError(f"--refs {value}: no such file, and not a list of refs")
    if provider == "sunnah" and source == "mock":
        return ["bukhari:1", "muslim:223"]
    raise ValueError(f"{path} not found: pass --refs")


def quoted_matn(text: str) -> str:
    """P527: the words inside the quotes, for the Dorar lookup only. sunnah.com
    puts the isnad in the same field, and Dorar finds nothing for a query that
    starts with it. More or fewer than one quoted span: the text unchanged."""
    s = re.sub("[\u200e\u200f]", "", text or "")
    spans = [x.strip() for x in re.findall(r'"([^"]+)"', s) if len(x.split()) > 2]
    return spans[0] if len(spans) == 1 else text


ISNAD_START = re.compile("^\\W*(?:\u062d\u062f\u062b\u0646|\u0623\u062e\u0628\u0631\u0646|\u0627\u062e\u0628\u0631\u0646|\u0648\u062d\u062f\u062b\u0646|\u0633\u0645\u0639\u062a )")


def starts_with_isnad(text: str) -> bool:
    """P532: haddathana / akhbarana at the head means the chain is still in the matn."""
    return bool(ISNAD_START.match(re.sub("[\u064b-\u0652\u0670\u0640\u200e\u200f]", "", text or "")))


def settle_matn(cand: dict, matn_only: bool) -> None:
    """P532: sunnah.com keeps the isnad and the matn in one field. The quoted words
    become the matn only when a human asked for it (--matn-only): a story told around
    one quotation would lose its story. Otherwise the row is marked, and
    upload-candidates.py refuses it. sunnah.com's English goes too (P178): a filled
    text_english makes translate-candidates.py skip that language."""
    text = cand.get("text_arabic") or ""
    if matn_only:
        matn = quoted_matn(text)
        if matn != text:
            cand["text_arabic_source"] = text
            cand["text_arabic"] = matn.rstrip(" .") + "."
            cand["matn_intro_stripped"] = True
    if starts_with_isnad(cand.get("text_arabic")):
        cand["matn_intro_stripped"] = False
    if cand.get("text_english"):
        cand["source_english"] = cand.pop("text_english")


def same_citation(cand: dict, cards: list) -> list:
    """Dorar cards that carry the candidate's own collection and number."""
    coll = canonical_collection(cand.get("collection") or "")
    num = str(cand.get("hadith_number") or "")
    return [c for c in cards if coll and num
            and canonical_collection(c.get("source") or "") == coll
            and (c.get("number") or "").strip() == num]


def card_narrator(cand: dict, cards: list):
    """P532: the narrator on Dorar's cards of this very citation, or None when they
    name nobody or do not agree."""
    names = {to_english((c.get("rawi") or "").strip()) for c in same_citation(cand, cards)} - {"", None}
    return names.pop() if len(names) == 1 else None


def read_library(url: str, key: str) -> list:
    endpoint = f"{url}/rest/v1/hadith_library?select=id,collection,hadith_number,text_arabic"
    req = urllib.request.Request(
        endpoint, headers={"apikey": key, "Authorization": f"Bearer {key}", "Accept": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def annotate_candidate(cand: dict, library: list, fuzzy_threshold: float = 0.85) -> dict:
    """Attach dedup result + a queue_status. Fuzzy is advisory (G2)."""
    dd = find_duplicates(cand, library, fuzzy_threshold)
    cand["dedup"] = dd
    cand["queue_status"] = (
        "duplicate" if dd["hard_hit"] else "review_fuzzy" if dd["fuzzy_hits"] else "new"
    )
    return cand


def apply_dorar_verdict(cand: dict, res: dict):
    """
    PURE: apply a confirm_grade() result to the candidate.
    Returns a DROP reason string if the candidate must be rejected, else None.
    The acquisition grade is preliminary; Dorar's is authoritative (§4).

    P172: for a HadeethEnc candidate, Dorar ALSO supplies the CITATION.
    HadeethEnc gives no hadith number — its `reference` field is a free-text
    Arabic bibliography that lists two Bukhari numbers for one hadeeth (P165)
    — so the candidate arrives with citation_pending=True and empty
    collection/hadith_number. Without a resolved citation it cannot be deduped
    (hard_key needs both) and cannot be cited in a caption, so it is DROPPED
    rather than promoted uncitable.
    """
    pending = bool(cand.get("citation_pending"))

    if not res.get("matched"):
        cand["grade_confirmed"] = False
        cand["grade_note"] = "dorar: no matching card — grade UNCONFIRMED"
        if pending:
            return "citation unresolved: no Dorar match, and HadeethEnc gives no number"
        return None

    bucket = res.get("grade_bucket")
    if bucket == "daif":
        return f"Dorar authority override: daif (source grade {cand.get('grade')})"

    if bucket in ("sahih", "hasan"):
        cand["grade"] = bucket
        cand["grading_source"] = f"dorar.net (authority; {res.get('muhaddith', '')})".strip()
        cand["grade_confirmed"] = True
        cand["dorar"] = {k: res.get(k) for k in ("score", "grade_raw", "muhaddith", "source", "number")}

        if pending:
            # canonical_collection returns None for commentaries and takhrij
            # works, so an unreliable citation is refused here rather than
            # stored — precision over recall, same rule as card_to_candidate.
            coll = canonical_collection(res.get("source") or "")
            num = (res.get("number") or "").strip()
            if not coll or not num:
                return ("citation unresolved: dorar source=%r number=%r"
                        % (res.get("source"), res.get("number")))
            cand["collection"] = coll
            cand["hadith_number"] = num
            cand["source_book"] = (res.get("source") or "").strip()
            cand["citation_pending"] = False
        return None

    cand["grade_confirmed"] = False
    cand["grade_note"] = f"dorar: matched but grade unparseable ({res.get('grade_raw')})"
    if pending:
        return f"citation unresolved: dorar grade unparseable ({res.get('grade_raw')})"
    return None


def confirm_via_dorar(cand: dict):
    """Network: fetch Dorar for this matn and confirm grade. Degrades gracefully."""
    try:
        matn = quoted_matn(cand["text_arabic"])
        cards = parse_dorar(fetch_dorar(matn))
        res = confirm_grade(matn, same_citation(cand, cards))
        if not res["matched"]:
            res = confirm_grade(matn, cards)
    except Exception as e:
        cand["grade_confirmed"] = False
        cand["grade_note"] = f"dorar fetch error: {e}"
        return None
    if not cand.get("narrator"):
        cand["narrator"] = card_narrator(cand, cards)
    return apply_dorar_verdict(cand, res)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", choices=["mock", "live"], default="mock")
    ap.add_argument("--refs", default=None,
                    help="a refs file (default out/source-refs.txt) or the refs "
                         "themselves: bukhari:6000,muslim:2752")
    ap.add_argument("--no-dorar", action="store_true", help="skip Dorar grade confirmation")
    ap.add_argument("--provider", choices=["sunnah", "hadeethenc"], default="sunnah",
                    help="acquisition source. hadeethenc is keyless and supplies "
                         "the Arabic matn and a deep link, NOT translations (P178); "
                         "refs are HadeethEnc ids.")
    ap.add_argument("--matn-only", action="store_true",
                    help="P532: store the quoted words as the matn, without the isnad. "
                         "Read the Arabic first: not for a story told around one quotation")
    args = ap.parse_args()

    # P172: HadeethEnc candidates have no citation until Dorar supplies one, so
    # --no-dorar would drop every single one. Fail loudly rather than silently.
    if args.provider == "hadeethenc" and args.no_dorar:
        ap.error("--provider hadeethenc requires Dorar: it is the only source of "
                 "collection + hadith number for these candidates")

    try:
        refs = load_refs(args.refs, args.provider, args.source)
    except ValueError as e:
        ap.error(str(e))

    env = {**load_env(), **os.environ}
    url, key = env.get("NEXT_PUBLIC_SUPABASE_URL"), env.get("SUPABASE_SERVICE_ROLE_KEY")
    if not url or not key:
        print("❌ Missing NEXT_PUBLIC_SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY in .env.local")
        sys.exit(1)

    base = MOCK_BASE if args.source == "mock" else API_BASE
    api_key = "123" if args.source == "mock" else env.get("SUNNAH_API_KEY")  # mock accepts any key presence
    if args.provider == "sunnah" and args.source == "live" and not api_key:
        print("❌ --source live needs SUNNAH_API_KEY in .env.local")
        sys.exit(1)

    print("📚 Reading live hadith_library (dedup baseline, read-only)...")
    library = read_library(url, key)
    print(f"   {len(library)} rows.")

    print(f"🔎 provider: {args.provider}")
    results, dropped = [], []
    for ref in refs:
        try:
            if args.provider == "hadeethenc":
                # Fetch the Arabic payload plus every language we ship. A
                # missing language returns 200 with an EMPTY STRING, not a 404,
                # and fetch_langs drops those rather than storing blanks (P165).
                obj = he_fetch(ref, "ar")
                # P178: their translations are no longer carried, so fetching
                # four more languages per candidate is four wasted calls. The
                # `translations` argument is only the Arabic fallback now, and
                # this path already fetches in Arabic — if that ever returns
                # without a matn the row drops loudly with "no Arabic matn"
                # rather than being silently rescued by a language payload.
                parsed = he_parse(obj, None)
            else:
                c, n = parse_ref(ref)
                obj = fetch_hadith(c, n, api_key=api_key, base_url=base)
                parsed = parse_sunnah_hadith(obj)
        except Exception as e:
            dropped.append({"ref": ref, "reason": f"fetch/parse error: {e}"})
            continue
        if parsed["status"] == "dropped":
            dropped.append({"ref": ref, "reason": parsed["reason"]})
            continue
        cand = parsed["candidate"]
        if not args.no_dorar:
            drop_reason = confirm_via_dorar(cand)
            if drop_reason:
                dropped.append({"ref": ref, "reason": drop_reason})
                continue
        if args.provider == "sunnah":
            settle_matn(cand, args.matn_only)
            if cand.get("matn_intro_stripped") is False:
                print(f"   ⚠ {ref}: the isnad is still in text_arabic, upload will refuse it - "
                      "read it, then re-run with --matn-only or trim by hand (P532)")
        results.append(annotate_candidate(cand, library))

    os.makedirs("out", exist_ok=True)
    out = "out/candidates.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    # P173: drops used to exist only as console output. A daif drop is final,
    # but a CITATION drop is not a ruling on the hadith -- it means Dorar's
    # source was a commentary, a grading work with its own numbering, or a
    # collection outside the curated map. Those are a human's call (G2: a
    # human admits, never a similarity score), so they are written out instead
    # of lost. Nothing here enters the pipeline; this is a review queue.
    dropped_out = "out/candidates-dropped.json"
    with open(dropped_out, "w", encoding="utf-8") as f:
        json.dump(dropped, f, ensure_ascii=False, indent=2)

    new = sum(1 for r in results if r["queue_status"] == "new")
    dup = sum(1 for r in results if r["queue_status"] == "duplicate")
    fz = sum(1 for r in results if r["queue_status"] == "review_fuzzy")
    confirmed = sum(1 for r in results if r.get("grade_confirmed"))
    print("━" * 40)
    print(f"✅ {len(results)} candidates → {out}  (NO DB writes)")
    print(f"   new: {new}  ·  hard-duplicate: {dup}  ·  fuzzy-review: {fz}")
    print(f"   grade confirmed by Dorar: {confirmed}  ·  unconfirmed: {len(results) - confirmed}")
    pending = sum(1 for r in results if r.get("citation_pending"))
    if pending:
        print(f"   ⚠ citation still pending: {pending} (should be 0 — these cannot be promoted)")
    print(f"🗑  dropped at door: {len(dropped)} → {dropped_out}")
    for d in dropped[:10]:
        print(f"    {d['ref']}: {d['reason']}")
    print("━" * 40)


if __name__ == "__main__":
    main()
