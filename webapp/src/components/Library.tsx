import { useEffect, useState } from 'react'
import { api, appMode, type LectureSummary } from '../api'
import { EXAMPLE_LECTURE } from '../examples'
import { Welcome, WELCOME_KEY } from './Welcome'
import { AddLecture } from './AddLecture'

interface Props { onOpen: (name: string) => void }

export function Library({ onOpen }: Props) {
  const [items, setItems] = useState<LectureSummary[] | null>(null)
  const [error, setError] = useState('')
  const [welcome, setWelcome] = useState(() => !localStorage.getItem(WELCOME_KEY))
  const [demo, setDemo] = useState(false)

  useEffect(() => {
    api.lectures().then(setItems).catch((e) => setError(e.message))
    appMode().then((m) => setDemo(m === 'demo'))
  }, [])

  return (
    <>
      {welcome && <Welcome onDone={() => setWelcome(false)} onTry={(h) => { location.hash = h }} />}
      <section className="hero" aria-labelledby="lib-h">
        <h1 id="lib-h">Lectern</h1>
        <p className="lead">Open a lecture to hear what each diagram, chart and formula teaches,
          and get the lecture in braille. It works with the screen reader you already use.</p>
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

      <AddLecture demo={demo} onOpen={onOpen} onChanged={() => api.lectures().then(setItems).catch(() => {})} />

    </>
  )
}
