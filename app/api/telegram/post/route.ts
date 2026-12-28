// app/api/telegram/post/route.ts
// POST: sends a hadith reel to the Telegram channel.
//
// Body: { caption, hadith?, generated?, lang?, style?, videoPath?, replyTo? }
//
//   without videoPath -> sendMessage, text only (the admin studio's button)
//   with    videoPath -> sendVideo, the reel itself with the caption attached
//
// The videoPath form is what lets the pipeline post without a human: Telegram
// is the only one of the four platforms with a real publishing API, so it is
// the only one that can be automated at all. The path is resolved against the
// repo root and refused if it points outside it.
//
// Telegram caps a MESSAGE at 4096 characters but a VIDEO CAPTION at 1024.
// build-caption.ts already fits captions to 1024 (P184), so a caption that
// overflows here means something upstream stopped fitting it, and that is
// reported rather than silently truncated.
//
// P-fix in passing: this route used to append hadith.text_arabic to whatever
// caption it was handed. Captions built by build-caption.ts already carry the
// Arabic line, so that appended a second copy. It is now appended only when
// the caption does not already contain it.

import { NextRequest, NextResponse } from 'next/server'
import { readFile } from 'fs/promises'
import path from 'path'
import { requireAdmin } from '@/lib/admin-session'
import { sendForm, neverSent } from '@/lib/slow-upload'

// This route reads the rendered .mp4 off disk and streams it to Telegram, so it
// needs the Node runtime and must never be pre-rendered. Declared rather than
// inherited: on the edge runtime readFile and Buffer do not exist, and the
// failure would only surface at publish time.
export const runtime = 'nodejs'
export const dynamic = 'force-dynamic'

const MESSAGE_LIMIT = 4096
const CAPTION_LIMIT = 1024

export async function POST(req: NextRequest) {
  // P353: refuse before reading the body, a file or a key.
  const denied = requireAdmin(req)
  if (denied) return denied

  try {
    const body = await req.json().catch(() => ({}))
    const { caption, hadith, videoPath, replyTo } = body

    const botToken = process.env.TELEGRAM_ALERT_BOT_TOKEN
    const chatId   = process.env.TELEGRAM_CHANNEL_CHAT_ID ||
                     process.env.TELEGRAM_ALERT_CHAT_ID

    if (!botToken || !chatId) {
      return NextResponse.json(
        { error: 'Telegram not configured. Set TELEGRAM_ALERT_BOT_TOKEN and TELEGRAM_CHANNEL_CHAT_ID.' },
        { status: 503 }
      )
    }
    if (!caption) {
      return NextResponse.json({ error: 'caption required' }, { status: 400 })
    }

    const arabic = hadith?.text_arabic
    const message = (arabic && !caption.includes(arabic))
      ? `${caption}\n\n${arabic}`
      : caption

    // ── text only ────────────────────────────────────────────────────────────
    if (!videoPath) {
      const res = await fetch(
        `https://api.telegram.org/bot${botToken}/sendMessage`,
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            chat_id: chatId,
            text: message.slice(0, MESSAGE_LIMIT),
            disable_web_page_preview: false,
            // A caption too long for a video (1024) is posted as the video with a
            // short caption, then the full text as a reply to it (operator 2026-11-02).
            ...(replyTo ? { reply_parameters: { message_id: Number(replyTo) } } : {}),
          }),
        }
      )
      const data = await res.json()
      if (!res.ok || !data.ok) {
        console.error('Telegram error:', data)
        return NextResponse.json(
          { error: data.description || 'Telegram API error' },
          { status: 502 }
        )
      }
      return NextResponse.json({
        ok: true, mode: 'message',
        message_id: data.result?.message_id, chat_id: chatId,
      })
    }

    // ── the reel ─────────────────────────────────────────────────────────────
    const root = process.cwd()
    // The path is runtime data, so the bundler cannot trace it - without this comment Next
    // traces the WHOLE project into the server output (build warning, 2026-11-03). Behaviour is
    // unchanged: the resolve and the inside-the-project check below are the same.
    const abs = path.resolve(/*turbopackIgnore: true*/ root, videoPath)
    if (abs !== root && !abs.startsWith(root + path.sep)) {
      return NextResponse.json(
        { error: 'videoPath must be inside the project directory' },
        { status: 400 }
      )
    }
    if (path.extname(abs).toLowerCase() !== '.mp4') {
      return NextResponse.json({ error: 'videoPath must be an .mp4' }, { status: 400 })
    }
    if (message.length > CAPTION_LIMIT) {
      return NextResponse.json(
        { error: `caption is ${message.length} chars, Telegram caps a video caption at ${CAPTION_LIMIT}` },
        { status: 400 }
      )
    }

    let bytes: Buffer
    try {
      bytes = await readFile(abs)
    } catch {
      return NextResponse.json({ error: `cannot read ${videoPath}` }, { status: 400 })
    }
    if (!bytes.length) {
      return NextResponse.json({ error: `${videoPath} is empty` }, { status: 400 })
    }

    const form = new FormData()
    form.append('chat_id', String(chatId))
    form.append('caption', message)
    form.append('supports_streaming', 'true')
    // A Node Buffer is a Uint8Array over an ArrayBufferLike, which TS will not
    // accept as a BlobPart. Copying into a plain Uint8Array gives it an
    // ArrayBuffer-backed view, which it does accept.
    form.append('video', new Blob([new Uint8Array(bytes)], { type: 'video/mp4' }),
                path.basename(abs))

    // P524: not fetch - it gives up 300 s after the request starts, and a reel on a slow uplink
    // takes longer. A connection lost after the start is reported as sent:'unknown', never as a failure.
    let sent: { status: number; data: any }
    try {
      sent = await sendForm(`https://api.telegram.org/bot${botToken}/sendVideo`, form)
    } catch (e: any) {
      return NextResponse.json(
        { error: 'Send interrupted: ' + (e?.code || e?.name || 'unknown'), sent: neverSent(e) ? 'no' : 'unknown' },
        { status: 502 }
      )
    }
    const { status, data } = sent
    if (status !== 200 || !data.ok) {
      console.error('Telegram error:', data)
      return NextResponse.json(
        { error: data.description || 'Telegram API error' },
        { status: 502 }
      )
    }

    return NextResponse.json({
      ok: true, mode: 'video',
      message_id: data.result?.message_id,
      chat_id: chatId,
      bytes: bytes.length,
      caption_chars: message.length,
    })

  } catch (error: any) {
    console.error('Telegram post error:', error?.message)
    return NextResponse.json(
      { error: 'Post failed: ' + (error?.message || 'unknown') },
      { status: 500 }
    )
  }
}
