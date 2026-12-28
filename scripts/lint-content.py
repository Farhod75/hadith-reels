#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lint-content.py - deterministic pre-TTS checks on generated reel text.

Encodes the defects caught by human review in P105, P111, P115 and P124.
Warn-only: it never blocks and never edits. Every finding is a heuristic - read
the line it points at and decide. A clean run does NOT mean the text is
correct; it means these seven known failure modes are absent.

USAGE
  python scripts/lint-content.py draft.txt --lang uz
  python scripts/lint-content.py draft.txt --lang tj --matn "Банда ба Парвардигораш..."

INPUT FORMAT - the same S:/M:/H:/C: blocks you already paste:

  S: story text...
  M: moral text...
  H: seerah text...
  C: caption text...

A block runs until the next label or end of file.

  --lang   en | ru | uz | tj | ar   (required)
  --matn   the hadith text from hadith_library, for the simile check.
           Without it, check 4 flags every simile marker.

TWO CLASSES OF CHECK
  CONTENT  (6) - what a block says: divine name, unnamed authority, seerah
                 source, fabricated book/chapter claim, invented simile,
                 meaning inversion.
  STRUCTURE (2) - the SHAPE of the file: a missing block, and two blocks that
                 are identical. Added after the Muslim #2999 kids set, where
                 both fired and neither was caught by anything automated (P124).
                 No per-block check can see these - they compare blocks against
                 each other and against the expected shape.
