import { useEffect, useRef } from 'react'
import type { PageItem, Slide } from '../api'
import { CheckBadge } from './CheckBadge'
import type { Settings } from '../settings'

interface Props { slide: Slide; settings: Settings; focusOnShow: boolean; lecture?: string; onSlide?: (s: Slide) => void }

export function SlideView({ slide, settings, focusOnShow, lecture = '', onSlide }: Props) {
  const heading = useRef<HTMLHeadingElement>(null)
  const d = slide.description
  const full = settings.detail === 'full'

  // Move focus to the slide heading when the student picks another slide,
  // so the screen reader starts reading the new slide.
  useEffect(() => {
    if (focusOnShow) heading.current?.focus()
  }, [slide.page, focusOnShow])

  return (
    <article className="slide" aria-labelledby={`slide-${slide.page}`}>
      <h2 id={`slide-${slide.page}`} tabIndex={-1} ref={heading}>
        <span className="num">Slide {slide.page}</span> {slide.title}
      </h2>

      {lecture && <CheckBadge lecture={lecture} slide={slide} onSlide={onSlide} />}

      {d.items && d.items.length > 0 ? <PageItems page={slide.page} items={d.items} full={full} /> : <>
      <section aria-labelledby={`ov-${slide.page}`} className="card">
        <h3 id={`ov-${slide.page}`}>Overview</h3>
        {d.overview.trim()
          ? <p>{d.overview}</p>
          : <p>Nothing to explain here: this {slide.title.startsWith('At ') ? 'frame shows no diagram, chart or formula' : 'page has no diagram, chart or formula'}.
              {settings.slideText && slide.text.trim() && ' Its words are below.'}</p>}
      </section>

      {full && d.has_visual && d.parts.length > 0 && (
        <section aria-labelledby={`pa-${slide.page}`} className="card">
          <h3 id={`pa-${slide.page}`}>Parts</h3>
          <ul>{d.parts.map((p, i) => <li key={i}>{p}</li>)}</ul>
        </section>
      )}

      {full && d.relationships && (
        <section aria-labelledby={`re-${slide.page}`} className="card">
          <h3 id={`re-${slide.page}`}>How the parts relate</h3>
          <p>{d.relationships}</p>
        </section>
      )}

      {full && d.math.length > 0 && (
        <section aria-labelledby={`ma-${slide.page}`} className="card">
          <h3 id={`ma-${slide.page}`}>Formulas</h3>
          {d.math.map((m, i) => (
            <div key={i} className="formula">
              <p>{m.spoken_context}</p>
              {m.mathml
                ? <div className="mathml" dangerouslySetInnerHTML={{ __html: m.mathml }} />
                : <p><code>{m.latex}</code></p>}
              <details><summary>LaTeX source</summary><pre><code>{m.latex}</code></pre></details>
            </div>
          ))}
        </section>
      )}

      {full && d.tables.length > 0 && (
        <section aria-labelledby={`ta-${slide.page}`} className="card">
          <h3 id={`ta-${slide.page}`}>Tables</h3>
          {d.tables.map((t, i) => {
            const width = Math.max(...t.rows.map((r) => r.length))
            return (
              <div className="table-wrap" key={i}>
                <table>
                  <caption>{t.caption}</caption>
                  <thead>
                    <tr><td />{Array.from({ length: width }, (_, c) => <th scope="col" key={c}>Column {c + 1}</th>)}</tr>
                  </thead>
                  <tbody>
                    {t.rows.map((row, r) => (
                      <tr key={r}><th scope="row">Row {r + 1}</th>{row.map((v, c) => <td key={c}>{v}</td>)}</tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )
          })}
        </section>
      )}

      </>}

      {settings.slideText && slide.text && (
        <details className="card plain">
          <summary>Slide's own text</summary>
          <pre className="slide-text">{slide.text}</pre>
        </details>
      )}

      {settings.images && (
        <details className="card plain">
          <summary>Original slide image</summary>
          <a href={slide.image} target="_blank" rel="noreferrer">
            <img src={slide.image} alt={`Original image of slide ${slide.page}. The description above gives its content.`} />
          </a>
        </details>
      )}
    </article>
  )
}

// Week 12 structured pipeline: the page in reading order. Printed text is shown as it is; whatever Lectern wrote
// (explanations of visuals) is grouped and starts with the words "Enhanced by Lectern", so the student always
// knows which words came from the page and which came from us.
function PageItems({ page, items, full }: { page: number; items: PageItem[]; full: boolean }) {
  const groups: { source: 'slide' | 'lectern'; items: PageItem[] }[] = []
  for (const it of items) {
    if (!it.text.trim() || it.kind === 'figure_label') continue
    const last = groups[groups.length - 1]
    if (last && last.source === it.source && it.source === 'lectern') last.items.push(it)
    else groups.push({ source: it.source, items: [it] })
  }
  return (
    <section aria-labelledby={`pg-${page}`} className="card page-items">
      <h3 id={`pg-${page}`}>The page, in reading order</h3>
      {groups.map((g, k) => g.source === 'slide'
        ? g.items.map((it) => it.kind === 'equation'
          ? (it.mathml
            ? <div key={it.id} className="mathml item-eq" dangerouslySetInnerHTML={{ __html: it.mathml }} />
            : <p key={it.id} className="item-eq"><code>{it.latex || it.text}</code></p>)
          : it.kind === 'title' ? <p key={it.id} className="item-title"><strong>{it.text}</strong></p>
          : <p key={it.id}>{it.text}</p>)
        : (
          <div key={`g${k}`} className="lectern-block">
            <p className="lectern-label">Enhanced by Lectern</p>
            {(full ? g.items : g.items.slice(0, 1)).map((it) => <p key={it.id}>{it.text}</p>)}
          </div>
        ))}
    </section>
  )
}
