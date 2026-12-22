import { useEffect, useState } from 'react'
import { api, type Lecture } from '../api'
import { ListenPanel } from './ListenPanel'

// Showcase: real Lectern output for six kinds of visual, next to the kind of one-line description that is
// usually written. The one-line descriptions were written by our team to show that usual style; they are
// not quotes from any person or tool.
interface Example { lecture: string; page: number; kind: string; typical: string }

const EXAMPLES: Example[] = [
  { lecture: 'lecture2', page: 23, kind: 'Lecture slide with a worked example', typical: 'A slide showing two small image matrices and their difference.' },
  { lecture: 'gallery', page: 1, kind: 'Food web (science diagram)', typical: 'A food web diagram of pond plants and animals.' },
  { lecture: 'gallery', page: 2, kind: 'Life cycle with photos', typical: 'Four photos of a mosquito life cycle, labelled A to D.' },
  { lecture: 'gallery', page: 3, kind: 'Line chart', typical: 'A line chart of a poverty rate from 2000 to 2019.' },
  { lecture: 'gallery', page: 4, kind: 'Bar chart', typical: 'A bar chart comparing CO2 emissions of different kinds of transport.' },
  { lecture: 'gallery', page: 6, kind: 'Pie chart', typical: 'A pie chart of household spending.' },
  { lecture: 'gallery', page: 5, kind: 'Equation', typical: 'A physics equation.' },
  { lecture: 'gallery', page: 7, kind: 'Data-flow diagram (machine learning)', typical: 'A diagram of a linear classifier.' },
  { lecture: 'gallery', page: 8, kind: 'Geometry diagram (computer vision)', typical: 'A pinhole camera diagram with similar triangles.' },
  { lecture: 'gallery', page: 9, kind: 'Algorithm step (sorting)', typical: 'A screenshot of a quicksort animation.' },
  { lecture: 'gallery', page: 10, kind: 'Textbook page with formulas', typical: 'A page of text about logistic regression.' },
]

const words = (s: string) => s.split(/\s+/).filter(Boolean).length

// The braille preview holds the whole lecture; each slide starts with "Slide #n" in braille.
function brailleFor(preview: string, index: number): string {
  const parts = preview.split(/(?=⠠⠎⠇⠊⠙⠑⠀⠼)/).filter((p) => p.trim())
  return (parts[index] ?? '').trim()
}

