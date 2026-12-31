'use client'
// The reel of a hadith. Only the still picture is loaded with the page; the YouTube player
// (youtube-nocookie.com) is created when the reader presses play.
import { useState } from 'react'

export default function HadithVideo({ id, title, play, open }: { id: string; title: string; play: string; open: string }) {
  const [on, setOn] = useState(false)
  return (
    <section className="mb-6" data-testid="hadith-video">
      <div className="relative mx-auto w-full max-w-[260px] aspect-[9/16] rounded-2xl overflow-hidden bg-black shadow-sm">
        {on ? (
          <iframe className="absolute inset-0 w-full h-full border-0" title={title}
            src={`https://www.youtube-nocookie.com/embed/${id}?autoplay=1&playsinline=1&rel=0`}
            allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowFullScreen
            referrerPolicy="strict-origin-when-cross-origin" />
        ) : (
          <button type="button" onClick={() => setOn(true)} aria-label={`${play}: ${title}`} className="absolute inset-0 w-full h-full group">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src={`https://i.ytimg.com/vi/${id}/hqdefault.jpg`} alt="" loading="lazy" className="w-full h-full object-cover" />
            <span className="absolute inset-0 flex items-center justify-center">
              <span className="w-16 h-16 rounded-full bg-black/60 group-hover:bg-indigo-700 text-white text-2xl flex items-center justify-center ps-1 transition-colors">▶</span>
            </span>
          </button>
        )}
      </div>
      <p className="text-center mt-2">
        <a href={`https://www.youtube.com/shorts/${id}`} target="_blank" rel="noopener noreferrer" className="text-xs text-indigo-700 hover:underline">{open}</a>
      </p>
    </section>
  )
}
