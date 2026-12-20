// Files a student or staff member can save: one audio file per slide, and all descriptions as text.
import type { Lecture, Slide } from './api'

export function save(blob: Blob, filename: string) {
  const a = document.createElement('a')
  a.href = URL.createObjectURL(blob)
  a.download = filename
  document.body.appendChild(a)
  a.click()
  a.remove()
  setTimeout(() => URL.revokeObjectURL(a.href), 1000)
}

// Find a RIFF chunk by id; returns [offset of data, length].
function chunk(v: DataView, id: string): [number, number] {
  let o = 12
  while (o + 8 <= v.byteLength) {
    const name = String.fromCharCode(v.getUint8(o), v.getUint8(o + 1), v.getUint8(o + 2), v.getUint8(o + 3))
    const len = v.getUint32(o + 4, true)
    if (name === id) return [o + 8, len]
    o += 8 + len + (len % 2)
  }
  throw new Error(`Audio clip has no ${id} section.`)
}

// The narration is saved as one WAV clip per line, all in the same format.
// Join them into one WAV with a short pause between lines.
export async function joinWavs(urls: string[], pauseSeconds = 0.4): Promise<Blob> {
  const bufs = await Promise.all(urls.map(async (u) => {
    const r = await fetch(u)
    if (!r.ok) throw new Error('An audio clip could not be loaded.')
    return r.arrayBuffer()
  }))
  const first = new DataView(bufs[0])
  const [fmtAt, fmtLen] = chunk(first, 'fmt ')
  const fmt = new Uint8Array(bufs[0], fmtAt, fmtLen)
  const byteRate = first.getUint32(fmtAt + 8, true)
  const align = first.getUint16(fmtAt + 12, true)
  const pause: Uint8Array<ArrayBuffer> = new Uint8Array(Math.round(byteRate * pauseSeconds / align) * align)
  const parts: Uint8Array<ArrayBuffer>[] = []
  bufs.forEach((b, i) => {
    const [at, len] = chunk(new DataView(b), 'data')
    parts.push(new Uint8Array(b, at, Math.min(len, b.byteLength - at)))
    if (i < bufs.length - 1) parts.push(pause)
  })
  const dataLen = parts.reduce((n, p) => n + p.length, 0)
  const head = new ArrayBuffer(12 + 8 + fmtLen + 8)
  const h = new DataView(head)
  const put = (o: number, s: string) => [...s].forEach((c, i) => h.setUint8(o + i, c.charCodeAt(0)))
  put(0, 'RIFF'); h.setUint32(4, head.byteLength - 8 + dataLen, true); put(8, 'WAVE')
  put(12, 'fmt '); h.setUint32(16, fmtLen, true); new Uint8Array(head, 20, fmtLen).set(fmt)
  put(20 + fmtLen, 'data'); h.setUint32(24 + fmtLen, dataLen, true)
  return new Blob([head, ...parts], { type: 'audio/wav' })
}

export function slideText(s: Slide): string {
  const d = s.description
  const out = [`Slide ${s.page}: ${s.title}`, '']
  if (!d?.overview?.trim()) { out.push('Nothing to explain here: no diagram, chart or formula.'); if (s.text.trim()) out.push('', s.text.trim()); return out.join('\n') }
  if (d.overview) out.push('Overview', d.overview, '')
  if (d.parts?.length) out.push('Parts', ...d.parts.map((p) => `- ${p}`), '')
  if (d.relationships) out.push('How they relate', d.relationships, '')
  if (d.math?.length) out.push('Math', ...d.math.map((m) => `- ${m.spoken_context} (${m.latex})`), '')
  for (const t of d.tables ?? []) out.push(`Table: ${t.caption}`, ...t.rows.map((r) => r.join(' | ')), '')
  if (s.check) out.push(s.check.needs_human_check
    ? `Check: needs a person (${s.check.n_supported} of ${s.check.n_claims} claims confirmed).`
    : `Check: all ${s.check.n_claims} claims confirmed against the slide.`)
  return out.join('\n').trim()
}

export function lectureText(l: Lecture): string {
  return [
    l.title,
    'Descriptions made by Lectern. Each was checked against its slide; read the check line under each slide.',
    '',
    ...l.slides.map((s) => slideText(s) + '\n\n' + '-'.repeat(40) + '\n'),
  ].join('\n')
}
