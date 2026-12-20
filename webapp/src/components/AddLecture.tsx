import { useEffect, useRef, useState } from 'react'
import { api, DEMO_MESSAGE, type JobState, type Plan, type UploadKind } from '../api'

interface Props { demo: boolean; onOpen: (name: string) => void; onChanged: () => void }

type Step = 'pick' | 'sending' | 'choose' | 'running' | 'video'

const size = (n: number) => n > 1e6 ? `${(n / 1e6).toFixed(1)} MB` : `${Math.max(1, Math.round(n / 1e3))} KB`
const mmss = (s: number) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`
const range = (ps: number[]) => ps.length === 1 ? `page ${ps[0]}` : `pages ${ps[0]}–${ps[ps.length - 1]}`
const usd = (n: number) => n < 0.995 ? `${Math.max(1, Math.round(n * 100))} cents` : `$${n.toFixed(2)}`

// Add a lecture in steps: 1. choose a PDF or paste a YouTube link. 2. For a PDF, the server reads the
// page titles once and proposes chapters; the user keeps all or some, and picks narration.
// 3. The chosen pages run in small batches, one at a time; the bar shows real progress.
export function AddLecture({ demo, onOpen, onChanged }: Props) {
  const [kind, setKind] = useState<UploadKind>('pdf')
  const [step, setStep] = useState<Step>('pick')
  const [picked, setPicked] = useState<File | null>(null)
  const [link, setLink] = useState('')
  const [drag, setDrag] = useState(false)
  const [sent, setSent] = useState(0)
  const [plan, setPlan] = useState<Plan | null>(null)
  const [chosen, setChosen] = useState<Set<number>>(new Set())
  const [narrate, setNarrate] = useState(false)
  const [job, setJob] = useState<JobState | null>(null)
  const [elapsed, setElapsed] = useState(0)
  const [error, setError] = useState('')
  const [status, setStatus] = useState('')
  const file = useRef<HTMLInputElement>(null)
  const url = useRef<HTMLInputElement>(null)
  const busy = step === 'sending' || step === 'video' || (step === 'running' && job?.status === 'running')

  // Poll the job every 2 seconds while it runs.
  useEffect(() => {
    if (step !== 'running' || !plan) return
    let stop = false
    const tick = async () => {
      try {
        const j = await api.job(plan.name)
        if (stop) return
        setJob(j)
        if (j.status !== 'running') {
          onChanged()
          setStatus(j.status === 'done' ? 'Done. Every chosen slide is described and checked.'
            : j.status === 'partly' ? 'Finished, but some batches failed. You can retry them.'
              : j.status === 'stopped' ? 'The server stopped before the end. Press Retry to continue where it stopped.'
                : 'Every batch failed. Check the server and retry.')
          return
        }
        if (j.done > 0) onChanged()
      } catch (e) { setError((e as Error).message) }
      if (!stop) setTimeout(tick, 2000)
    }
    tick()
    return () => { stop = true }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [step, plan])

  useEffect(() => {
    if (step !== 'video') return
    const t0 = Date.now()
    const id = setInterval(() => setElapsed(Math.round((Date.now() - t0) / 1000)), 1000)
    return () => clearInterval(id)
  }, [step])

  function reset() {
    setStep('pick'); setPlan(null); setJob(null); setSent(0); setStatus(''); setError('')
  }

  function choose(f: File | undefined | null) {
    setError('')
    if (!f) return
    if (!/\.pdf$/i.test(f.name) && f.type !== 'application/pdf') { setError('That file is not a PDF. Please choose a PDF file.'); return }
    if (f.size > 200e6) { setError('That file is larger than 200 MB. Split it into parts and add them one by one.'); return }
    setPicked(f)
  }

  async function submit(e: React.FormEvent) {
    e.preventDefault()
    if (demo) { setError(DEMO_MESSAGE); return }
    setError('')
    if (kind === 'youtube') {
      const addr = link.trim()
      if (!addr) { setError('Please paste a YouTube address first.'); return }
      if (!/^https?:\/\/(www\.|m\.)?(youtube\.com|youtu\.be)\//i.test(addr)) {
        setError('That does not look like a YouTube link. It should start with https://www.youtube.com/ or https://youtu.be/.'); return
      }
      setStep('video'); setElapsed(0)
      setStatus('Processing the video: picking up to 12 frames, describing and checking them. This can take a few minutes.')
      try {
        const r = await api.uploadUrl(addr)
        setStatus('Done. Opening the lecture.')
        onOpen(r.name)
      } catch (err) { setStep('pick'); setStatus(''); setError((err as Error).message) }
      return
    }
    if (!picked) { setError('Please choose a PDF file first.'); return }
    setStep('sending'); setSent(0)
    setStatus(`Uploading ${picked.name}, then reading its page titles to find the chapters.`)
    try {
      const p = await api.plan(picked, kind === 'paper' ? 'paper' : 'pdf', setSent)
      setPlan(p)
      setChosen(new Set(p.sections.map((_, i) => i)))
      setStep('choose')
      setStatus(`Found ${p.sections.length} ${p.sections.length === 1 ? 'part' : 'parts'} in ${p.pages} pages. Choose what to make accessible.`)
    } catch (err) { setStep('pick'); setStatus(''); setError((err as Error).message) }
  }

  const pages = plan ? plan.sections.filter((_, i) => chosen.has(i)).flatMap((s) => s.pages) : []
  const batches = plan ? Math.ceil(pages.length / plan.batch_size) : 0
  const cost = plan ? pages.length * (plan.cost_per_page + (narrate ? plan.narration_per_page : 0)) : 0

  async function start(retry = false) {
    if (!plan || !pages.length) { setError('Choose at least one chapter.'); return }
    setError('')
    try {
      setJob(await api.startJob(plan.name, retry && job ? jobPages(job) : pages, narrate))
      setStep('running')
      setStatus(retry ? 'Retrying the batches that did not finish.' : `Started: ${pages.length} pages in ${batches} ${batches === 1 ? 'batch' : 'batches'}.`)
    } catch (err) { setError((err as Error).message) }
  }

  const toggle = (i: number) => setChosen((c) => { const n = new Set(c); if (n.has(i)) n.delete(i); else n.add(i); return n })

  return (
    <section aria-labelledby="up-h" className="add">
      <h2 id="up-h">Add a lecture</h2>

      {(step === 'pick' || step === 'sending' || step === 'video') && (
        <form onSubmit={submit}>
          <fieldset className="kinds">
            <legend>What are you adding?</legend>
            <div className="kind-cards">
              {([['pdf', 'Lecture slides', 'PDF file', 'Lecture slides (PDF)'], ['paper', 'Research paper or book', 'PDF file', 'Research paper (PDF)'], ['youtube', 'YouTube video', 'Paste a link', 'YouTube video']] as const).map(([k, label, sub, name]) => (
                <label key={k} className={'kind-card' + (kind === k ? ' on' : '')}>
                  <input type="radio" name="kind" value={k} aria-label={name} checked={kind === k} disabled={busy}
                    onChange={() => { setKind(k); setError('') }} />
                  <span className="kc-icon" aria-hidden="true">{k === 'youtube' ? '\u25B6' : k === 'paper' ? '\u2261' : '\u25A4'}</span>
                  <span className="kc-t">{label}</span>
                  <span className="kc-s">{sub}</span>
                </label>
              ))}
            </div>
          </fieldset>

          {kind === 'youtube' ? (
            <div className="link-box">
              <label htmlFor="yt">YouTube address</label>
              <div className="row">
                <input id="yt" type="text" inputMode="url" placeholder="https://www.youtube.com/watch?v=…" ref={url}
                  value={link} onChange={(e) => setLink(e.target.value)} disabled={busy} />
                <button type="button" className="secondary" disabled={busy}
                  onClick={async () => { try { setLink((await navigator.clipboard.readText()).trim()) } catch { url.current?.focus() } }}>Paste</button>
              </div>
            </div>
          ) : (
            <div className={'drop' + (drag ? ' over' : '') + (picked ? ' has' : '')}
              onDragOver={(e) => { e.preventDefault(); setDrag(true) }}
              onDragLeave={() => setDrag(false)}
              onDrop={(e) => { e.preventDefault(); setDrag(false); if (!busy) choose(e.dataTransfer.files[0]) }}>
              <input id="pdf" className="visually-hidden" type="file" aria-label="PDF file" accept="application/pdf,.pdf" ref={file}
                disabled={busy} onChange={(e) => choose(e.target.files?.[0])} />
              {picked ? (
                <div className="picked">
                  <span className="file-icon" aria-hidden="true">PDF</span>
                  <span><b>{picked.name}</b><br /><span className="hint">{size(picked.size)}</span></span>
                  {!busy && <button type="button" className="link" onClick={() => { setPicked(null); if (file.current) file.current.value = '' }}>Remove</button>}
                </div>
              ) : (
                <>
                  <span className="drop-icon" aria-hidden="true">{'\u2191'}</span>
                  <p className="drop-t">Drag a PDF here</p>
                  <p className="hint">or</p>
                </>
              )}
              <label htmlFor="pdf" className={'button' + (picked ? ' secondary' : '')}>{picked ? 'Choose a different file' : 'Choose a PDF file'}</label>
            </div>
          )}

          <p className="hint">
            {kind === 'paper' && 'Only pages with figures, tables or equations are described. Up to 200 MB.'}
            {kind === 'youtube' && 'Lectern takes up to 12 frames where the picture changes, and the video\'s English captions. Videos without captions work less well.'}
            {kind === 'pdf' && 'Next you choose which chapters to make accessible. Up to 200 MB.'}
          </p>
          <button type="submit" className="go" disabled={busy}>
            {busy ? 'Working…' : kind === 'youtube' ? 'Make accessible' : 'Next: choose chapters'}
          </button>

          {step === 'sending' && (
            <div className="progress-wrap">
              <div className="bar" role="progressbar" aria-label="Upload" aria-valuemin={0} aria-valuemax={100} aria-valuenow={Math.round(sent * 100)}>
                <span style={{ width: `${Math.round(sent * 100)}%` }} /></div>
              <p className="hint">{sent < 1 ? `${Math.round(sent * 100)}% uploaded` : 'Uploaded. Reading the page titles to find the chapters…'}</p>
            </div>
          )}
          {step === 'video' && (
            <div className="progress-wrap">
              <div className="bar indeterminate" role="progressbar" aria-label="Processing" aria-valuetext={`Working, ${mmss(elapsed)} so far`}><span /></div>
              <p className="hint">Working… {mmss(elapsed)}</p>
            </div>
          )}
        </form>
      )}

      {step === 'choose' && plan && (
        <div className="plan">
          <p><b>{picked?.name}</b> · {plan.pages} {plan.kind === 'paper' ? `pages with figures, tables or equations (of ${plan.total_pages})` : 'pages'}
            {' · '}{plan.source === 'ai' ? 'parts found from the page titles' : 'split into groups of 10 pages'}</p>
          <fieldset className="chapters">
            <legend>Which parts should Lectern make accessible?</legend>
            <div className="row">
              <button type="button" className="link" onClick={() => setChosen(new Set(plan.sections.map((_, i) => i)))}>Select all</button>
              <button type="button" className="link" onClick={() => setChosen(new Set())}>Select none</button>
            </div>
            <ul>
              {plan.sections.map((s, i) => (
                <li key={i}>
                  <label className={'chapter' + (chosen.has(i) ? ' on' : '')}>
                    <input type="checkbox" checked={chosen.has(i)} onChange={() => toggle(i)} />
                    <span className="ch-t">{s.title}</span>
                    <span className="ch-m">{range(s.pages)} · {s.pages.length} {s.pages.length === 1 ? 'page' : 'pages'}</span>
                  </label>
                </li>
              ))}
            </ul>
          </fieldset>
          <label className="check-row">
            <input type="checkbox" checked={narrate} onChange={(e) => setNarrate(e.target.checked)} />
            <span>Also make narration (a calm voice for each slide, checked line by line)</span>
          </label>
          <div className="summary card">
            <b>{pages.length} {pages.length === 1 ? 'page' : 'pages'}</b> in {batches} {batches === 1 ? 'batch' : 'batches'} of up to {plan.batch_size}
            {' · '}about {usd(cost)} in AI fees{narrate ? ', narration included' : ''}.
            <span className="hint"> Slides open as soon as their batch is done.</span>
          </div>
          <div className="row">
            <button type="button" className="go" disabled={!pages.length} onClick={() => start()}>Start</button>
            <button type="button" className="secondary-btn" onClick={reset}>Back</button>
          </div>
        </div>
      )}

      {step === 'running' && plan && job && (
        <div className="progress-wrap job">
          <p className="job-head"><b>{picked?.name ?? plan.name}</b></p>
          <div className="bar" role="progressbar" aria-label="Progress" aria-valuemin={0} aria-valuemax={100} aria-valuenow={Math.round(job.progress * 100)}>
            <span style={{ width: `${Math.round(job.progress * 100)}%` }} /></div>
          <p className="job-count">
            <b>{job.done} of {job.total}</b> slides described and checked
            {job.narrate && <> · <b>{job.narrated} of {job.total}</b> narrated</>}
            {' · '}{mmss(job.seconds)}
          </p>
          {job.current && <p className="hint">{job.current}</p>}
          <ol className="batches" aria-label="Batches">
            {job.batches.map((b, i) => (
              <li key={i} className={b.status} title={b.error || undefined}>
                <span className="b-n">{i + 1}</span>
                <span className="b-p">{range(b.pages)}</span>
                <span className="b-s">{b.status === 'done' ? 'Done' : b.status === 'running' ? 'Working' : b.status === 'failed' ? 'Failed' : 'Waiting'}</span>
              </li>
            ))}
          </ol>
          {job.batches.some((b) => b.status === 'failed') && job.status !== 'running' && (
            <p className="error" role="alert">Failed: {job.batches.filter((b) => b.status === 'failed').map((b) => `${range(b.pages)} (${b.error || 'unknown error'})`).join('; ')}</p>
          )}
          <div className="row">
            <button type="button" disabled={job.done === 0} onClick={() => onOpen(plan.name)}>
              {job.status === 'running' ? 'Open the slides that are ready' : 'Open the lecture'}</button>
            {(job.status === 'partly' || job.status === 'failed' || job.status === 'stopped') &&
              <button type="button" className="secondary-btn" onClick={() => start(true)}>Retry what did not finish</button>}
            {job.status !== 'running' && <button type="button" className="secondary-btn" onClick={reset}>Add another</button>}
          </div>
        </div>
      )}

      <p className="status" aria-live="polite">{status}</p>
      {error && <p className="error" role="alert">{error}</p>}
      <p className="hint">Slides are described by an AI model (Gemini), then checked by a second pass. Descriptions can still contain mistakes.</p>
      {demo && <p className="hint" role="note">{DEMO_MESSAGE}</p>}
    </section>
  )
}

function jobPages(j: JobState) { return j.batches.flatMap((b) => b.pages) }
