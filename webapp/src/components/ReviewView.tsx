import { useEffect, useRef, useState } from 'react'
import { api, appMode, DEMO_MESSAGE, type Lecture, type ReviewItem, type Slide } from '../api'
import { reviewHash } from '../routes'

interface Props { name: string | null; page: number | null }

// PD-1: the SAS review view. It lists slides whose check left a question open, and lets a person
// correct the description and mark the slide approved. Formulas and tables are not edited here.
export function ReviewView({ name, page }: Props) {
  const [items, setItems] = useState<ReviewItem[] | null>(null)
  const [error, setError] = useState('')
  const [showAll, setShowAll] = useState(false)
  const [demo, setDemo] = useState(false)
  const [version, setVersion] = useState(0)

  useEffect(() => {
    api.reviewItems().then(setItems).catch((e) => setError(e.message))
  }, [version])
  useEffect(() => { appMode().then((m) => setDemo(m === 'demo')) }, [])

  if (error) return <p className="error" role="alert">{error}</p>
  if (!items) return <p className="state loading" role="status">Loading the review list…</p>

  const pending = items.filter((i) => i.needs_review)
  const shown = showAll ? items : pending
  const sel = name && page ? items.find((i) => i.lecture === name && i.page === page) : undefined

  return (
    <div className="review">
      <h1>Review for SAS staff</h1>
      <p className="lead">Slides whose description could not be fully confirmed against the slide are listed here.
        Read the description, correct it if needed, and approve it before it goes to a student.</p>
      {demo && <p className="hint" role="note">Demo website: your edits and approvals are saved in this browser only.</p>}

      <section aria-labelledby="rv-list">
        <h2 id="rv-list">{showAll ? 'All slides' : 'Slides that need a person'} ({shown.length})</h2>
        <p><label className="check-inline"><input type="checkbox" checked={showAll} onChange={(e) => setShowAll(e.target.checked)} />
          {' '}Show every slide, not only the ones that need a person</label></p>
        {shown.length === 0 && (
          <p className="empty">Nothing needs a person right now. Every checked description was confirmed against its slide.
            {!showAll && ' Tick the box above to review any slide anyway.'}</p>
        )}
        {shown.length > 0 && (
          <ul className="review-list">
            {shown.map((i) => (
              <li key={`${i.lecture}/${i.page}`}>
                <a href={reviewHash(i.lecture, i.page)} aria-current={sel === i ? 'page' : undefined}>
                  <span className="t">{i.lecture_title}, slide {i.page}: {i.title}</span>
                </a>
                <span className="m">
                  {i.status === 'approved' ? ' · Approved' : i.needs_review ? ' · Needs a person' : i.checked ? ' · Checked, nothing flagged' : ' · Not checked yet'}
                  {i.edited ? ' · Edited by a person' : ''}
                </span>
                {i.needs_review && <ul className="reasons">{i.reasons.map((r) => <li key={r}>{r}</li>)}</ul>}
              </li>
            ))}
          </ul>
        )}
      </section>

      {name && page && <Editor key={`${name}/${page}`} name={name} page={page} onSaved={() => setVersion((v) => v + 1)} />}
    </div>
  )
}

