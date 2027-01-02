// P150 — localised reference line.
//
// WHY. The caption's reference read `📖 Jami at-Tirmidhi #1956, Abu Dharr` —
// Latin, on a Cyrillic caption, on every RU/UZ/TJ reel. Some readers read only
// their own language; a Latin string in the middle of a Tajik caption is a
// foreign object to them.
//
// BOTH FORMS FOR THE COLLECTION, one for the narrator. The collection name plus
// the hadith number is the CITATION — it is what someone types to check the
// hadith independently, so the Latin form has to survive. The narrator is not
// part of that lookup, so it is localised only and the line stays readable.
//
//   📖 Ҷомеъи Тирмизӣ (Jami at-Tirmidhi) №1956, Абӯзарр
//
// UNMAPPED NAMES FALL BACK to their English form rather than vanishing. A new
// collection or narrator appearing in the library should look wrong in the
// caption, not disappear from it.

// h: the honorific's form for a narrator - 'm' (default) анҳу / him, 'f' анҳо /
// her, 'pair' анҳумо / them, for a companion whose father was a companion too.
// Read by scripts/lib/narrator_leadin.py for the spoken lead-in (P337).
export type Forms = { ru: string; uz: string; tj: string; h?: 'm' | 'f' | 'pair' }

export const COLLECTIONS: Record<string, Forms> = {
  'Sahih al-Bukhari': { ru: 'Сахих аль-Бухари',  uz: 'Саҳиҳ ал-Бухорий',  tj: 'Саҳеҳи Бухорӣ' },
  'Sahih Muslim':     { ru: 'Сахих Муслим',      uz: 'Саҳиҳ Муслим',      tj: 'Саҳеҳи Муслим' },
  'Jami at-Tirmidhi': { ru: 'Джами ат-Тирмизи',  uz: 'Жомеъ ат-Термизий', tj: 'Ҷомеъи Тирмизӣ' },
  'Sunan Abu Dawud':  { ru: 'Сунан Абу Дауд',    uz: 'Сунан Абу Довуд',   tj: 'Сунани Абӯдовуд' },
  'Sunan an-Nasai':   { ru: 'Сунан ан-Насаи',    uz: 'Сунан ан-Насоий',   tj: 'Сунани Насоӣ' },
  'Sunan Ibn Majah':  { ru: 'Сунан Ибн Маджа',   uz: 'Сунан Ибн Можа',    tj: 'Сунани Ибни Моҷа' },
  'Musnad Ahmad':     { ru: 'Муснад Ахмад',      uz: 'Муснад Аҳмад',      tj: 'Муснади Аҳмад' },
}

