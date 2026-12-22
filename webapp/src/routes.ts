// Hash routes:
//   #/                                library
//   #/help                            help
//   #/examples                        real output for six kinds of visual
//   #/lecture/<name>/<page>           explain one slide
//   #/lecture/<name>/<page>/listen    optional spoken narration of one slide
//   #/review                          SAS review: slides that need a person
//   #/review/<name>/<page>            review one slide
//   #/lecture/<name>/braille          braille for the lecture

export type Mode = 'explain' | 'listen' | 'braille'
export type Route =
  | { view: 'library' }
  | { view: 'help' }
  | { view: 'examples' }
  | { view: 'settings' }
  | { view: 'review'; name: string | null; page: number | null }
  | { view: 'lecture'; name: string; page: number | null; mode: Mode }

export function parseHash(hash: string): Route {
  if (hash === '#/help') return { view: 'help' }
  if (hash === '#/examples') return { view: 'examples' }
  if (hash === '#/settings') return { view: 'settings' }
  const r = hash.match(/^#\/review(?:\/([^/]+)\/(\d+))?$/)
  if (r) return { view: 'review', name: r[1] ? decodeURIComponent(r[1]) : null, page: r[2] ? Number(r[2]) : null }
  const m = hash.match(/^#\/lecture\/([^/]+)(?:\/(braille|\d+)(?:\/(listen))?)?$/)
  if (!m) return { view: 'library' }
  const name = decodeURIComponent(m[1])
  if (m[2] === 'braille') return { view: 'lecture', name, page: null, mode: 'braille' }
  return { view: 'lecture', name, page: m[2] ? Number(m[2]) : null, mode: (m[3] as Mode) || 'explain' }
}

export function lectureHash(name: string, page: number | null, mode: Mode): string {
  const n = encodeURIComponent(name)
  if (mode === 'braille') return `#/lecture/${n}/braille`
  return `#/lecture/${n}/${page ?? ''}${mode === 'listen' ? `/${mode}` : ''}`.replace(/\/$/, '')
}

export function reviewHash(name: string | null, page: number | null): string {
  return name && page ? `#/review/${encodeURIComponent(name)}/${page}` : '#/review'
}
