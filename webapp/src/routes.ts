// Hash routes:
//   #/                                library
//   #/help                            help
//   #/lecture/<name>/<page>           explain one slide
//   #/lecture/<name>/<page>/ask       ask about one slide
//   #/lecture/<name>/braille          braille for the lecture

export type Mode = 'explain' | 'ask' | 'braille'
export type Route =
  | { view: 'library' }
  | { view: 'help' }
  | { view: 'settings' }
  | { view: 'lecture'; name: string; page: number | null; mode: Mode }

export function parseHash(hash: string): Route {
  if (hash === '#/help') return { view: 'help' }
  if (hash === '#/settings') return { view: 'settings' }
  const m = hash.match(/^#\/lecture\/([^/]+)(?:\/(braille|\d+)(?:\/(ask))?)?$/)
  if (!m) return { view: 'library' }
  const name = decodeURIComponent(m[1])
  if (m[2] === 'braille') return { view: 'lecture', name, page: null, mode: 'braille' }
  return { view: 'lecture', name, page: m[2] ? Number(m[2]) : null, mode: m[3] ? 'ask' : 'explain' }
}

export function lectureHash(name: string, page: number | null, mode: Mode): string {
  const n = encodeURIComponent(name)
  if (mode === 'braille') return `#/lecture/${n}/braille`
  return `#/lecture/${n}/${page ?? ''}${mode === 'ask' ? '/ask' : ''}`.replace(/\/$/, '')
}