"""

import argparse
import re
import sys
import unicodedata

# ---------------------------------------------------------------- config

DIVINE_NAME = {
    'en': 'Allah',
    'ru': 'Аллах',
    'uz': 'Аллоҳ',
    'tj': 'Аллоҳ',
    'ar': 'الله',
}

# Substitutes for the divine name. NOT the same as Rabb/Lord, which is a
# different word in the matn and is allowed - see ALLOWED_RABB.
DIVINE_SUBSTITUTES = {
    'en': [r'\bGod\b', r"\bGod's\b"],
    'ru': [r'\bБог\b', r'\bБога\b', r'\bБогу\b', r'\bБогом\b', r'\bБоге\b'],
    'uz': [r'\bХудо\b', r'\bХудога\b', r'\bХудони\b', r'\bXudo\b'],
    'tj': [r'\bХудо\b', r'\bХудоро\b', r'\bХудованд\b'],
    'ar': [],
}

ALLOWED_RABB = {
    'en': ['Lord'],
    'ru': ['Господь', 'Господу', 'Господа', 'Господом'],
    'uz': ['Рабби', 'Раббига', 'Раббим', 'Парвардигор'],
    'tj': ['Парвардигор', 'Парвардигораш', 'Раббаш'],
    'ar': ['رب', 'ربه'],
}

# P111 / P105: appeals to unnamed scholarly authority.
# P111 / P105: appeals to unnamed scholarly authority.
# P149: the EN patterns required a verb from a fixed list IMMEDIATELY after
# "scholars". R062 published with "scholars have suggested" — `suggested` was
# not in the list, and `have` sat between noun and verb, so the pattern could
# not match on two counts. RU caught the identical phrase because its pattern
# matches the bare noun. Every language now matches the NOUN; a named authority
# is the exception, and naming one means the noun is not standing alone.
UNNAMED_AUTHORITY = {
    'en': [r'\bscholars\b', r'\bthe\s+ulama\b', r'\bit\s+is\s+said\s+that\b',
           r'\bsome\s+say\b', r'\bmany\s+believe\b'],
    'ru': [r'\bУчён?ые\b', r'\bучён?ые\b', r'\bуламо\b', r'\bбогословы\b',
           r'\bнекоторые\s+говорят\b'],
    'uz': [r'\bУламолар\b', r'\bуламо\b', r'\bолимлар\b'],
    'tj': [r'\bОлимон\b', r'\bолимон\b', r'\bуламо\b'],
    'ar': [r'العلماء'],
}

# P115: seerah titles must not appear at all unless a passage is cited -
# including in negative claims ("neither X nor Y records...").
SEERAH_TITLES = [
    'Ar-Raheeq', 'Al-Makhtum', 'Raheeq Al-Makhtum', 'Sealed Nectar',
    'Ар-Рахик', 'Аль-Махтум', 'Усва', 'Усваи',   # P448: no bare 'Хасана'/'Hasana' - it is
    'Uswa', 'Усва аль-Хасана', 'Сират', 'Sirah', 'Seerah',   # al-Hasan's name (RU 'аль-Хасана', #5997)
    'Ибн Хишам', 'Ibn Hisham', 'Ибн Исхак', 'Ibn Ishaq',
]

NEGATION_NEAR_SOURCE = [
    'not', 'no ', 'neither', 'nor', 'nothing', "doesn't", 'does not',
    'не ', 'ни ', 'нет', 'без',
    'эмас', 'йўқ', 'келтирилмаган', 'кўрсатилмаган',
    'нест', 'накардааст', 'намекунад', 'сабт накард',
]

# P111 rule 14: comparisons not present in the matn.
SIMILE_MARKERS = {
    'en': [r'\blike\b', r'\bas if\b', r'\bimagine\b', r'\bit is as\b',
           r'\bsimilar to\b', r'\bjust as\b'],
    # P191: was r'\bподобно\b' — the adverb only. Russian renders مثل as the
    # SHORT ADJECTIVE «подобен/подобна/подобный» far more often, and #2628's
    # story used it twice while this check reported nothing. Stem match now.
    'ru': [r'\bподоб\w*', r'\bсловно\b', r'\bкак будто\b', r'\bбудто\b',
           r'\bпредставь', r'\bнапоминает\b'],
    # P191: «қиёслаб» (comparing) was missing and is the natural verb — #2628's
    # Uzbek story opened with it and this check saw nothing.
    'uz': [r'\bкаби\b', r'\bкабидир\b', r'\bўхшаш\b', r'\bхудди\b',
           r'\bтасаввур қил', r'\bмисоли\b', r'\bқиёсла\w*'],
    'tj': [r'\bмонанди\b', r'\bмисли\b', r'\bчун\b', r'\bҳамчун\b',
           r'\bтасаввур кун', r'\bгӯё\b'],
    'ar': [r'كأن', r'مثل'],
}

# P111 rule 15: rendering a station of closeness as lowly.
INVERSION_TERMS = {
    'en': [r'\blowest\b', r'\blowly\b', r'\bleast\b', r'\binferior\b'],
    'ru': [r'\bнизшее\b', r'\bнизшая\b', r'\bсамое низкое\b', r'\bничтожн'],
    'uz': [r'\bпастки\b', r'\bэнг паст\b', r'\bқуйи даража'],
    'tj': [r'\bпоинтарин\b', r'\bпасттарин\b', r'\bкамтарин\b'],
    'ar': [],
}

BLOCK_NAMES = {'S': 'STORY', 'M': 'MORAL', 'H': 'SEERAH', 'C': 'CAPTION'}

# ---------------------------------------------------------------- helpers


class Finding:
    def __init__(self, level, check, block, line_no, line, note):
        self.level = level
        self.check = check
        self.block = block
        self.line_no = line_no
        self.line = line.strip()
        self.note = note


ATTRIBUTION_MARKERS = (
    # any clause that IS the attribution is not an addition to it
    r'prophet|messenger|said|skazal|prorok|aytdilar|payghambar|farmudand|'
    r'payomabar|\u043f\u0440\u043e\u0440\u043e\u043a|\u0441\u043a\u0430\u0437\u0430\u043b|'
    r'\u043f\u0430\u0439\u0493\u0430\u043c\u0431\u0430\u0440|\u0430\u0439\u0442\u0434\u0438\u043b\u0430\u0440|'
    r'\u043f\u0430\u0451\u043c\u0431\u0430\u0440|\u0444\u0430\u0440\u043c\u0443\u0434\u0430\u043d\u0434|\ufdfa'
)


def parse_blocks(text):
    """Split S:/M:/H:/C: labelled text into blocks, keeping line numbers."""
    blocks = {}
    current = None
    for i, raw in enumerate(text.splitlines(), start=1):
        m = re.match(r'^\s*([SMHC])\s*:\s*(.*)$', raw)
        if m:
            current = m.group(1)
            blocks.setdefault(current, []).append((i, m.group(2)))
        elif current:
            blocks[current].append((i, raw))
    return blocks


def sentences(line):
    """Rough sentence split that works across Latin and Cyrillic."""
    return [s for s in re.split(r'(?<=[.!?。])\s+', line) if s.strip()]


def scan(blocks, patterns, level, check, note, flags=re.IGNORECASE):
    out = []
    for key, lines in blocks.items():
        for line_no, line in lines:
            for pat in patterns:
                if re.search(pat, line, flags):
                    out.append(Finding(level, check, BLOCK_NAMES[key],
                                       line_no, line, note))
                    break
    return out


def normalise(s):
    """Casefold + strip diacritics for loose matn comparison."""
    s = unicodedata.normalize('NFKD', s.casefold())
    return ''.join(c for c in s if not unicodedata.combining(c))


def block_body(lines):
    """Join a block's lines into one comparable string."""
    return ' '.join(l.strip() for _, l in lines).strip()


