import { useEffect, useRef } from 'react'
import { EXAMPLE_LECTURE, EXAMPLE_SLIDE } from '../examples'

export const WELCOME_KEY = 'lectern-welcomed'

interface Props { onDone: () => void; onTry: (hash: string) => void }

// First-visit onboarding: what Lectern does, in three steps, with a one-click example.
export function Welcome({ onDone, onTry }: Props) {
  const heading = useRef<HTMLHeadingElement>(null)
  useEffect(() => heading.current?.focus(), [])
  const finish = (hash?: string) => {
    localStorage.setItem(WELCOME_KEY, '1')
    onDone()
    if (hash) onTry(hash)
  }
  return (
    <section className="welcome" aria-labelledby="welcome-h">
      <h2 id="welcome-h" tabIndex={-1} ref={heading}>Welcome to Lectern</h2>
      <p className="lead">Lectern turns lecture slides into words you can read with your screen reader, answers your
        questions about them, and makes braille. Here is how it works.</p>
      <ol className="onboard">
        <li>
          <span className="step">1</span>
          <div><h3>Open a lecture</h3><p>Pick one from the list below, or add your own PDF.</p></div>
        </li>
        <li>
          <span className="step">2</span>
          <div><h3>Explain</h3><p>Each slide is described in words: a short overview first, then the details,
            formulas and tables. Press H to move between headings.</p></div>
        </li>
        <li>
          <span className="step">3</span>
          <div><h3>Ask</h3><p>Ask a question about the slide you are on, or pick a ready-made one. You can ask
            follow-ups. If the slide does not show the answer, Lectern says so.</p></div>
        </li>
        <li>
          <span className="step">4</span>
          <div><h3>Braille</h3><p>Download the whole lecture as a braille file for your display or an APH Monarch.</p></div>
        </li>
      </ol>
      <div className="row">
        <button onClick={() => finish(`#/lecture/${EXAMPLE_LECTURE}/${EXAMPLE_SLIDE}`)}>Try the example lecture</button>
        <button className="secondary-btn" onClick={() => finish()}>Skip, I'll explore</button>
      </div>
    </section>
  )
}
