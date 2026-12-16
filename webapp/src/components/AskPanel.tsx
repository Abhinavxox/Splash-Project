import { useState } from 'react'
import { api, type Turn } from '../api'
import { exampleQuestions } from '../examples'

interface Props {
  lecture: string
  page: number
  turns?: Turn[]
  onTurns?: (t: Turn[]) => void
}

// R2: back-and-forth follow-up questions about one slide.
// Answers come only from that slide (prototype/ask.py). Each new answer is announced
// once through a polite live region; the full conversation stays readable as a list.
export function AskPanel({ lecture, page, turns: outer, onTurns }: Props) {
  const [question, setQuestion] = useState('')
  const [inner, setInner] = useState<Turn[]>([])
  const turns = outer ?? inner
  const setTurns = onTurns ?? setInner
  const [busy, setBusy] = useState(false)
  const [status, setStatus] = useState('')
  const [error, setError] = useState('')
  const id = `ask-${page}`

  async function submit(e: React.FormEvent) {
    e.preventDefault()
    await send(question)
  }

  async function send(raw: string) {
    const q = raw.trim()
    if (!q) {
      setError('Please type a question first.')
      return
    }
    setBusy(true)
    setError('')
    setStatus('Getting the answer, please wait.')
    try {
      const r = await api.ask(lecture, page, q, turns)
      setTurns([...turns, { question: q, answer: r.answer }])
      setQuestion('')
      setStatus(`Answer: ${r.answer}`)
    } catch (err) {
      setStatus('')
      setError((err as Error).message)
    } finally {
      setBusy(false)
    }
  }

  return (
    <section className="ask" aria-labelledby={`${id}-h`}>
      <h3 id={`${id}-h`}>Ask about slide {page}</h3>
      {turns.length > 0 && (
        <ol className="turns" aria-label={`Conversation about slide ${page}`}>
          {turns.map((t, i) => (
            <li key={i}>
              <p className="q"><span className="who">You asked:</span> {t.question}</p>
              <p className="a"><span className="who">Answer:</span> {t.answer}</p>
            </li>
          ))}
        </ol>
      )}
      {turns.length === 0 && (
        <div className="examples">
          <h4 id={`${id}-ex`}>Try a question</h4>
          <ul aria-labelledby={`${id}-ex`}>
            {exampleQuestions(lecture, page).map((q) => (
              <li key={q}><button type="button" className="chip" disabled={busy} onClick={() => send(q)}>{q}</button></li>
            ))}
          </ul>
          <p className="hint">Or type your own below.</p>
        </div>
      )}
      <form onSubmit={submit} className="ask-form">
        <label htmlFor={`${id}-q`}>
          {turns.length ? 'Ask a follow-up question' : 'Your question about this slide'}
        </label>
        <div className="row">
          <input id={`${id}-q`} type="text" value={question} maxLength={500} autoComplete="off"
            onChange={(e) => setQuestion(e.target.value)} aria-describedby={`${id}-hint`}
            aria-invalid={error ? true : undefined} />
          <button type="submit" disabled={busy}>{busy ? 'Asking…' : 'Ask'}</button>
        </div>
        <p id={`${id}-hint`} className="hint">Answers use only what is on this slide.</p>
      </form>
      <p className="sr-only" aria-live="polite" aria-atomic="true">{status}</p>
      {error && <p className="error" role="alert">{error}</p>}
    </section>
  )
}