# ---------------------------------------------------------------- checks
# ---- content ------------------------------------------------------------


def check_divine_name(blocks, lang):
    subs = DIVINE_SUBSTITUTES.get(lang, [])
    if not subs:
        return []
    correct = DIVINE_NAME[lang]
    allowed = ', '.join(ALLOWED_RABB.get(lang, []))
    note = (f'substitute for the divine name - use "{correct}". '
            f'(Rabb/Lord IS allowed where the matn says it: {allowed})')
    return scan(blocks, subs, 'FAIL', 'divine-name', note, flags=0)
# P139: the divine name in the wrong grammatical case. check_divine_name above
# validates WHICH name is used; nothing validated its form. R043 shipped
# "благодарит Аллах" where the accusative "Аллаха" was required.
#
# Russian declines Аллах: Аллаха (gen/acc), Аллаху (dat), Аллахом (inst),
# Аллахе (prep). Deciding which case a clause requires needs a parser, so this
# does not attempt that. It flags two collocations that have NO legitimate
# form with the nominative — the same philosophy as the backtick check in P136:
# a pattern with no correct use, checked deterministically.
DIVINE_CASE_RU = [
    # transitive verbs governing the accusative, followed by nominative
    r'\b(благодар\w+|проси\w*|попроси\w*|помни\w*|любит?\w*|'
    r'слав\w+|восхвал\w+|бойся|боится|боятся)\s+Аллах\b',
    # prepositions governing an oblique case, followed by nominative.
    # NOTE: "о"/"об" are deliberately absent — "О Аллах!" is the vocative and
    # is correct. Including them would flag every dua.
    r'\b(к|ко|от|у|для|с|со|перед|про|без|ради|кроме)\s+Аллах\b',
]


def check_divine_name_case(blocks, lang):
    if lang != 'ru':
        return []
    note = ('divine name in the nominative where the grammar requires an '
            'oblique case - e.g. "благодари Аллаха", not "благодари Аллах". '
            'Vocative "О Аллах!" is correct and is not flagged.')
    return scan(blocks, DIVINE_CASE_RU, 'FAIL', 'divine-name-case', note,
                flags=0)


def check_unnamed_authority(blocks, lang):
    pats = UNNAMED_AUTHORITY.get(lang, [])
    note = ('appeal to unnamed authority (P111/P105) - state the meaning '
            'directly, with no speaker, or name and verify a real source')
    return scan(blocks, pats, 'FAIL', 'unnamed-authority', note)


def check_seerah_source(blocks):
    """P115: a seerah title may not appear unless a passage is cited -
    including inside a negative claim."""
    out = []
    for key, lines in blocks.items():
        for line_no, line in lines:
            for title in SEERAH_TITLES:
                if title.lower() in line.lower():
                    negated = any(n in line.lower()
                                  for n in NEGATION_NEAR_SOURCE)
                    if negated:
                        note = ('P115: seerah source named in a NEGATIVE '
                                'claim - implies you consulted it. Say '
                                'nothing about sources at all.')
                        lvl = 'FAIL'
                    else:
                        note = ('seerah source named - confirm a specific '
                                'documented passage about THIS hadith is '
                                'actually being cited')
                        lvl = 'WARN'
                    out.append(Finding(lvl, 'seerah-source',
                                       BLOCK_NAMES[key], line_no, line, note))
                    break
    return out


