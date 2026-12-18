import { useEffect, useRef, useState } from 'react'
import { api, appMode, DEMO_MESSAGE, type LectureSummary, type UploadKind } from '../api'
import { EXAMPLE_LECTURE } from '../examples'
import { Welcome, WELCOME_KEY } from './Welcome'

interface Props { onOpen: (name: string) => void }

export function Library({ onOpen }: Props) {
  const [items, setItems] = useState<LectureSummary[] | null>(null)
  const [error, setError] = useState('')
  const [status, setStatus] = useState('')
  const [busy, setBusy] = useState(false)
  const [welcome, setWelcome] = useState(() => !localStorage.getItem(WELCOME_KEY))
  const [kind, setKind] = useState<UploadKind>('pdf')
  const [demo, setDemo] = useState(false)
  const file = useRef<HTMLInputElement>(null)
  const url = useRef<HTMLInputElement>(null)

  useEffect(() => {
    api.lectures().then(setItems).catch((e) => setError(e.message))
    appMode().then((m) => setDemo(m === 'demo'))
  }, [])

  async function upload(e: React.FormEvent) {
    e.preventDefault()
    if (demo) { setError(DEMO_MESSAGE); return }
    const f = file.current?.files?.[0]
    const link = url.current?.value.trim() ?? ''
    if (kind === 'youtube' ? !link : !f) {
      setError(kind === 'youtube' ? 'Please paste a YouTube address first.' : 'Please choose a PDF file first.')
      return
    }
    setBusy(true)
    setError('')
    setStatus(kind === 'youtube'
      ? 'Processing the video: downloading, picking frames, describing and checking them. This can take several minutes.'
      : `Processing ${f!.name}. This can take a few minutes for a long lecture.`)
    try {
      const r = kind === 'youtube' ? await api.uploadUrl(link) : await api.upload(f!, kind === 'paper' ? 'paper' : 'pdf')
      setStatus('Done. Opening the lecture.')
      onOpen(r.name)
    } catch (err) {
      setStatus('')
      setError((err as Error).message)
    } finally {
      setBusy(false)
    }
  }

  return (
    <>
      {welcome && <Welcome onDone={() => setWelcome(false)} onTry={(h) => { location.hash = h }} />}
      <section className="hero" aria-labelledby="lib-h">
        <h1 id="lib-h">Lectern</h1>
        <p className="lead">Open a lecture to hear what each diagram, chart and formula teaches, ask follow-up questions
          about any slide, and get the lecture in braille. It works with the screen reader you already use.</p>
      </section>

      <section aria-labelledby="list-h">
        <h2 id="list-h" style={{ marginTop: 0 }}>Open a lecture</h2>
        {items === null && !error && <p className="state loading" role="status">Loading lectures…</p>}
        {items?.length === 0 && <p className="empty">No lectures yet. Add a PDF below and it will appear here.</p>}
        {items && items.length > 0 && (
          <ul className="lectures">
            {[...items].sort((a, b) => Number(b.name === EXAMPLE_LECTURE) - Number(a.name === EXAMPLE_LECTURE)).map((l) => (
              <li key={l.name}>
                <button className="lecture-card" onClick={() => onOpen(l.name)}>
                  <span className="t">{l.title}{l.name === EXAMPLE_LECTURE && <span className="ex-tag">Example</span>}</span>
                  <span className="m">{l.slides} {l.kind === 'youtube' ? 'frames' : 'slides'}{l.braille ? ' · braille ready' : ''}{l.checked ? ` · ${l.checked} checked` : ''}{l.narrated ? ` · ${l.narrated} with narration` : ''}{l.needs_review ? ` · ${l.needs_review} need a person` : ''}</span>
                  <span className="m folder">Folder: {l.name}</span>
                </button>
              </li>
            ))}
          </ul>
        )}
      </section>

      <section aria-labelledby="up-h" className="add">
        <h2 id="up-h">Add a lecture</h2>
        <form onSubmit={upload}>
          <fieldset className="kinds">
            <legend>What are you adding?</legend>
            {([['pdf', 'Lecture slides (PDF)'], ['paper', 'Research paper (PDF)'], ['youtube', 'YouTube video']] as const).map(([k, label]) => (
              <label key={k} className="radio"><input type="radio" name="kind" value={k} checked={kind === k} onChange={() => setKind(k)} /> {label}</label>
            ))}
          </fieldset>
          <div className="row">
            {kind === 'youtube' ? (
              <>
                <label htmlFor="yt">YouTube address</label>
                <input id="yt" type="text" inputMode="url" placeholder="https://www.youtube.com/watch?v=…" ref={url} />
              </>
            ) : (
              <>
                <label htmlFor="pdf">PDF file</label>
                <input id="pdf" type="file" accept="application/pdf,.pdf" ref={file} />
              </>
            )}
            <button type="submit" disabled={busy}>{busy ? 'Processing…' : 'Make accessible'}</button>
          </div>
          <p className="hint">
            {kind === 'paper' && 'Only pages with figures, tables or equations are described.'}
            {kind === 'youtube' && 'Lectern takes up to 12 frames where the picture changes and the video\'s English captions. Videos without captions work less well.'}
            {kind === 'pdf' && 'Every page is described, then each description is checked against its slide.'}
          </p>
        </form>
        <p className="status" aria-live="polite">{status}</p>
        {error && <p className="error" role="alert">{error}</p>}
        <p className="hint">Slides are described by an AI model (Gemini), then checked by a second pass. Descriptions can still contain mistakes.</p>
        {demo && <p className="hint" role="note">{DEMO_MESSAGE}</p>}
      </section>

    </>
  )
}
