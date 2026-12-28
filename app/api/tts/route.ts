// app/api/tts/route.ts
// ElevenLabs TTS proxy — all languages via ElevenLabs, model from
// ELEVENLABS_MODEL (default eleven_v4)
// POST { text, lang, style, mascot, slug, section }
// Returns audio/mpeg stream; in dev also writes to out/work/{style}/{slug}/{lang}/
// P070: text cleaning for Prophet name + Islamic symbols
// P102: UZ/TJ moved from OpenAI to ElevenLabs eleven_v3
// P103: kids voices split by mascot (boy lamb = male, girl lamb = female);
//       RU kids migrated off OpenAI Nova — OpenAI fully retired from this route
// P106: TTS writes narration to disk directly — removes manual download/rename/move

import { NextRequest, NextResponse } from 'next/server'
import { writeFile, mkdir } from 'fs/promises'
import path from 'path'
import { requireAdmin } from '@/lib/admin-session'
// P441: per-language ElevenLabs pronunciation dictionaries (tts/pronunciation-<lang>.json, synced by
// scripts/tts-dictionary.py). The text is never respelled (P095) - the dictionary carries the fix.
import PRONUNCIATION_DICTIONARIES from '@/tts/pronunciation-dictionaries.json'

type DictLocator = { id: string; version_id: string }
const DICTS = PRONUNCIATION_DICTIONARIES as Record<string, DictLocator>

type VoiceSet = {
  adults: string
  kids: { boy: string; girl: string }
}

const VOICE_MAP: Record<string, VoiceSet> = {
  // AR is NOT in production. Farhod does not read Arabic fluently enough to
  // review generated Arabic output, and every reel depends on his review, so
  // no AR reel is produced. These IDs are placeholders pointing at an English
  // voice (Adam) and MUST be replaced with a verified Arabic voice before any
  // AR reel is made. Do not treat this block as configured.
  ar: {
    adults: process.env.ELEVENLABS_VOICE_AR_ADULTS || 'pNInz6obpgDQGcFmaJgB',   // PLACEHOLDER - Adam, English
    kids: {
      girl: process.env.ELEVENLABS_VOICE_AR_KIDS     || 'pNInz6obpgDQGcFmaJgB', // PLACEHOLDER - Adam, English
      boy:  process.env.ELEVENLABS_VOICE_AR_KIDS_BOY || 'pNInz6obpgDQGcFmaJgB', // PLACEHOLDER - Adam, English
    },
  },
  ru: {
    // 2026-10-03: Marat (vQxSi2EuaRWwBw3nn6dK) retired from the adults lane.
    // His own ElevenLabs label was "Warm, Calm and Friendly" — a kids-lane
    // register narrating adults-lane warnings. Replaced with a native Russian
    // voice auditioned on the live RU text of Bukhari #2654, judged on whether
    // «Внемлите» — the line the Prophet ﷺ sat up to say — kept its weight.
    // Changed HERE rather than in .env.local because .env.example is explicit
    // that the fallbacks are the source of truth: P118 shipped two reels in an
    // American voice because a label and a fallback disagreed.
    adults: process.env.ELEVENLABS_VOICE_RU_ADULTS || 'TUQNWEvVPBLzMBSVDPUA', // Alex Bell - Deep and Confident, native RU
    kids: {
      girl: process.env.ELEVENLABS_VOICE_RU_KIDS     || 'ocFEgn1SP9oWO9QrLDgb', // Arabella Calm & Mature
      boy:  process.env.ELEVENLABS_VOICE_RU_KIDS_BOY || 'HcaxAsrhw4ByUo4CBCBN', // Maxim Calm & Neutral
    },
  },
  en: {
    adults: process.env.ELEVENLABS_VOICE_EN_ADULTS || 'EkK5I93UQWFDigLMpZcX', // James
    kids: {
      girl: process.env.ELEVENLABS_VOICE_EN_KIDS     || 'FVQMzxJGPUBtfz1Azdoy', // Danielle
      boy:  process.env.ELEVENLABS_VOICE_EN_KIDS_BOY || 'cjVigY5qzO86Huf0OWal', // Eric
    },
  },
  uz: {
    adults: process.env.ELEVENLABS_VOICE_UZ_ADULTS || 'R3XXDwKMU2YHwBcuYUH3', // Opa Johann
    kids: {
      girl: process.env.ELEVENLABS_VOICE_UZ_KIDS     || 'hO2yZ8lxM3axUxL8OeKX', // Mini
      boy:  process.env.ELEVENLABS_VOICE_UZ_KIDS_BOY || 'JBFqnCBsd6RMkjVDRZzb', // George
    },
  },
  tj: {
    adults: process.env.ELEVENLABS_VOICE_TJ_ADULTS || 'KXptrwcsEqqFSwRKJukF', // Meisam
    kids: {
      girl: process.env.ELEVENLABS_VOICE_TJ_KIDS     || '0zUZ5qUGb8wympsfJH8d', // Katherine Polished
      boy:  process.env.ELEVENLABS_VOICE_TJ_KIDS_BOY || 'VCgLBmBjldJmfphyB8sZ', // Liam Viral
    },
  },
}

