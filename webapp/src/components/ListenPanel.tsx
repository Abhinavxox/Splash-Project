import { useEffect, useRef, useState } from 'react'
import { api, appMode, DEMO_MESSAGE, type Slide } from '../api'
import { joinWavs, save } from '../downloads'

interface Props { lecture: string; slide: Slide; onSlide: (s: Slide) => void }

const SPEEDS = [0.75, 1, 1.25, 1.5, 2, 2.5, 3]

// R4: optional narration. It never starts by itself. Play, pause, speed 0.75x to 3x, and the whole
// transcript as plain text. There is no live region, so it does not talk over a screen reader.
export function ListenPanel({ lecture, slide, onSlide }: Props) {
  const n = slide.narration
  const audio = useRef<HTMLAudioElement>(null)
  const [current, setCurrent] = useState(0)
  const [playing, setPlaying] = useState(false)
  const [speed, setSpeed] = useState(1)
  const [busy, setBusy] = useState(false)
  const [msg, setMsg] = useState('')
  const lines = n?.lines ?? []

  // Load the clip of the current line; keep playing if the student was already listening.
  useEffect(() => {
    const a = audio.current
    if (!a || !lines[current]) return
    a.src = lines[current].audio
    a.playbackRate = speed
    if (playing) a.play().catch(() => setPlaying(false))
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [current, n])

  useEffect(() => { if (audio.current) audio.current.playbackRate = speed }, [speed])
  useEffect(() => () => audio.current?.pause(), [])

  function toggle() {
    const a = audio.current
    if (!a || !lines.length) return
    if (playing) { a.pause(); setPlaying(false); return }
    if (!a.src) a.src = lines[current].audio
    a.playbackRate = speed
    a.play().then(() => setPlaying(true)).catch(() => setMsg('The audio could not be played.'))
  }

  // The browser fires "pause" just before "ended"; that pause is ignored, so the next line plays on.
  function ended() {
    if (current < lines.length - 1) setCurrent(current + 1)
    else { setPlaying(false); setCurrent(0) }
  }

  function jump(i: number) {
    setCurrent(i)
    setPlaying(true)
  }

  const [saving, setSaving] = useState(false)
  async function download() {
    setSaving(true)
    try {
      save(await joinWavs(lines.map((l) => l.audio)), `${lecture}-slide-${slide.page}-narration.wav`)
      setMsg('Audio saved. It has every line of this slide, read by the Gemini voice.')
    } catch (e) {
      setMsg((e as Error).message)
    } finally {
      setSaving(false)
    }
  }

  async function make() {
    if ((await appMode()) === 'demo') { setMsg(DEMO_MESSAGE); return }
    setBusy(true)
    setMsg('Making the narration. This takes about a minute.')
    try {
      onSlide(await api.narrate(lecture, slide.page))
      setMsg('The narration is ready. Nothing plays until you press Play.')
    } catch (e) {
      setMsg((e as Error).message)
    } finally {
      setBusy(false)
    }
  }

  return (
    <article className="listen" aria-labelledby={`listen-h-${slide.page}`}>
      <h2 id={`listen-h-${slide.page}`} tabIndex={-1}>
        <span className="num">Slide {slide.page} · Listen</span> {slide.title}
      </h2>
      <p className="recap">Optional. A calm voice explains the slide step by step. It says only what the description says.
        Your screen reader stays the main way to read Lectern; nothing plays until you press Play.</p>

      {!n && (
        <section aria-labelledby={`nonar-${slide.page}`}>
          <h3 id={`nonar-${slide.page}`}>No narration for this slide yet</h3>
          {slide.narration_stale && <p>The description was edited after the narration was made, so the old narration is hidden.</p>}
          <p><button type="button" disabled={busy} onClick={make}>{busy ? 'Making…' : 'Make narration'}</button></p>
          <p className="hint">Every line is checked against the description before it is spoken. Making it costs about 2 cents per slide.</p>
        </section>
      )}

      {n && (
        <>
          <section aria-labelledby={`player-${slide.page}`} className="player">
            <h3 id={`player-${slide.page}`}>Player</h3>
            {/* no autoplay, no controls attribute: our own buttons are keyboard and screen reader friendly */}
            <audio ref={audio} preload="none" onEnded={ended} onPause={(e) => { if (!e.currentTarget.ended) setPlaying(false) }} onPlay={() => setPlaying(true)} />
            <div className="row">
              <button type="button" onClick={toggle}>{playing ? 'Pause narration' : 'Play narration'}</button>
              <button type="button" className="secondary-btn" disabled={current === 0} onClick={() => setCurrent(current - 1)}>Previous line</button>
              <button type="button" className="secondary-btn" disabled={current >= lines.length - 1} onClick={() => setCurrent(current + 1)}>Next line</button>
              <label htmlFor={`speed-${slide.page}`}>Speed</label>
              <select id={`speed-${slide.page}`} value={speed} onChange={(e) => setSpeed(Number(e.target.value))}>
                {SPEEDS.map((s) => <option key={s} value={s}>{s}x</option>)}
              </select>
            </div>
            <p className="row">
              <button type="button" className="secondary-btn" disabled={saving} onClick={download}>
                {saving ? 'Preparing audio…' : 'Download audio (WAV)'}
              </button>
            </p>
            <p className="hint">Line {current + 1} of {lines.length} · about {Math.round(n.audio_seconds / 60 * 10) / 10} minutes at normal speed.
              {' '}The voice is slow, so try 1.5x.</p>
          </section>

          <section aria-labelledby={`tr-${slide.page}`}>
            <h3 id={`tr-${slide.page}`}>Transcript</h3>
            <ol className="transcript">
              {lines.map((l, i) => (
                <li key={l.i} aria-current={i === current ? 'true' : undefined}>
                  <button type="button" className="link" onClick={() => jump(i)} aria-label={`Play from line ${i + 1}`}>▶</button>
                  {' '}{l.text}{i === current ? <span className="badge"> (current line)</span> : null}
                </li>
              ))}
            </ol>
          </section>

          <p className="hint" role="note">
            {n.needs_human_check
              ? `Needs a person to check: ${n.check.dropped.length} line(s) could not be confirmed against the description and were left out.`
              : `Checked: all ${n.check.n_supported} lines were compared with the description${n.check.first_pass_wrong ? `; ${n.check.first_pass_wrong} were rewritten first` : ''}.`}
          </p>
        </>
      )}
      <p className="status" role="status">{msg}</p>
    </article>
  )
}