export function Examples() {
  const [lectures, setLectures] = useState<Record<string, Lecture>>({})
  const [error, setError] = useState('')
  const [mode, setMode] = useState<'understand' | 'layout'>('understand')
  // The five picture examples were run twice through the structured pipeline, once in each explain mode.
  const nameFor = (ex: Example) => (ex.lecture === 'gallery' ? `gallery-${mode}` : ex.lecture)

  useEffect(() => {
    const names = [...new Set(EXAMPLES.flatMap((e) => e.lecture === 'gallery' ? ['gallery-understand', 'gallery-layout'] : [e.lecture]))]
    Promise.all(names.map((n) => api.lecture(n)))
      .then((ls) => setLectures(Object.fromEntries(ls.map((l) => [l.name, l]))))
      .catch((e) => setError((e as Error).message))
  }, [])

  return (
    <article className="examples">
      <h1>Examples: what Lectern says about a picture</h1>
      <p className="lead">Eleven real visuals of different kinds, each run through Lectern in both ways of explaining. For each one you can compare a usual one-line
        description with Lectern’s explanation, see the accuracy check, play the narration and read the braille.</p>

      <h2>A one-line description and Lectern, side by side</h2>
      <table className="compare">
        <thead><tr><th scope="col"></th><th scope="col">A usual one-line description</th><th scope="col">Lectern</th></tr></thead>
        <tbody>
          <tr><th scope="row">Says what the picture is</th><td>Yes</td><td>Yes</td></tr>
          <tr><th scope="row">Gives the values, labels and steps</th><td>Rarely</td><td>Yes, all of them</td></tr>
          <tr><th scope="row">Explains how the parts connect</th><td>No</td><td>Yes</td></tr>
          <tr><th scope="row">Every fact checked against the image</th><td>No</td><td>Yes; unsure facts go to a person</td></tr>
          <tr><th scope="row">Narration and braille</th><td>No</td><td>Yes, made from the checked text</td></tr>
        </tbody>
      </table>
      <p className="hint">The one-line descriptions below were written by our team to show the usual style of alt text.
        They are not quotes from a person or a tool.</p>

      <fieldset className="mode-pick">
        <legend>How Lectern explains a picture</legend>
        <label><input type="radio" name="mode" checked={mode === 'understand'} onChange={() => setMode('understand')} /> Understand: what it means and teaches</label>
        <label><input type="radio" name="mode" checked={mode === 'layout'} onChange={() => setMode('layout')} /> Layout: what is drawn and where</label>
      </fieldset>

      {error && <p role="alert">{error}</p>}
      {!error && Object.keys(lectures).length === 0 && <p role="status">Loading the examples…</p>}

      {EXAMPLES.map((ex, k) => {
        const lec = lectures[nameFor(ex)]
        const idx = lec?.slides.findIndex((s) => s.page === ex.page) ?? -1
        const s = lec && idx >= 0 ? lec.slides[idx] : null
        if (!s) return null
        const d = { ...s.description, parts: s.description.parts.filter((p) => !/^No printed slide title/i.test(p)) }
        const items = (d.items || []).filter((i) => i.kind !== 'figure_label' && i.text.trim())
        const lecternText = items.length ? items.map((i) => i.text).join(' ') : [d.overview, ...d.parts, d.relationships].join(' ')
        const dots = lec.braille ? brailleFor(lec.braille.preview, idx) : ''
        const id = `ex-${k}`
        return (
          <section key={id} className="example" aria-labelledby={id}>
            <h2 id={id}>{k + 1}. {ex.kind}</h2>
            <img className="example-img" src={s.image} alt={`The original image for example ${k + 1}. Lectern’s explanation follows.`} />
            <div className="example-cols">
              <div className="example-typical">
                <h3>A usual one-line description</h3>
                <p>{ex.typical}</p>
                <p className="hint">{words(ex.typical)} words</p>
              </div>
              <div className="example-lectern">
                <h3>Lectern’s explanation</h3>
                {items.length ? items.map((i) => i.source === 'lectern'
                  ? <p key={i.id}><span className="lectern-tag">Enhanced by Lectern</span> {i.text}</p>
                  : <p key={i.id} className="from-page">{i.kind === 'equation' ? <code>{i.latex || i.text}</code> : i.text}</p>)
                  : <>
                    <p>{d.overview}</p>
                    {d.parts.length > 0 && <ul>{d.parts.map((p, i) => <li key={i}>{p}</li>)}</ul>}
                    {d.relationships && <p>{d.relationships}</p>}
                  </>}
                <p className="hint">{words(lecternText)} words
                  {s.check && ` · Checked: ${s.check.n_supported} of ${s.check.n_claims} facts confirmed against the image`}</p>
              </div>
            </div>

            {s.narration && (
              <details className="example-more">
                <summary>Narration: listen, or read the script</summary>
                <ListenPanel lecture={nameFor(ex)} slide={s} onSlide={() => {}} />
              </details>
            )}
            {dots && (
              <details className="example-more">
                <summary>Braille (Unified English Braille, grade 2)</summary>
                <pre className="braille-preview" aria-label={`Braille for example ${k + 1}, in Unicode braille cells`}>{dots}</pre>
              </details>
            )}
            <p><a href={`#/lecture/${encodeURIComponent(nameFor(ex))}/${ex.page}`}>Open this slide in Lectern</a></p>
          </section>
        )
      })}
    </article>
  )
}