// P073: per-language phonetic instructions, written for OpenAI gpt-4o-mini-tts.
// RETAINED FOR REFERENCE ONLY — no longer called. eleven_v3 handles these
// phonemes natively (that was the reason for P102). Kept because this encodes
// hard-won Uzbek/Tajik pronunciation knowledge worth preserving if a future
// provider or an ElevenLabs pronunciation dictionary needs it.
const TTS_INSTRUCTIONS: Record<string, string> = {
  'ru.kids':
    "Speak as a native Russian speaker reading to young children. Use a warm, " +
    "gentle, joyful and clear tone. This is a religious children's story — speak " +
    "with reverence, kindness and care. Natural Russian pronunciation and pacing.",

  'uz.kids':
    "Speak as a native Uzbek (O'zbek) speaker reading to children. Use warm, gentle, joyful tone. " +
    "Pronounce these Uzbek Cyrillic letters precisely: ҳ as a clear breathy aspirated H (like the H in 'house'/'hello') — it must ALWAYS be audibly pronounced as H, never dropped and never softened to an s/с sound, never Russian х; " +
    "қ as deep uvular k from back of throat (like Arabic ق, not Russian к) — pronounce қ consistently strong " +
    "whether at start, middle, or end of word; ў as 'o' sound in 'go'; ғ as voiced uvular g (like Arabic غ); " +
    "ж as English 'j' in 'judge'/'jam' — a soft single J sound, NEVER the Russian/French 'zh' (as in 'measure'); apply this to EVERY ж including at the end of a word. " +
    "Example pronunciations: жилмайиб = 'JIL-mai-ib' (start with soft English J, no D); " +
    "иссиқ = 'is-SEEQ' (strong throat-back Q at end, NOT soft K); " +
    "қуёшдек = 'qu-yosh-DEK' (strong Q at start); меҳрибон = 'meh-hree-BON' (clear breathy H in the middle, NEVER 'mes-ri-bon'); сувга = 'suv-GA' (plain hard g like 'go' — do NOT harden plain г into the throaty ғ/gh); жонзот = 'JON-zot' (English J like 'judge', NOT 'zhon'); муҳтож = 'muh-TOJ' (clear H, and end with English J — NOT 'muh-tozh'). " +
    "Place word stress on the final syllable per Uzbek convention. " +
    "Do not use Russian phonetic patterns. This is a religious children's story — speak with reverence and clarity.",

  'uz.adults':
    "Speak as a native Uzbek (O'zbek) speaker. Use scholarly, reverent tone. " +
    "Pronounce these Uzbek Cyrillic letters precisely: ҳ as aspirated h (like in 'house', not Russian х); " +
    "қ as deep uvular k from back of throat (like Arabic ق, not Russian к) — pronounce қ consistently strong " +
    "whether at start, middle, or end of word; ў as 'o' sound in 'go'; ғ as voiced uvular g (like Arabic غ); " +
    "ж as English 'j' in 'judge' or 'jim', NOT French 'zh' / Russian zh. " +
    "CRITICAL: plain г is a plain hard g as in 'go' — do NOT harden plain г into the throaty ғ/gh. " +
    "Example pronunciations: Мадинага = 'ma-di-na-GA'; қилган = 'qil-GAN'; келган = 'kel-GAN'; " +
    "мавзуга = 'mav-zu-GA'; қараганда = 'qa-ra-GAN-da' (all plain g, never gh). " +
    "By contrast пайғамбар = 'pay-GHAM-bar' keeps the throaty ғ. " +
    "Place word stress on the final syllable per Uzbek convention. " +
    "Do not use Russian phonetic patterns. This is religious content — speak with gravity and respect.",

  'tj.kids':
    "Speak as a native Tajik (Тоҷикӣ) speaker reading to children. Use warm, gentle, joyful tone. " +
    "Pronounce these Tajik Cyrillic letters precisely: ҳ as aspirated h (like Arabic ح); " +
    "қ as deep uvular k (like Arabic ق); ҷ as English 'j' in 'judge'; ӣ as long 'ee'; ӯ as long 'oo'; " +
    "ғ as voiced uvular g (like Arabic غ). Do not use Russian phonetic patterns. " +
    "This is a religious children's story — speak with reverence and clarity.",

    'tj.adults':
    "Speak as a native Tajik (Тоҷикӣ) speaker. Use scholarly, reverent tone. " +
    "Pronounce these Tajik Cyrillic letters precisely: ҳ as aspirated h (like Arabic ح); " +
    "қ as deep uvular k (like Arabic ق); ҷ as English 'j' in 'judge'; ӣ as long 'ee'; ӯ as long 'oo'; " +
    "ғ as voiced uvular g (like Arabic غ). " +
    "Do not use Russian phonetic patterns. " +
    "This is religious content — speak with gravity and respect.",
}