BOOK_CLAIM = [
    r'китоб\w*',
    r'боб\w*',
    r'книг\w*',
    r'глав\w*',
    r'\bbook\b',
    r'\bkitab\b',
    r'\bchapter\b',
    r'\bbab\b',
    r'раздел\w*',
    r'бўлим\w*',
]

# P520: the kitab names an H block is likely to say, per language, so a named book can be
# compared with the library row's `book` column (English, verbatim from the source page).
BOOK_NAMES = {
    'riqaq/zuhd': r'riqaq|softening|zuhd|смягча|смягчени|аскет|риқоқ|зуҳд|юмшат|нармкун',
    'faith': r'\bfaith\b|belief|\biman\b|\bвер[аыеуо]\b|иман|иймон|имон',
    'tawhid': r'tawh?id|oneness|monotheism|единобож|тавҳид|яккахуд',
    'adab': r'\badab\b|manners|нравств|этикет|благовоспит|адаб',
    'zakat': r'zakat|закят|закот|закят',
    'prayer': r'prayer|salah|salat|молитв|намаз|намоз',
    'fasting': r'fasting|\bsaw?um\b|\bsawm\b|\bпост[ае]?\b|рўза|рӯза',
    'supplication': r'supplication|invocation|мольб|\bдуа\b|\bдуо',
    'repentance': r'repent|tawbah|покаян|тавба',
    'hajj': r'\bhajj\b|хадж|ҳаж',
    'marriage': r'wedlock|nikah|marriage|брак|никах|никоҳ',
    'sales': r'\bsales?\b|bargains|торгов|купл|савдо|байъ',
    'knowledge': r'knowledge|\bilm\b|знани|\bилм',
    'virtues': r'virtue|достоинств|фазилат|фазоил',
    'jihad': r'jihad|джихад|жиҳод|ҷиҳод',
    'purification': r'purification|очищени|таҳорат',
}


def book_names(text):
    return {k for k, pat in BOOK_NAMES.items() if re.search(pat, text, re.IGNORECASE)}


def check_book_claim(blocks, book=''):
    """P287/P520: the H block naming a book or chapter of the collection.

    The library row's `book` column is the only source for that name. With the
    column passed (--book): the same kitab is silent, a different one FAILS, a
    name this table does not know, or an empty column, is a WARN.
    """
    out = []
    have = book_names(book or '')
    for line_no, line in blocks.get('H', []):
        said = set()
        hit = False
        for pat in BOOK_CLAIM:
            for m in re.finditer(pat, line, re.IGNORECASE | re.UNICODE):
                hit = True
                said |= book_names(line[max(0, m.start() - 45):m.end() + 45])
        if not hit or (said & have):
            continue
        if said and have:
            out.append(Finding(
                'FAIL', 'book-claim', BLOCK_NAMES['H'], line_no, line,
                'names another book: the text says %s, the library row says "%s"'
                % (', '.join(sorted(said)), book)))
        else:
            out.append(Finding(
                'WARN', 'book-claim', BLOCK_NAMES['H'], line_no, line,
                'names a book or chapter that cannot be checked - library `book`: '
                '"%s". Confirm on a Tier 1 page, or cite the number alone'
                % (book or 'EMPTY')))
    return out


def check_simile(blocks, lang, matn):
    """P111 rule 14: comparisons not in the matn."""
    pats = SIMILE_MARKERS.get(lang, [])
    matn_n = normalise(matn) if matn else None
    out = []
    for key, lines in blocks.items():
        for line_no, line in lines:
            for sent in sentences(line):
                hit = None
                for pat in pats:
                    if re.search(pat, sent, re.IGNORECASE):
                        hit = pat
                        break
                if not hit:
                    continue
                if matn_n:
                    # the matn's OWN comparison is fine - if the sentence
                    # shares substantial vocabulary with the matn, downgrade.
                    words = [w for w in re.findall(r'\w{5,}', normalise(sent))]
                    shared = sum(1 for w in words if w in matn_n)
                    if words and shared >= 2:
                        lvl, note = ('INFO',
                                     'comparison appears to come from the '
                                     'matn itself - verify, then ignore')
                    else:
                        lvl, note = ('WARN',
                                     'P111 r14: comparison NOT found in the '
                                     'matn - inventing what something is '
                                     'LIKE is fabrication')
                else:
                    lvl, note = ('WARN',
                                 'simile marker - pass --matn to check it '
                                 'against the hadith text')
                out.append(Finding(lvl, 'simile', BLOCK_NAMES[key],
                                   line_no, sent, note))
    return out