// Narrators present in the library. Tajik drops the "ibn" to the izafet form
// (Абӯмусои Ашъарӣ, Ҷобир ибни Абдуллоҳ) — that is normal Tajik usage, not an
// inconsistency with the Uzbek forms.
export const NARRATORS: Record<string, Forms> = {
  'Abu Hurairah':          { ru: 'Абу Хурайра',            uz: 'Абу Ҳурайра',           tj: 'Абӯҳурайра' },
  'Abu Huraira':           { ru: 'Абу Хурайра',            uz: 'Абу Ҳурайра',           tj: 'Абӯҳурайра' },
  'Anas ibn Malik':        { ru: 'Анас ибн Малик',         uz: 'Анас ибн Молик',        tj: 'Анас ибни Молик' },
  'Abdullah ibn Amr':      { ru: 'Абдуллах ибн Амр',       uz: 'Абдуллоҳ ибн Амр',      tj: 'Абдуллоҳ ибни Амр', h: 'pair' },
  'Abdullah ibn Masud':    { ru: 'Абдуллах ибн Масуд',     uz: 'Абдуллоҳ ибн Масъуд',   tj: 'Абдуллоҳ ибни Масъуд' },
  'Abu Bakra':             { ru: 'Абу Бакра',              uz: 'Абу Бакра',             tj: 'Абӯбакра' },
  'Abu Dharr':             { ru: 'Абу Зарр',               uz: 'Абу Зарр',              tj: 'Абӯзарр' },
  'Abu Darda':             { ru: 'Абу ад-Дарда',           uz: 'Абу Дардо',             tj: 'Абӯдардо' },
  'Abu Said al-Khudri':    { ru: 'Абу Саид аль-Худри',     uz: 'Абу Саид ал-Худрий',    tj: 'Абӯсаиди Худрӣ' },
  'Abu Musa al-Ashari':    { ru: 'Абу Муса аль-Ашари',     uz: 'Абу Мусо ал-Ашарий',    tj: 'Абӯмусои Ашъарӣ' },
  'Abu Malik al-Ashari':   { ru: 'Абу Малик аль-Ашари',    uz: 'Абу Молик ал-Ашарий',   tj: 'Абӯмолики Ашъарӣ' },
  'Aisha':                 { ru: 'Аиша',                   uz: 'Оиша',                  tj: 'Оиша', h: 'f' },
  'Ibn Umar':              { ru: 'Ибн Умар',               uz: 'Ибн Умар',              tj: 'Ибни Умар', h: 'pair' },
  'Ibn Abbas':             { ru: 'Ибн Аббас',              uz: 'Ибн Аббос',             tj: 'Ибни Аббос', h: 'pair' },
  'Umar ibn al-Khattab':   { ru: 'Умар ибн аль-Хаттаб',    uz: 'Умар ибн Хаттоб',       tj: 'Умар ибни Хаттоб' },
  'Uthman ibn Affan':      { ru: 'Усман ибн Аффан',        uz: 'Усмон ибн Аффон',       tj: 'Усмон ибни Аффон' },
  'Jabir ibn Abdullah':    { ru: 'Джабир ибн Абдуллах',    uz: 'Жобир ибн Абдуллоҳ',    tj: 'Ҷобир ибни Абдуллоҳ', h: 'pair' },
  'Muadh ibn Jabal':       { ru: 'Муаз ибн Джабаль',       uz: 'Муоз ибн Жабал',        tj: 'Муоз ибни Ҷабал' },
  'Suhaib':                { ru: 'Сухайб',                 uz: 'Суҳайб',                tj: 'Суҳайб' },
  "Nu'man ibn Bashir":     { ru: 'Нуман ибн Башир',        uz: 'Нўъмон ибн Башир',      tj: 'Нӯъмон ибни Башир', h: 'pair' },
  "Sahl ibn Sa'd":         { ru: 'Сахль ибн Саад',          uz: 'Саҳл ибн Саъд',         tj: 'Саҳл ибни Саъд' },
  'Adiy ibn Hatim':        { ru: 'Адий ибн Хатим',         uz: 'Адий ибн Ҳотим',        tj: 'Адӣ ибни Ҳотим' },
  'Salman al-Farisi':      { ru: 'Сальман аль-Фариси',     uz: 'Салмон ал-Форисий',     tj: 'Салмони Форсӣ' },
  'Jubayr ibn Mutim':      { ru: 'Джубайр ибн Мутим',      uz: 'Жубайр ибн Мутъим',     tj: 'Ҷубайр ибни Мутъим' },
  'Hudhayfah ibn al-Yaman': { ru: 'Хузайфа ибн аль-Яман', uz: 'Ҳузайфа ибн Яман', tj: 'Ҳузайфа ибни Яман' },
  'Abu Shuraih al-Adawi':  { ru: 'Абу Шурайх аль-Адави', uz: 'Абу Шурайҳ ал-Адавий', tj: 'Абӯшурайҳи Адавӣ' },
  "Mu'awiyah ibn Jahimah": { ru: 'Муавия ибн Джахима',     uz: 'Муовия ибн Жоҳима',     tj: 'Муовия ибни Ҷоҳима' },
  "Mu'awiyah ibn Abi Sufyan": { ru: 'Муавия ибн Абу Суфьян', uz: 'Муовия ибн Абу Суфён', tj: 'Муовия ибни Абӯсуфён' },
  'Umm Salamah':           { ru: 'Умм Салама',             uz: 'Умму Салама',           tj: 'Уммӣ Салама', h: 'f' },
  'Itban ibn Malik':       { ru: 'Итбан ибн Малик',        uz: 'Итбон ибн Молик',       tj: 'Итбон ибни Молик' },
  'Shaddad ibn Aws':       { ru: 'Шаддад ибн Аус',         uz: 'Шаддод ибн Авс',        tj: 'Шаддод ибни Авс' },
  'Jarir ibn Abdullah':    { ru: 'Джарир ибн Абдуллах',    uz: 'Жарир ибн Абдуллоҳ',    tj: 'Ҷарир ибни Абдуллоҳ' },
  'Ubadah ibn as-Samit':   { ru: 'Убада ибн ас-Самит',     uz: 'Убода ибн Сомит',       tj: 'Убода ибни Сомит' },
  // P501: one matn, two companions - 'pair' gives the dual honorific
  'Abu Said al-Khudri and Abu Hurairah': { ru: 'Абу Саид аль-Худри и Абу Хурайра', uz: 'Абу Саид ал-Худрий ва Абу Ҳурайра', tj: 'Абӯсаиди Худрӣ ва Абӯҳурайра', h: 'pair' },
  "Miqdam ibn Ma'dikarib": { ru: 'Микдам ибн Мадикариб',   uz: 'Миқдом ибн Маъдикариб', tj: 'Миқдом ибни Маъдикариб' },
  'Abu Ayyub al-Ansari':   { ru: 'Абу Айюб аль-Ансари',    uz: 'Абу Айюб ал-Ансорий',   tj: 'Абӯайюби Ансорӣ' },
  // h 'pair': his father Zayd ibn Harithah is a companion too
  'Usama ibn Zayd':        { ru: 'Усама ибн Зейд',        uz: 'Усома ибн Зайд',        tj: 'Усома ибни Зайд', h: 'pair' },
  'Hasan ibn Ali':         { ru: 'Хасан ибн Али',          uz: 'Ҳасан ибн Али',         tj: 'Ҳасан ибни Алӣ', h: 'pair' },
}

