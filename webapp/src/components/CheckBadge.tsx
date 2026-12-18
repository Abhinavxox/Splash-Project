import { useState } from 'react'
import { api, appMode, DEMO_MESSAGE, type Slide } from '../api'

interface Props { lecture: string; slide: Slide; onSlide?: (s: Slide) => void }

const VERDICT = { supported: 'Supported', wrong: 'Wrong', not_checkable: 'Could not be confirmed' } as const

// The accuracy badge (N1). The words carry the meaning, not the colour. The full report is on demand.
export function CheckBadge({ lecture, slide, onSlide }: Props) {
  const c = slide.check
  const approved = slide.review?.status === 'approved'
  const [busy, setBusy] = useState(false)
  const [msg, setMsg] = useState('')
  const id = `check-${slide.page}`

  async function run() {
    if ((await appMode()) === 'demo') { setMsg(DEMO_MESSAGE); return }
    setBusy(true)
    setMsg('Checking this slide. This takes about a minute.')
    try {
      const s = await api.check(lecture, slide.page)
      onSlide?.(s)
      setMsg('The check is done.')
    } catch (e) {
      setMsg((e as Error).message)
    } finally {
      setBusy(false)
    }
  }

  if (!c) {
    return (
      <div className="check-badge neutral">
        <p><strong>Not checked yet.</strong> Nobody has compared this description with the slide.</p>
        <p><button type="button" className="secondary-btn" disabled={busy} onClick={run}>{busy ? 'Checking…' : 'Check this slide'}</button></p>
        <p className="status" role="status">{msg}</p>
      </div>
    )
  }

  const allGood = !c.needs_human_check && c.n_claims > 0 && c.n_supported === c.n_claims
  let headline: string
  if (approved) headline = 'A person reviewed this description and approved it.'
  else if (c.needs_human_check) headline = 'Needs a person to check.'
  else if (c.n_claims === 0) headline = 'Nothing to check: this slide has no description content to compare.'
  else if (allGood) headline = `Checked: ${c.n_claims} claims, all supported.`
  else headline = `Checked: ${c.n_supported} of ${c.n_claims} claims supported.`

  return (
    <div className={`check-badge ${c.needs_human_check && !approved ? 'warn' : 'ok'}`}>
      <p id={id} className="check-line"><strong>{headline}</strong>
        {approved && c.needs_human_check && <span> The automatic check had left questions open.</span>}
        {c.changed && <span> The check corrected this description automatically ({c.rounds_used} {c.rounds_used === 1 ? 'round' : 'rounds'}).</span>}
      </p>
      {c.needs_human_check && !approved && (
        <ul className="reasons">{c.reasons.map((r) => <li key={r}>{r}</li>)}</ul>
      )}
      <details>
        <summary>Show the check report</summary>
        <p className="hint">Each claim in the description was compared with the slide image by a separate model call.
          {' '}{c.n_supported} supported, {c.n_wrong} wrong, {c.n_unsure} could not be confirmed.</p>
        <ol className="claims" aria-label={`Claims checked on slide ${slide.page}`}>
          {c.claims.map((cl) => (
            <li key={cl.id}>
              <p><span className={`verdict ${cl.verdict}`}>{VERDICT[cl.verdict]}.</span> {cl.text}</p>
              <p className="evidence">{cl.evidence}{cl.source === 'web' ? ' (checked on the web)' : ''}</p>
            </li>
          ))}
        </ol>
      </details>
    </div>
  )
}
