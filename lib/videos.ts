// lib/videos.ts
// Which YouTube reel belongs to a hadith, per language. content/videos.json is written by
// scripts/site-videos.py from our own channel - never by hand.
import VIDEOS from '@/content/videos.json'
import COLLECTION_SLUGS from '@/content/explanations/collections.json'
import type { SiteLang } from '@/lib/explanations'

const TABLE = VIDEOS as Record<string, Partial<Record<SiteLang, string>>>
const SLUGS = COLLECTION_SLUGS as Record<string, string>

/** The reel of this hadith in this language, or undefined. slug: 'bukhari-2072'. */
export function videoId(slug: string, lang: SiteLang): string | undefined {
  return TABLE[slug.toLowerCase()]?.[lang]
}

export function hasVideo(collection: string, number: string | undefined, lang: SiteLang) {
  const c = SLUGS[collection]
  return !!c && !!number && !!videoId(`${c}-${number}`, lang)
}
