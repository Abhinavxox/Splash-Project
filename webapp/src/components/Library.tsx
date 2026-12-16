import { useEffect, useRef, useState } from 'react'
import { api, type LectureSummary } from '../api'

interface Props { onOpen: (name: string) => void }

export function Library({ onOpen }: Props) {
  const [items, setItems] = useState<LectureSummary[] | null>(null)
  const [error, setError] = useState('')
  const [status, setStatus] = useState('')
  const [busy, setBusy] = useState(false)
  const file = useRef<HTMLInputElement>(null)

  useEffect(() => {
    api.lectures().then(setItems).catch((e) => setError(e.message))
  }, [])

  async function upload(e: React.FormEvent) {
    e.preventDefault()
    const f = file.current?.files?.[0]
    if (!f) {
      setError('Please choose a PDF file first.')
      return
    }
    setBusy(true)
    setError('')
    setStatus(`Processing ${f.name}. This can take a few minutes for a long lecture.`)
    try {
      const r = await api.upload(f)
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
      <section className="hero" aria-labelledby="lib-h">
        <h1 id="lib-h">Lecture visuals, explained.</h1>
        <p className="lead">Open a lecture to hear what each diagram, chart and formula teaches, ask follow-up questions
          about any slide, and get the lecture in braille. It works with the screen reader you already use.</p>
      </section>

      <section aria-labelledby="up-h" className="card">
        <h2 id="up-h">Add a lecture</h2>
        <form onSubmit={upload} className="row">
          <label htmlFor="pdf">Lecture slides (PDF)</label>
          <input id="pdf" type="file" accept="application/pdf,.pdf" ref={file} />
          <button type="submit" disabled={busy}>{busy ? 'Processing…' : 'Make accessible'}</button>
        </form>
        <p className="status" aria-live="polite">{status}</p>
        {error && <p className="error" role="alert">{error}</p>}
        <p className="hint">Slides are described by an AI model (Gemini). Descriptions can contain mistakes.</p>
      </section>

      <section aria-labelledby="list-h">
        <h2 id="list-h">Your lectures</h2>
        {items === null && !error && <p>Loading lectures…</p>}
        {items?.length === 0 && <p>No lectures yet. Add a PDF above.</p>}
        {items && items.length > 0 && (
          <ul className="lectures">
            {items.map((l) => (
              <li key={l.name}>
                <button className="lecture-card" onClick={() => onOpen(l.name)}>
                  <span className="t">{l.title}</span>
                  <span className="m">{l.slides} slides{l.braille ? ' · braille ready' : ''}</span>
                  <span className="m folder">Folder: {l.name}</span>
                </button>
              </li>
            ))}
          </ul>
        )}
      </section>
    </>
  )
}
