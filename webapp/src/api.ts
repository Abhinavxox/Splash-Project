// Typed client for prototype/server.py.

export interface MathItem { latex: string; spoken_context: string; mathml?: string | null }
export interface Table { caption: string; rows: string[][] }
export interface PageItem { id: string; source: 'slide' | 'lectern'; kind: string; text: string; latex?: string; mathml?: string | null; rows?: string[][]; fixed_by_check?: boolean }
export interface Description {
  items?: PageItem[]
  has_visual: boolean
  overview: string
  parts: string[]
  relationships: string
  math: MathItem[]
  tables: Table[]
}
export interface Claim { id: string; text: string; type: string; verdict: 'supported' | 'wrong' | 'not_checkable'; evidence: string; source: string }
export interface CheckInfo {
  n_claims: number; n_supported: number; n_wrong: number; n_unsure: number
  needs_human_check: boolean; reasons: string[]; rounds_used: number; changed: boolean; claims: Claim[]
}
export interface NarrationLine { i: number; text: string; seconds: number; audio: string }
export interface Narration {
  page: number; voice: string; needs_human_check: boolean; audio_seconds: number; lines: NarrationLine[]
  check: { n_lines: number; n_supported: number; first_pass_wrong: number; rounds_used: number; dropped: { text: string; evidence: string }[] }
}
export interface ReviewRecord { status: 'pending' | 'approved'; edited: boolean; updated_at: string | null; note: string }
// check, narration and review are missing in old data: treat missing as "not done".
export interface Slide {
  page: number; title: string; text: string; description: Description; image: string
  check?: CheckInfo | null; narration?: Narration | null; narration_stale?: boolean
  review?: ReviewRecord; reasons?: string[]; needs_review?: boolean
}
export interface ReviewItem {
  lecture: string; lecture_title: string; page: number; title: string; overview: string
  reasons: string[]; needs_review: boolean; status: 'pending' | 'approved'; edited: boolean; checked: boolean
}
export type UploadKind = 'pdf' | 'paper' | 'youtube'
export interface Section { title: string; pages: number[] }
export interface Plan { name: string; kind: 'pdf' | 'paper'; pages: number; total_pages: number; sections: Section[]; source: 'ai' | 'fixed'; cost_per_page: number; narration_per_page: number; batch_size: number }
export interface Batch { pages: number[]; status: 'waiting' | 'running' | 'done' | 'failed'; error: string }
export interface JobState { status: 'running' | 'done' | 'partly' | 'failed' | 'stopped'; total: number; done: number; narrate: boolean; narrated: number; narrate_total: number; progress: number; current: string; batches: Batch[]; narration_failed: { page: number; error: string }[]; seconds: number }

export interface BrailleCheck { page: string; numbers: string; numbers_lost: string; words: string; words_lost: string }
export interface BrailleInfo { brf: string; preview: string; graphics: string[]; check: BrailleCheck[] }
export interface LectureSummary { name: string; title: string; slides: number; braille: boolean; kind?: string; checked?: number; narrated?: number; needs_review?: number }
export interface Chapter { title: string; pages: number[] }
export interface Lecture { name: string; title: string; slides: Slide[]; braille: BrailleInfo | null; source?: { kind: string; url?: string }; chapters?: Chapter[] }

// The hosted server asks for an access code before anything that spends AI money.
const CODE_KEY = 'lectern-access-code'
const accessCode = () => localStorage.getItem(CODE_KEY) ?? ''
function askCode(): boolean {
  const c = window.prompt('Enter the access code for this Lectern server')
  if (!c) return false
  localStorage.setItem(CODE_KEY, c.trim())
  return true
}

async function call<T>(url: string, init?: RequestInit, retried = false): Promise<T> {
  let res: Response
  const withCode: RequestInit | undefined = init && { ...init, headers: { ...(init.headers as Record<string, string>), 'X-Access-Code': accessCode() } }
  try {
    res = await fetch(url, withCode)
  } catch {
    throw new Error('The app server is not reachable. Is server.py running?')
  }
  if (res.status === 401 && !retried && askCode()) return call<T>(url, init, true)
  const body = await res.json().catch(() => ({}))
  if (!res.ok) throw new Error(body.error || `Request failed (${res.status}).`)
  return body as T
}

const json = (body: unknown): RequestInit => ({
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(body),
})

// The website copy on Vercel runs without poppler, liblouis, ffmpeg or a long-running server.
// /api/config says "demo" there: new files, new checks and new narration are off, and a
// reviewer's edits are kept in this browser only (localStorage), not on a server.
let modeCache: Promise<'full' | 'demo'> | null = null
export function appMode(): Promise<'full' | 'demo'> {
  modeCache ??= fetch('/api/config').then((r) => r.json()).then((b) => (b.mode === 'demo' ? 'demo' : 'full')).catch(() => 'full' as const)
  return modeCache
}
/** For tests: forget the remembered mode. */
export const resetAppMode = () => { modeCache = null }
export const DEMO_MESSAGE =
  'This is the demo website. It shows results made earlier on a laptop. Making new checks, narration, braille or lectures needs the laptop version of Lectern.'

