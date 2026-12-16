// Typed client for prototype/server.py.

export interface MathItem { latex: string; spoken_context: string; mathml?: string | null }
export interface Table { caption: string; rows: string[][] }
export interface Description {
  has_visual: boolean
  overview: string
  parts: string[]
  relationships: string
  math: MathItem[]
  tables: Table[]
}
export interface Slide { page: number; title: string; text: string; description: Description; image: string }
export interface BrailleCheck { page: string; numbers: string; numbers_lost: string; words: string; words_lost: string }
export interface BrailleInfo { brf: string; preview: string; graphics: string[]; check: BrailleCheck[] }
export interface LectureSummary { name: string; title: string; slides: number; braille: boolean }
export interface Lecture { name: string; title: string; slides: Slide[]; braille: BrailleInfo | null }
export interface Turn { question: string; answer: string }

async function call<T>(url: string, init?: RequestInit): Promise<T> {
  let res: Response
  try {
    res = await fetch(url, init)
  } catch {
    throw new Error('The app server is not reachable. Is server.py running?')
  }
  const body = await res.json().catch(() => ({}))
  if (!res.ok) throw new Error(body.error || `Request failed (${res.status}).`)
  return body as T
}

const json = (body: unknown): RequestInit => ({
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(body),
})

export const api = {
  lectures: () => call<LectureSummary[]>('/api/lectures'),
  lecture: (name: string) => call<Lecture>(`/api/lectures/${encodeURIComponent(name)}`),
  ask: (name: string, page: number, question: string, history: Turn[]) =>
    call<{ answer: string; found_on_slide: boolean }>(
      `/api/lectures/${encodeURIComponent(name)}/ask`, json({ page, question, history })),
  braille: (name: string, width: number) =>
    call<BrailleInfo>(`/api/lectures/${encodeURIComponent(name)}/braille`, json({ width })),
  upload: (file: File) =>
    call<{ name: string }>(`/api/upload?filename=${encodeURIComponent(file.name)}`, {
      method: 'POST', headers: { 'Content-Type': 'application/pdf' }, body: file,
    }),
}