function cleanForTTS(text: string, lang: string): string {
  const prophetPhrase =
    lang === 'ar' ? 'صلى الله عليه وسلم' :
    lang === 'uz' ? 'Саллаллоҳу алайҳи васаллам' :
    lang === 'tj' ? 'Саллаллоҳу алайҳи васаллам' :
    lang === 'ru' ? 'Да благословит его Аллах и приветствует' :
    'peace be upon him'

  return text
    .replace(/ﷺ/g, prophetPhrase)
    .replace(/\(ﷺ\)/g, prophetPhrase)
    .replace(/p\.b\.u\.h\.?/gi, prophetPhrase)
    .replace(/\(pbuh\)/gi, prophetPhrase)
    .replace(/\(saw\)/gi, prophetPhrase)
    .replace(/\(s\.a\.w\.?\)/gi, prophetPhrase)
    .replace(/ﷲ/g, lang === 'ar' ? 'الله' : 'Аллоҳ')
    .replace(/\*\*/g, '')
    .replace(/\*/g, '')
    .trim()
}

// P354 (Sol R9): this used to end in .slice(0, 1000). A longer block was narrated
// up to character 1000 and stopped, with HTTP 200 - while the .txt sidecar below
// saved the WHOLE text, so the record said the full block had been spoken and
// narrate-reel.py's sidecar check agreed with it. The limit stays where it was
// (measured after the honorific expansion, which is what the provider receives);
// crossing it is now a refusal that names the length, and nothing is narrated.
// No reel has hit it: the longest of 112 narrated blocks on disk was 640.
// P517: 1500 - a full hadith qudsi (Muslim 2569) is 1058 in Uzbek. Still a refusal, never a cut.
const TTS_TEXT_LIMIT = 1500