const OVERLAY_KEY = 'lectern-demo-review'
type Overlay = Record<string, { status?: 'pending' | 'approved'; description?: Partial<Description> }>
const readOverlay = (): Overlay => {
  try { return JSON.parse(localStorage.getItem(OVERLAY_KEY) || '{}') } catch { return {} }
}
function overlaySlide(lecture: string, s: Slide): Slide {
  const o = readOverlay()[`${lecture}/${s.page}`]
  if (!o) return s
  const status = o.status ?? s.review?.status ?? 'pending'
  const review: ReviewRecord = { status, edited: !!o.description || !!s.review?.edited, updated_at: null, note: '' }
  return { ...s, description: { ...s.description, ...o.description }, review, needs_review: (s.reasons?.length ?? 0) > 0 && status !== 'approved' }
}

async function demoReview(lecture: string, page: number, status?: 'pending' | 'approved', description?: Partial<Description>) {
  const all = readOverlay()
  const key = `${lecture}/${page}`
  all[key] = { ...all[key], ...(status ? { status } : {}), ...(description ? { description: { ...all[key]?.description, ...description } } : {}) }
  localStorage.setItem(OVERLAY_KEY, JSON.stringify(all))
  const lec = await call<Lecture>(`/api/lectures/${encodeURIComponent(lecture)}`)
  return overlaySlide(lecture, lec.slides.find((x) => x.page === page)!)
}

const enc = encodeURIComponent

export const api = {
  lectures: () => call<LectureSummary[]>('/api/lectures'),
  lecture: async (name: string) => {
    const lec = await call<Lecture>(`/api/lectures/${enc(name)}`)
    return (await appMode()) === 'demo' ? { ...lec, slides: lec.slides.map((s) => overlaySlide(name, s)) } : lec
  },
  braille: (name: string, width: number) => call<BrailleInfo>(`/api/lectures/${enc(name)}/braille`, json({ width })),
  upload: (file: File, kind: 'pdf' | 'paper' = 'pdf') =>
    call<{ name: string }>(`/api/upload?filename=${enc(file.name)}&kind=${kind}`, {
      method: 'POST', headers: { 'Content-Type': 'application/pdf' }, body: file,
    }),
  // Sends the PDF and gets back the proposed chapters. onProgress: share of the file sent (0–1).
  plan: (file: File, kind: 'pdf' | 'paper', onProgress: (sent: number) => void, retried = false): Promise<Plan> =>
    new Promise<Plan>((resolve, reject) => {
      const x = new XMLHttpRequest()
      x.open('POST', `/api/plan?filename=${enc(file.name)}&kind=${kind}`)
      x.setRequestHeader('Content-Type', 'application/pdf')
      x.setRequestHeader('X-Access-Code', accessCode())
      x.upload.onprogress = (e) => { if (e.lengthComputable) onProgress(e.loaded / e.total) }
      x.upload.onload = () => onProgress(1)
      x.onerror = () => reject(new Error('The app server is not reachable. Is server.py running?'))
      x.onload = () => {
        let body: Plan & { error?: string } = {} as Plan
        try { body = JSON.parse(x.responseText) } catch { /* not JSON */ }
        if (x.status === 401 && !retried && askCode()) { api.plan(file, kind, onProgress, true).then(resolve, reject); return }
        if (x.status >= 200 && x.status < 300 && body.sections) resolve(body)
        else reject(new Error(body.error || `Request failed (${x.status}).`))
      }
      x.send(file)
    }),
  startJob: (name: string, pages: number[], narrate: boolean) =>
    call<JobState>(`/api/jobs/${enc(name)}`, json({ pages, narrate })),
  job: (name: string) => call<JobState>(`/api/jobs/${enc(name)}`),
  uploadUrl: (url: string) => call<{ name: string }>('/api/upload-url', json({ url })),
  // each returns the updated slide
  check: (name: string, page: number) => call<Slide>(`/api/lectures/${enc(name)}/check`, json({ page })),
  narrate: (name: string, page: number) => call<Slide>(`/api/lectures/${enc(name)}/narrate`, json({ page })),
  review: async (name: string, page: number, body: { status?: 'pending' | 'approved'; description?: Partial<Description> }) =>
    (await appMode()) === 'demo'
      ? demoReview(name, page, body.status, body.description)
      : call<Slide>(`/api/lectures/${enc(name)}/review`, json({ page, ...body })),
  reviewItems: async () => {
    const items = await call<ReviewItem[]>('/api/review')
    if ((await appMode()) !== 'demo') return items
    const o = readOverlay()
    return items.map((it) => {
      const st = o[`${it.lecture}/${it.page}`]
      const status = st?.status ?? it.status
      return { ...it, status, edited: it.edited || !!st?.description, overview: st?.description?.overview ?? it.overview,
        needs_review: it.reasons.length > 0 && status !== 'approved' }
    })
  },
}