function Editor({ name, page, onSaved }: { name: string; page: number; onSaved: () => void }) {
  const [lecture, setLecture] = useState<Lecture | null>(null)
  const [slide, setSlide] = useState<Slide | null>(null)
  const [overview, setOverview] = useState('')
  const [parts, setParts] = useState('')
  const [rel, setRel] = useState('')
  const [msg, setMsg] = useState('')
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  const heading = useRef<HTMLHeadingElement>(null)

  useEffect(() => {
    api.lecture(name).then((l) => {
      setLecture(l)
      const s = l.slides.find((x) => x.page === page) ?? null
      setSlide(s)
      if (s) { setOverview(s.description.overview); setParts(s.description.parts.join('\n')); setRel(s.description.relationships) }
    }).catch((e) => setError(e.message))
  }, [name, page])
  useEffect(() => { if (slide) heading.current?.focus() }, [slide])

  if (error) return <p className="error" role="alert">{error}</p>
  if (!lecture || !slide) return <p className="state loading" role="status">Loading the slide…</p>

  async function save(approve: boolean) {
    if (!overview.trim()) { setError('The overview cannot be empty.'); return }
    setBusy(true); setError(''); setMsg('')
    try {
      const s = await api.review(name, page, {
        description: { overview, parts: parts.split('\n').map((p) => p.trim()).filter(Boolean), relationships: rel },
        ...(approve ? { status: 'approved' as const } : {}),
      })
      setSlide(s)
      setMsg(approve ? 'Saved and approved.' : 'Saved. This slide is not approved yet.')
      onSaved()
    } catch (e) {
      setError((e as Error).message === 'Failed to fetch' ? DEMO_MESSAGE : (e as Error).message)
    } finally { setBusy(false) }
  }

  async function reopen() {
    setBusy(true); setError('')
    try { setSlide(await api.review(name, page, { status: 'pending' })); setMsg('Approval removed.'); onSaved() }
    catch (e) { setError((e as Error).message) } finally { setBusy(false) }
  }

  const c = slide.check
  const flagged = c?.claims.filter((x) => x.verdict !== 'supported') ?? []
  const approved = slide.review?.status === 'approved'

  return (
    <section aria-labelledby="rv-edit" className="editor">
      <h2 id="rv-edit" tabIndex={-1} ref={heading}>Review slide {page} of {lecture.title}</h2>
      <p>Status: <strong>{approved ? 'Approved' : slide.needs_review ? 'Needs a person' : 'Not approved'}</strong>
        {slide.review?.edited ? ' (edited by a person)' : ''}</p>

      {slide.reasons && slide.reasons.length > 0 && (
        <>
          <h3>Why it was flagged</h3>
          <ul className="reasons">{slide.reasons.map((r) => <li key={r}>{r}</li>)}</ul>
        </>
      )}
      {flagged.length > 0 && (
        <>
          <h3>Claims the check could not confirm</h3>
          <ul className="claims">{flagged.map((x) => <li key={x.id}><p>{x.text}</p><p className="evidence">{x.evidence}</p></li>)}</ul>
        </>
      )}
      {slide.narration?.check.dropped.length ? (
        <>
          <h3>Narration lines left out</h3>
          <ul className="claims">{slide.narration.check.dropped.map((d) => <li key={d.text}><p>{d.text}</p><p className="evidence">{d.evidence}</p></li>)}</ul>
        </>
      ) : null}

      <details>
        <summary>Show the original slide</summary>
        <a href={slide.image} target="_blank" rel="noreferrer">
          <img src={slide.image} alt={`Original image of slide ${slide.page}. Open it in a new tab to see it larger.`} />
        </a>
      </details>

      <form onSubmit={(e) => { e.preventDefault(); void save(true) }} className="edit-form">
        <h3>Description</h3>
        <label htmlFor="rv-ov">Overview</label>
        <textarea id="rv-ov" rows={3} value={overview} onChange={(e) => setOverview(e.target.value)} />
        <label htmlFor="rv-parts">Parts (one per line)</label>
        <textarea id="rv-parts" rows={6} value={parts} onChange={(e) => setParts(e.target.value)} />
        <label htmlFor="rv-rel">How the parts relate</label>
        <textarea id="rv-rel" rows={4} value={rel} onChange={(e) => setRel(e.target.value)} />
        <p className="hint">Formulas and tables are shown as made; they are not edited here. If you change the text, narration made earlier is hidden until it is made again.</p>
        <div className="row">
          <button type="submit" disabled={busy}>{approved ? 'Save and keep approved' : 'Save and approve'}</button>
          <button type="button" className="secondary-btn" disabled={busy} onClick={() => void save(false)}>Save without approving</button>
          {approved && <button type="button" className="secondary-btn" disabled={busy} onClick={reopen}>Remove approval</button>}
        </div>
      </form>
      <p className="status" role="status">{msg}</p>
      {error && <p className="error" role="alert">{error}</p>}
    </section>
  )
}
