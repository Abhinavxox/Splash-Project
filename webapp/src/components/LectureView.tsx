import { useEffect, useRef, useState } from 'react'
import { api, type Lecture, type Slide, type Turn } from '../api'
import { lectureHash, type Mode } from '../routes'
import type { Settings } from '../settings'
import { AskPanel } from './AskPanel'
import { BraillePanel } from './BraillePanel'
import { ListenPanel } from './ListenPanel'
import { SlideView } from './SlideView'

interface Props {
  name: string
  page: number | null
  mode: Mode
  settings: Settings
  onNavigate: (page: number | null, mode: Mode) => void
  onBack: () => void
}

const ICONS: Record<Mode, string> = {'explain': '<path d="M4 5h16M4 10h16M4 15h10"/>', 'ask': '<path d="M5 5h14v10H10l-4 4v-4H5z"/>', 'listen': '<path d="M4 14v-4h3l5-4v12l-5-4zM16 9a4 4 0 0 1 0 6"/>', 'braille': '<circle cx="8" cy="6" r="1.5"/><circle cx="16" cy="6" r="1.5"/><circle cx="8" cy="12" r="1.5"/><circle cx="16" cy="18" r="1.5"/>'}

const MODES: { id: Mode; label: string }[] = [
  { id: 'explain', label: 'Explain' },
  { id: 'ask', label: 'Ask' },
  { id: 'listen', label: 'Listen' },
  { id: 'braille', label: 'Braille' },
]

export function LectureView({ name, page, mode, settings, onNavigate, onBack }: Props) {
  const [lecture, setLecture] = useState<Lecture | null>(null)
  const [error, setError] = useState('')
  const [moved, setMoved] = useState(false)
  const [conversations, setConversations] = useState<Record<number, Turn[]>>({})
  const askHeading = useRef<HTMLHeadingElement>(null)
  const listenArea = useRef<HTMLDivElement>(null)

  useEffect(() => {
    api.lecture(name).then(setLecture).catch((e) => setError(e.message))
  }, [name])

  useEffect(() => {
    if (lecture) document.title = `${lecture.title} · Lectern`
  }, [lecture])

  const slides = lecture?.slides ?? []
  const updateSlide = (s: Slide) => setLecture((l) => l && { ...l, slides: l.slides.map((x) => (x.page === s.page ? s : x)) })
  const current = slides.find((s) => s.page === page) ?? slides[0]

  useEffect(() => {
    if (moved && mode === 'ask') askHeading.current?.focus()
    if (moved && mode === 'listen') listenArea.current?.querySelector('h2')?.focus()
  }, [moved, mode, current?.page])

  if (error) return <p className="error" role="alert">{error}</p>
  if (!lecture || !current) return <p className="state loading" role="status">Loading lecture…</p>

  const idx = slides.indexOf(current)
  const go = (p: number | null, m: Mode) => { setMoved(true); onNavigate(p, m) }
  const slideMode: Mode = mode === 'braille' ? 'explain' : mode

  return (
    <div className="lecture">
      <div className="lecture-head">
        <button className="link back" onClick={onBack}>All lectures</button>
        <h1 className="lecture-title">{lecture.title}</h1>
        <nav className="modes" aria-label="Lecture tools">
          <ul>
            {MODES.map((m) => (
              <li key={m.id}>
                <a href={lectureHash(name, current.page, m.id)} aria-current={mode === m.id ? 'page' : undefined}
                  onClick={(e) => { e.preventDefault(); go(current.page, m.id) }}>
                  <svg className="icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false" dangerouslySetInnerHTML={{ __html: ICONS[m.id] }} />
                  {m.label}
                </a>
              </li>
            ))}
          </ul>
        </nav>
      </div>

      <div className={`lecture-body${mode === 'braille' ? ' wide' : ''}`}>
        {mode !== 'braille' && (
          <nav className="slides-nav" aria-label="Slides">
            <h2 className="nav-h">Slides</h2>
            <ol>
              {slides.map((s) => (
                <li key={s.page}>
                  <a href={lectureHash(name, s.page, slideMode)} aria-current={current.page === s.page ? 'page' : undefined}
                    onClick={(e) => { e.preventDefault(); go(s.page, slideMode) }}>
                    <span className="num">{s.page}</span> {s.title}
                    {s.needs_review && <span className="badge"> · needs a person</span>}
                    {(conversations[s.page]?.length ?? 0) > 0 && (
                      <span className="badge"> · {conversations[s.page].length} asked</span>
                    )}
                  </a>
                </li>
              ))}
            </ol>
          </nav>
        )}

        <div className="slide-area">
          {mode === 'braille' && <BraillePanel lecture={name} initial={lecture.braille} />}

          {mode === 'explain' && (
            <>
              <SlideView slide={current} settings={settings} focusOnShow={moved} lecture={name} onSlide={updateSlide} />
              <p className="cta">
                <a className="button secondary" href={lectureHash(name, current.page, 'ask')} onClick={(e) => { e.preventDefault(); go(current.page, 'ask') }}>
                  Ask a question about slide {current.page}
                </a>
              </p>
            </>
          )}

          {mode === 'ask' && (
            <article aria-labelledby="ask-slide-h">
              <h2 id="ask-slide-h" tabIndex={-1} ref={askHeading}>
                <span className="num">Slide {current.page} · Ask</span> {current.title}
              </h2>
              <p className="recap"><strong>In short:</strong> {current.description.overview}</p>
              <AskPanel key={current.page} lecture={name} page={current.page}
                turns={conversations[current.page] ?? []}
                onTurns={(t) => setConversations((c) => ({ ...c, [current.page]: t }))} />
            </article>
          )}

          {mode === 'listen' && (
            <div ref={listenArea}><ListenPanel key={current.page} lecture={name} slide={current} onSlide={updateSlide} /></div>
          )}

          {mode !== 'braille' && (
            <nav className="pager" aria-label="Previous and next slide">
              {idx > 0 && <button onClick={() => go(slides[idx - 1].page, slideMode)}>← Previous: slide {slides[idx - 1].page}</button>}
              {idx < slides.length - 1 && <button onClick={() => go(slides[idx + 1].page, slideMode)}>Next: slide {slides[idx + 1].page} →</button>}
            </nav>
          )}
        </div>
      </div>
    </div>
  )
}
