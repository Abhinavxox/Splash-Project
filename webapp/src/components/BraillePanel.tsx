import { useState } from 'react'
import { api, type BrailleInfo } from '../api'
import { save } from '../downloads'

interface Props { lecture: string; initial: BrailleInfo | null }

// R3: braille output (prototype/braille.py). BRF for the APH Monarch and other displays,
// a Unicode preview for sighted checkers, and tactile images.
export function BraillePanel({ lecture, initial }: Props) {
  const [info, setInfo] = useState<BrailleInfo | null>(initial)
  const [width, setWidth] = useState(32)
  const [busy, setBusy] = useState(false)
  const [msg, setMsg] = useState('')
  const [error, setError] = useState('')

  async function make() {
    setBusy(true)
    setError('')
    setMsg('Making braille, please wait.')
    try {
      const r = await api.braille(lecture, width)
      setInfo(r)
      setMsg('Braille is ready. The download link is below.')
    } catch (e) {
      setMsg('')
      setError((e as Error).message)
    } finally {
      setBusy(false)
    }
  }

  const nums = info?.check.reduce((a, c) => a + Number(c.numbers), 0) ?? 0
  const numsLost = info?.check.reduce((a, c) => a + Number(c.numbers_lost), 0) ?? 0
  const words = info?.check.reduce((a, c) => a + Number(c.words || 0), 0) ?? 0
  const wordsLost = info?.check.reduce((a, c) => a + Number(c.words_lost || 0), 0) ?? 0

  return (
    <section className="braille" aria-labelledby="braille-h">
      <h2 id="braille-h" tabIndex={-1}>Braille</h2>
      <p>Unified English Braille, grade 2, made with liblouis. Download the BRF file and open it on a refreshable
        braille display, the APH Monarch, or an embosser.</p>
      <div className="card">
        <form className="row" onSubmit={(e) => { e.preventDefault(); make() }}>
          <label>
            Cells per line
            <select value={width} onChange={(e) => setWidth(Number(e.target.value))}>
              <option value={32}>32 (APH Monarch)</option>
              <option value={40}>40 (most displays and embossers)</option>
              <option value={20}>20 (small displays)</option>
            </select>
          </label>
          <button type="submit" disabled={busy}>{busy ? 'Making…' : info ? 'Make braille again' : 'Make braille'}</button>
        </form>
        <p aria-live="polite" className="status">{msg}</p>
        {error && <p className="error" role="alert">{error}</p>}
      </div>

      {info && (
        <>
          <p><a className="button" href={info.brf} download>Download braille file (BRF)</a></p>
          <div className="card">
            <h3>Check</h3>
            <p>The braille was translated back to print to test that nothing was lost:
              <strong> {nums - numsLost} of {nums} numbers</strong> and
              <strong> {words - wordsLost} of {words} words</strong> came back.</p>
            <p className="hint">This checks the software. No braille reader has checked this output yet.</p>
          </div>
          <section className="card" aria-labelledby="bp-h">
            <h3 id="bp-h">The braille, as dots</h3>
            <p className="hint">What the file contains, shown as braille cells. Useful for sighted staff and teachers who read braille.</p>
            <pre className="braille-preview" aria-label="Braille preview in Unicode braille cells">{info.preview}</pre>
            <p><button type="button" className="secondary-btn"
              onClick={() => save(new Blob([info.preview], { type: 'text/plain;charset=utf-8' }), info.brf.split('/').pop()!.replace(/\.brf$/i, '') + '-dots.txt')}>
              Download dots (text file)</button></p>
          </section>
          {info.graphics.length > 0 && (
            <details className="card plain">
              <summary>Tactile images for the Monarch's Tactile Viewer ({info.graphics.length})</summary>
              <p className="hint">Black-and-white versions of each slide. They still contain print text, which cannot be felt.</p>
              <ul className="graphics">
                {info.graphics.map((g) => (
                  <li key={g}>
                    <a href={g} download>
                      <img src={g} alt={`Tactile image, ${g.split('/').pop()}. Download for a tactile viewer.`} />
                    </a>
                  </li>
                ))}
              </ul>
            </details>
          )}
        </>
      )}
    </section>
  )
}