# P207: the sentence boundary must survive a closing quote mark. The original
# split was (?<=[.!?])\s+ , which needs the period immediately before the
# space. A correctly punctuated story block writes  him.' Sadaqah  - period,
# apostrophe, space - so the lookbehind failed, no split happened, the whole
# line stayed one clause, and that clause contained an attribution marker and
# was skipped. The check was blindest on exactly the input it was written for.
CLAUSE_SPLIT = r'(?<=[.!?])[\'\"\u00bb\u201d\u2019]?\s+|\s[\u2014\u2013-]\s|;'


def check_quote_addition(blocks, lang, matn):
    """P111 r18/r22: a clause inside the STORY block that is not in the matn.

    Rule 18 has forbidden additions inside the attribution since the #2628 set
    and it was still broken on Sahih Muslim #2759 - the Tajik story block
    appended commentary about the door of repentance closing after the matn
    ended, INSIDE the Prophet's SAW quotation. Rules are written in English and
    hold best in English; the two languages with no subtitle pass are the two
    that broke them. So this check does not read rules, it reads vocabulary:
    every clause of the story block must share words with the hadith it claims
    to be quoting. An appended clause shares almost none.

    Clause-level, not sentence-level: the #2759 addition rode in after an em
    dash inside the same sentence, so a sentence split would have scored the
    whole sentence as mostly-matn and passed it.
    """
    if not matn:
        return [Finding('INFO', 'quote-addition', BLOCK_NAMES['S'], 0, '',
                        'pass --matn to check the story block against the '
                        'hadith text')]
    matn_n = normalise(matn)
    out = []
    for line_no, line in blocks.get('S', []):
        for clause in re.split(CLAUSE_SPLIT, line):
            clause = clause.strip()
            if not clause:
                continue
            if re.search(ATTRIBUTION_MARKERS, clause, re.IGNORECASE):
                continue
            words = re.findall(r'\w{5,}', normalise(clause))
            if len(words) < 3:
                continue
            shared = sum(1 for w in words if w in matn_n)
            if shared / len(words) < 0.34:
                out.append(Finding(
                    'WARN', 'quote-addition', BLOCK_NAMES['S'], line_no, clause,
                    'P111 r18: this clause shares %d of %d words with the matn '
                    '- commentary appended inside the quotation reads as part '
                    'of what he SAID. Correct scholarship belongs in H.'
                    % (shared, len(words))))
    return out


# P213: an abbreviated companion honorific reaches TTS unexpanded.
# cleanForTTS handles every written form of the PROPHET's honorific - the
# glyph, (pbuh), (saw), (s.a.w.), p.b.u.h - and no companion honorific at all.
# On at-tirmidhi-3895 EN the draft's "(RA)" went to ElevenLabs raw and was
# voiced as "radiyallah": truncated, since the feminine form needs *anha*.
# Non-deterministic, so a re-run can produce something different again.
#
# This is a CHECK and not an expansion, deliberately. (RA) is gender-neutral
# in writing and gendered in speech - anha for Aisha, anhu for Abu Hurairah -
# and cleanForTTS cannot know which companion is meant. The draft can.
# Only S and M are narrated; H and C are read, where the abbreviation is fine.
COMPANION_ABBREV = re.compile(
    r'\(\s*(?:r\.?\s*a\.?|r\.?\s*anh[ua]|raa|\u0440\.?\s*\u0430\.?)\s*\)',
    re.IGNORECASE)

SPELLED = {
    'en': '"may Allah be pleased with him" / "...with her"',
    'ru': '\u00ab\u0434\u0430 \u0431\u0443\u0434\u0435\u0442 \u0434\u043e\u0432\u043e\u043b\u0435\u043d \u0438\u043c \u0410\u043b\u043b\u0430\u0445\u00bb / \u00ab...\u0435\u044e \u0410\u043b\u043b\u0430\u0445\u00bb',
    'uz': '\u00ab\u0440\u043e\u0437\u0438\u044f\u043b\u043b\u043e\u04b3\u0443 \u0430\u043d\u04b3\u0443\u00bb / \u00ab...\u0430\u043d\u04b3\u043e\u00bb',
    'tj': '\u00ab\u0440\u0430\u0437\u0438\u044f\u043b\u043b\u043e\u04b3\u0443 \u0430\u043d\u04b3\u0443\u00bb / \u00ab...\u0430\u043d\u04b3\u043e\u00bb',
}


