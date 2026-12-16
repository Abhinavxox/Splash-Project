import { useEffect, useState } from 'react'
import { api, type Lecture } from '../api'
import type { Settings } from '../settings'
import { BraillePanel } from './BraillePanel'
import { SlideView } from './SlideView'

interface Props {
  name: string
  page: number | 'braille' | null
  settings: Settings
  onNavigate: (page: number | 'braille') => void
  onBack: () => void
}

export function LectureView({ name, page, settings, onNavigate, onBack }: Props) {
  const [lecture, setLecture] = useState<Lecture | null>(null)
  const [error, setError] = useState('')
  const [moved, setMoved] = useState(false)

  useEffect(() => {
    api.lecture(name).then(setLecture).catch((e) => setError(e.message))
  }, [name])

  useEffect(() => {
    if (lecture) document.title = `${lecture.title} · SPLASH Lecture Access`
  }, [lecture])

  if (error) return <p className="error" role="alert">{error}</p>
  if (!lecture) return <p role="status">Loading lecture…</p>

  const slides = lecture.slides
  const current = page === 'braille' ? null : slides.find((s) => s.page === page) ?? slides[0]
  const idx = current ? slides.indexOf(current) : -1
  const go = (p: number | 'braille') => { setMoved(true); onNavigate(p) }

  return (
    <div className="lecture">
      <nav className="slides-nav" aria-label="Slides">
        <button className="link back" onClick={onBack}>← All lectures</button>
        <h1 className="lecture-title">{lecture.title}</h1>
        <ol>
          {slides.map((s) => (
            <li key={s.page}>
              <a href={`#/lecture/${encodeURIComponent(name)}/${s.page}`}
                aria-current={current?.page === s.page ? 'page' : undefined}
                onClick={(e) => { e.preventDefault(); go(s.page) }}>
                <span className="num">{s.page}</span> {s.title}
              </a>
            </li>
          ))}
        </ol>
        <a className={`braille-link${page === 'braille' ? ' on' : ''}`} href={`#/lecture/${encodeURIComponent(name)}/braille`}
          aria-current={page === 'braille' ? 'page' : undefined}
          onClick={(e) => { e.preventDefault(); go('braille') }}>
          ⠃ Braille for this lecture
        </a>
      </nav>

      <div className="slide-area">
        {page === 'braille'
          ? <BraillePanel lecture={name} initial={lecture.braille} />
          : current && (
            <>
              <SlideView lecture={name} slide={current} settings={settings} focusOnShow={moved} />
              <nav className="pager" aria-label="Previous and next slide">
                {idx > 0 && <button onClick={() => go(slides[idx - 1].page)}>← Previous: slide {slides[idx - 1].page}</button>}
                {idx < slides.length - 1 && <button onClick={() => go(slides[idx + 1].page)}>Next: slide {slides[idx + 1].page} →</button>}
              </nav>
            </>
          )}
      </div>
    </div>
  )
}