// P354 (Sol R8): style, slug, section and lang become a path under out/work in
// dev. Each is checked against what the pipeline actually sends, so a request
// cannot name a file outside the work tree.
const STYLES   = new Set(['adults', 'kids'])
const SECTIONS = new Set(['story', 'moral'])
const LANGS    = new Set(['en', 'ru', 'uz', 'tj', 'ar'])
const SAFE_SLUG = /^[a-z0-9][a-z0-9-]{0,80}$/

export async function POST(req: NextRequest) {
  // P353: refuse before reading the body, a file or a key.
  const denied = requireAdmin(req)
  if (denied) return denied

  try {
    // P163: no default for `mascot`. P103 defaulted it to 'girl' so a payload
    // missing the field fell back to shipped voices rather than switching
    // gender — sound with two lamb mascots. Since P158 the caller computes this
    // via mascotGender(), so an absent or unexpected value means the CALLER is
    // broken, and defaulting narrates a male mascot in a female voice: the exact
    // outcome the default existed to prevent. Validated below instead.
    const { text, lang = 'en', style = 'adults', mascot,
            slug = '', section = '' } = await req.json()

    if (!text?.trim()) {
      return NextResponse.json({ error: 'text required' }, { status: 400 })
    }

    // Kids voices are selected by GENDER, not by mascot identity. Anything
    // other than 'boy'/'girl' here — including a mascot key like 'camel' —
    // would fall through the ternary below and silently pick the girl voice.
    if (style === 'kids' && mascot !== 'boy' && mascot !== 'girl') {
      return NextResponse.json(
        { error: `kids TTS requires mascot 'boy' or 'girl' (voice gender), got ${JSON.stringify(mascot)}` },
        { status: 400 })
    }

    const cleanText = cleanForTTS(text, lang)
    const langKey = String(lang).replace('_cyrillic', '').replace('_latin', '')

    if (!LANGS.has(langKey) || !STYLES.has(style)) {
      return NextResponse.json(
        { error: `unsupported lang/style: ${JSON.stringify(lang)} / ${JSON.stringify(style)}` },
        { status: 400 })
    }
    if ((slug || section) && !(SAFE_SLUG.test(slug) && SECTIONS.has(section))) {
      return NextResponse.json(
        { error: `slug must be lowercase letters, digits and hyphens, section story or moral; got ${JSON.stringify(slug)} / ${JSON.stringify(section)}` },
        { status: 400 })
    }
    if (cleanText.length > TTS_TEXT_LIMIT) {
      return NextResponse.json(
        { error: `text is ${cleanText.length} characters as sent to the voice (limit ${TTS_TEXT_LIMIT}). Nothing was narrated - shorten or split the block.` },
        { status: 413 })
    }

    const apiKey = process.env.ELEVENLABS_API_KEY
    if (!apiKey) {
      return NextResponse.json({ error: 'ElevenLabs not configured' }, { status: 503 })
    }

    const voiceSet = VOICE_MAP[langKey] || VOICE_MAP.en
    const voiceId =
      style === 'kids'
        ? (mascot === 'boy' ? voiceSet.kids.boy : voiceSet.kids.girl)
        : voiceSet.adults

    const elevenRes = await fetch(
      `https://api.elevenlabs.io/v1/text-to-speech/${voiceId}/stream`,
      {
        method: 'POST',
        headers: {
          'xi-api-key':   apiKey,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          text: cleanText,
          // The model is env-overridable for the same reason the voices are:
          // trying a different one should be a .env.local line and a restart,
          // not a commit. The default moved to eleven_v4 on 2026-10-04, after
          // the audition this comment used to ask for was finally run — on our
          // own Cyrillic, not on release notes (P193).
          //   TJ / Meisam  v3: атри->отри, Даре->Доре, Марде->Мардэ (3 of 3)
          //                v4: all three correct. The defect was the MODEL.
          //                The voice never changed, and the plan to replace
          //                Meisam with a native Tajik voice was built on a
          //                wrong diagnosis.
          //                v4 ALSO: сипас->сипос, new 2026-10-24 (P303).
          //                «сипос» is a different word - gratitude - and it
          //                landed inside quoted divine speech. Fixed in the
          //                TEXT («он гоҳ» / «баъд»): TTS_INSTRUCTIONS below
          //                has not been called since P102, so there is no
          //                lever here that leaves the text alone.
          //   UZ / Opa Johann  v3: етим->этим, Оқ->ўқ
          //                    v4: both correct — AND емоқ->эмоқ, new.
          // That last line is why this is a switch, not a cure. Word-initial
          // Cyrillic е->э SURVIVED the upgrade and moved to a different word.
          // A model change re-rolls WHICH words fail; it does not end the
          // class. емоқ was safe across 105 reels and would have broken on
          // the first v4 set with nothing watching for it. Re-audition every
          // pronunciation watch-list entry before shipping a set on a new
          // model.
          // Switch at a SET boundary, never mid-set: this moves all four
          // languages and both lanes at once.
          model_id: process.env.ELEVENLABS_MODEL || 'eleven_v4',
          voice_settings: { stability: 0.5, similarity_boost: 0.75 },
          ...(DICTS[langKey]
            ? { pronunciation_dictionary_locators: [{ pronunciation_dictionary_id: DICTS[langKey].id, version_id: DICTS[langKey].version_id }] }
            : {}),
        }),
      }
    )

    if (!elevenRes.ok) {
      return NextResponse.json({ error: 'TTS failed: ' + elevenRes.status }, { status: elevenRes.status })
    }

    const audioBuffer = await elevenRes.arrayBuffer()

    // P106: in dev, write the narration straight into the work tree so the
    // operator doesn't download → rename → move by hand. Vercel's filesystem is
    // read-only and ephemeral, so this is dev-only and never blocks the response.
    let savedPath = ''
    if (process.env.NODE_ENV !== 'production' && slug && section) {
      try {
        const workRoot = path.resolve(/*turbopackIgnore: true*/ process.cwd(), 'out', 'work')
        const dir = path.resolve(workRoot, style, slug, langKey)
        if (!dir.startsWith(workRoot + path.sep)) throw new Error(`refused: ${dir} is outside out/work`)
        await mkdir(dir, { recursive: true })
        const filename = `${style}-${langKey}-${slug}-${section}.mp3`
        await writeFile(path.join(dir, filename), Buffer.from(audioBuffer))
        savedPath = path.join('out', 'work', style, slug, langKey, filename)
        console.log(`[tts] saved ${savedPath}`)

        // P246: archive the exact text that was spoken, beside the audio it
        // produced. draft.txt is a scratch file every generation overwrites, so
        // a reel held across a later generation loses the wording a human
        // reviewed and corrected - #6570 UZ and TJ lost theirs on 2026-10-15 and
        // only the audio survived. Here the text is authoritative: it is what
        // this request just narrated, in a language the route already knows, so
        // no script-sniffing and no dependence on draft.txt being in sync.
        // Raw `text`, not `cleanText`: the raw block is what was reviewed and
        // what a caption needs. Shares the try above, so a failed write never
        // fails the request - same policy as the mp3.
        const textFile = `${style}-${langKey}-${slug}-${section}.txt`
        await writeFile(path.join(dir, textFile), text, 'utf8')
        console.log(`[tts] saved ${path.join('out', 'work', style, slug, langKey, textFile)}`)
      } catch (e: any) {
        // Never fail the request over a disk write — the audio still streams back.
        console.error('[tts] disk write failed:', e?.message)
      }
    }

    return new NextResponse(audioBuffer, {
      headers: {
        'Content-Type': 'audio/mpeg',
        'Cache-Control': 'no-store',
        ...(savedPath ? { 'X-Saved-Path': savedPath } : {}),
      },
    })

  } catch (error: any) {
    console.error('TTS route error:', error?.message)
    return NextResponse.json({ error: 'TTS failed: ' + (error?.message || 'unknown') }, { status: 500 })
  }
}