def check_companion_honorific(blocks, lang):
    """P213: companion honorific left abbreviated in a NARRATED block."""
    out = []
    for key in ('S', 'M'):
        for line_no, line in blocks.get(key, []):
            for m in COMPANION_ABBREV.finditer(line):
                out.append(Finding(
                    'WARN', 'companion-honorific', BLOCK_NAMES[key], line_no,
                    line,
                    "P213: %s is narrated. cleanForTTS expands the Prophet's "
                    "honorific and NO companion honorific, so this reaches the "
                    "voice as-is and it guesses - on #3895 it produced the "
                    "truncated \"radiyallah\". Spell it out: %s"
                    % (m.group(0), SPELLED.get(lang, 'the full form'))))
    return out


def check_inversion(blocks, lang):
    pats = INVERSION_TERMS.get(lang, [])
    note = ('P111 r15: possible meaning inversion - if the hadith describes '
            'closeness, honour or elevation, do not render it as lowly')
    return scan(blocks, pats, 'WARN', 'inversion', note)

# ---- script integrity (P161) --------------------------------------------
# audit-library.py catches this class on LIBRARY rows; nothing checked the
# GENERATOR's output. R081 came back with ӱ U+04F1 where Tajik uses ӯ U+04EF,
# twice in H, from a DB row that was clean. Caught by eye, not by tooling.

RU_BASE = set('абвгдеёжзийклмнопрстуфхцчшщъыьэюя')

CYRILLIC_OK = {
    'ru': RU_BASE,
    'uz': RU_BASE | set('ўқғҳ'),
    'tj': RU_BASE | set('ғӣқӯҳҷ'),
}

CYR_CHAR = re.compile(r'[\u0400-\u052F]')
LAT_CHAR = re.compile(r'[A-Za-z]')


def check_script(blocks, lang):
    """Wrong-alphabet Cyrillic, and Latin/Cyrillic mixed words.

    S/M/H only. The C block legitimately mixes scripts - Arabic matn, Latin
    collection name in parentheses, Latin hashtags - so scanning it is noise.
    """
    allowed = CYRILLIC_OK.get(lang)
    if not allowed:
        return []                      # en/ar are not Cyrillic lanes

    out = []
    for key in ('S', 'M', 'H'):
        for line_no, line in blocks.get(key, []):
            bad = sorted({c for c in line
                          if CYR_CHAR.match(c) and c.lower() not in allowed})
            if bad:
                detail = ', '.join('%s U+%04X' % (c, ord(c)) for c in bad)
                out.append(Finding(
                    'FAIL', 'wrong-alphabet', BLOCK_NAMES[key], line_no, line,
                    'not in the %s Cyrillic alphabet: %s. Compare against the '
                    'DB row - the generator can introduce these from a clean '
                    'source.' % (lang.upper(), detail)))

            for word in re.findall(r'\S+', line):
                if CYR_CHAR.search(word) and LAT_CHAR.search(word):
                    out.append(Finding(
                        'FAIL', 'mixed-script', BLOCK_NAMES[key], line_no, line,
                        '"%s" mixes Cyrillic and Latin letters - homoglyph '
                        'substitution (R027 class).' % word))
    return out

# ---- structure ----------------------------------------------------------


def check_missing_block(blocks):
    """A dropped label silently MERGES two blocks.

    TJ kids #2999 lost its C: label and the caption title was absorbed into
    the end of the seerah block. Nothing failed, nothing looked wrong, and the
    only signal this script gave was a quiet 'note:' line printed above
    'no findings.' - easy to read straight past, which is what happened.
    Promoted to a real Finding so it sorts, counts, and is impossible to miss.
    """
    missing = [k for k in 'SMHC' if k not in blocks]
    if not missing:
        return []
    names = ', '.join(f'{k} ({BLOCK_NAMES[k]})' for k in missing)
    return [Finding(
        'WARN', 'missing-block', 'FILE', 0, '',
        f'no {names} block. If the generation dropped a label, that block\'s '
        f'text is now sitting INSIDE the previous one - check the end of the '
        f'block above it before assuming the content is simply absent. '
        f'If the MISSING one is S, suspect the file instead: a leading BOM '
        f'used to hide it (P186, fixed by utf-8-sig above).')]