/**
 * Reference line for a caption.
 *
 * EN returns the plain form. Other languages return the localised collection
 * with the Latin name in parentheses, so the citation stays verifiable, and
 * `№` rather than `#`, which is the numeral sign those languages use.
 */
export function buildRef(
  collection: string,
  hadithNumber: string | number | null | undefined,
  narrator: string,
  lang: string,
): string {
  const num = hadithNumber ? ` ${lang === 'en' ? '#' : '№'}${hadithNumber}` : ''
  if (lang === 'en' || lang === 'ar') {
    return `${collection}${num}, ${narrator}`
  }
  const c = (COLLECTIONS[collection] as any)?.[lang] as string | undefined
  const n = (NARRATORS[narrator] as any)?.[lang] as string | undefined
  const coll = c ? `${c} (${collection})` : collection
  return `${coll}${num}, ${n || narrator}`
}

// P176 — translation credit line.
//
// WHY. HadeethEnc's licence requires crediting them on every row carrying their
// text. `translation_source` holds that (P174); NULL means in-house, and an
// in-house row emits NOTHING rather than an empty label.
//
// A SEPARATE LINE from buildRef(), and a different word. The ref line is the
// CITATION — what someone types to check the hadith. Who translated it is a
// different claim. The caption already uses Источник / Манба / Сарчашма for the
// seerah source, so reusing that label here would put two identically-named
// lines in one caption pointing at two different things.
//
//   🌐 Таржима: HadeethEnc.com
//
// UNMAPPED SOURCES fall back to the stored string, same rule as COLLECTIONS: a
// new source should look wrong in the caption, not vanish from it.

const TRANSLATION_LABEL: Record<string, string> = {
  en: 'Translation',
  ar: 'الترجمة',
  ru: 'Перевод',
  uz: 'Таржима',
  tj: 'Тарҷума',
}

const SOURCE_DISPLAY: Record<string, string> = {
  'hadeethenc.com': 'HadeethEnc.com',
}

export function buildTranslationCredit(
  translationSource: string | null | undefined,
  lang: string,
): string {
  const src = (translationSource || '').trim()
  if (!src) return ''                       // NULL = in-house, nothing to credit
  // uz_cyrillic / uz_latin both take the Uzbek label, matching getSeerahSource().
  const key = lang && lang.startsWith('uz') ? 'uz' : lang
  const name = SOURCE_DISPLAY[src.toLowerCase()] || src
  const label = TRANSLATION_LABEL[key] || TRANSLATION_LABEL.en
  return `🌐 ${label}: ${name}`
}