def check_duplicate_blocks(blocks):
    """Two blocks with identical text.

    RU kids #2999 returned S and M as the same paragraph, verbatim - the
    narration would have repeated itself word for word mid-reel. Caught by
    reading; no per-block check can see it, because each block is individually
    fine. It is only visible by comparing blocks against each other.
    """
    out = []
    joined = [(k, block_body(v)) for k, v in blocks.items() if block_body(v)]
    for i in range(len(joined)):
        for j in range(i + 1, len(joined)):
            (ka, a), (kb, b) = joined[i], joined[j]
            if a == b:
                out.append(Finding(
                    'FAIL', 'duplicate-block', BLOCK_NAMES[kb],
                    blocks[kb][0][0], b,
                    f'identical to the {BLOCK_NAMES[ka]} block. Each block '
                    f'must say something different - S and M identical means '
                    f'the reel narrates the same paragraph twice.'))
    return out


# P400 (OPEN_ITEMS P315): the S/M seam. check_duplicate_blocks fires only when two blocks
# are IDENTICAL, so a moral that opens by repeating the story's closing sentence passed -
# R158 cue 6 read "So treat women well. Treat women well.", merging the Prophet's words
# with ours, and stt-validate cannot see it (the SRT matched the draft). Mechanical check:
# any run of SEAM_RUN words shared by the last sentence of S and the first sentence of M.
SEAM_RUN = 3
_WORD = re.compile(r"[^\W\d_]+(?:['\u2019\u02bc\u02bb][^\W\d_]+)?", re.UNICODE)


# Words that do not make a repetition on their own: function words, and the honorific and
# attribution formulas every block may carry (tirmidhi-1161 EN: "the Prophet ﷺ" in both).
_SEAM_STOP = set(normalise(w) for w in (
    'the a an of to and in on for is are was be that who which it its his her their your you we '
    'и в во не на с со что кто к ко по за от до из у о об а но же ли как его её их ваш ваши '
    'ва билан учун ҳам ки бу у уни унинг ва ба дар аз бо ин он ҳар касе барои '
    'prophet messenger allah peace be upon him sallallahu alayhi wa sallam '
    'пророк посланник аллах аллаха мир ему пайғамбар соллаллоҳу алайҳи саллам паёмбар расулуллоҳ аллоҳ'
).split())


def _seam_words(s):
    # Arabic-script words in a translated block are honorifics (صلى الله عليه وسلم): skipped
    return [normalise(w) for w in _WORD.findall(s or '') if not re.search('[\u0600-\u06ff]', w)]


def _content(gram):
    return sum(1 for w in gram if w not in _SEAM_STOP)


def seam_overlap(story, moral, run=SEAM_RUN):
    """Word runs of length `run` shared by the last sentence of `story` and the first
    sentence of `moral`, in the moral's order. PURE."""
    s_sent = sentences(story)
    m_sent = sentences(moral)
    if not s_sent or not m_sent:
        return []
    a, b = _seam_words(s_sent[-1]), _seam_words(m_sent[0])
    grams = {tuple(a[i:i + run]) for i in range(len(a) - run + 1)}
    out = []
    for i in range(len(b) - run + 1):
        g = tuple(b[i:i + run])
        if g in grams and _content(g) >= 2 and ' '.join(g) not in out:
            out.append(' '.join(g))
    return out


def check_seam(blocks):
    if 'S' not in blocks or 'M' not in blocks:
        return []
    shared = seam_overlap(block_body(blocks['S']), block_body(blocks['M']))
    if not shared:
        return []
    return [Finding(
        'WARN', 'seam-repeat', BLOCK_NAMES['M'], blocks['M'][0][0], block_body(blocks['M']),
        'the moral opens with words the story ends on (%s). Read the seam aloud: the '
        'narration says them twice, and the listener cannot tell where the Prophet\'s '
        'words end and ours begin (P315).' % '; '.join(shared[:3]))]


# ---------------------------------------------------------------- main


def main():
    ap = argparse.ArgumentParser(
        description='Deterministic pre-TTS checks on generated reel text.')
    ap.add_argument('file', help='text file with S:/M:/H:/C: blocks')
    ap.add_argument('--lang', required=True,
                    choices=['en', 'ru', 'uz', 'tj', 'ar'])
    ap.add_argument('--matn', default='',
                    help='hadith text from hadith_library (simile + quote-addition checks)')
    ap.add_argument('--book', default='',
                    help='hadith_library `book` column (book-claim check, P520)')
    args = ap.parse_args()

    try:
        # P186: utf-8-sig, not utf-8. PowerShell 5.1's Set-Content/Out-File
        # -Encoding utf8 writes a BOM, so line 1 arrives as '\ufeffS: ...'.
        # U+FEFF is a format character, NOT whitespace, so parse_blocks's
        # ^\s*([SMHC])\s*: misses it and ONLY the first block ever vanishes --
        # then check_missing_block tells you to look inside the block above it,
        # which does not exist. utf-8-sig strips a BOM if present and is
        # identical to utf-8 when it is not.
        with open(args.file, encoding='utf-8-sig') as fh:
            text = fh.read()
    except FileNotFoundError:
        print(f'FAILED: no such file: {args.file}')
        return 2
    except UnicodeDecodeError:
        print(f'FAILED: {args.file} is not UTF-8. Re-save it as UTF-8.')
        return 2

    blocks = parse_blocks(text)
    if not blocks:
        print('FAILED: no S:/M:/H:/C: blocks found. Check the input format.')
        return 2

        # Each entry is (name, callable). The summary line counts this list, so the
    # number it prints cannot drift from the checks that actually ran — P139
    # found "these seven checks" hardcoded after the eighth was added, the same
    # shape as P135's hardcoded "1.0s gap".
    checks = [
        # structure first - a missing or duplicated block changes what the
        # content checks below are even looking at
        ('missing-block',     lambda: check_missing_block(blocks)),
        ('duplicate-blocks',  lambda: check_duplicate_blocks(blocks)),
        ('seam-repeat',       lambda: check_seam(blocks)),
        ('script-integrity',  lambda: check_script(blocks, args.lang)),
        # content
        ('divine-name',       lambda: check_divine_name(blocks, args.lang)),
        ('divine-name-case',  lambda: check_divine_name_case(blocks, args.lang)),
        ('unnamed-authority', lambda: check_unnamed_authority(blocks, args.lang)),
        ('seerah-source',     lambda: check_seerah_source(blocks)),
        ('book-claim',        lambda: check_book_claim(blocks, args.book)),
        ('simile',            lambda: check_simile(blocks, args.lang, args.matn)),
        ('quote-addition',    lambda: check_quote_addition(blocks, args.lang, args.matn)),
        ('companion-honorific', lambda: check_companion_honorific(blocks, args.lang)),
        ('inversion',         lambda: check_inversion(blocks, args.lang)),
    ]
    findings = []
    for _name, fn in checks:
        findings += fn()

    order = {'FAIL': 0, 'WARN': 1, 'INFO': 2}
    findings.sort(key=lambda f: (order[f.level], f.line_no))

    width = 64
    print()
    print('=' * width)
    print(f' content lint - {args.file}  (lang: {args.lang})')
    print('=' * width)

    if not findings:
        print('  no findings.')
    else:
        for f in findings:
            print()
            print(f'  [{f.level}] {f.check}  -  {f.block}, line {f.line_no}')
            if f.line:
                print(f'    {f.line[:150]}')
            print(f'    -> {f.note}')

    counts = {lvl: sum(1 for f in findings if f.level == lvl)
              for lvl in ('FAIL', 'WARN', 'INFO')}
    print()
    print('-' * width)
    print(f"  {counts['FAIL']} fail   {counts['WARN']} warn   "
          f"{counts['INFO']} info")
    if not args.matn:
        print('  (no --matn given; simile findings are unverified)')
    print('  warn-only: nothing was blocked or changed. Human review still')
    print(f'  decides - a clean run only means these {len(checks)} checks passed.')
    print('-' * width)
    print()
    return 0


if __name__ == '__main__':
    sys.exit(main())
