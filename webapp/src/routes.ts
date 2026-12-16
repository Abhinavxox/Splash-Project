// Hash routes: #/ (library), #/lecture/<name>/<page|braille>

export type Route = { view: 'library' } | { view: 'lecture'; name: string; page: number | 'braille' | null }

export function parseHash(hash: string): Route {
  const m = hash.match(/^#\/lecture\/([^/]+)(?:\/(braille|\d+))?$/)
  if (!m) return { view: 'library' }
  const page = m[2] === 'braille' ? 'braille' : m[2] ? Number(m[2]) : null
  return { view: 'lecture', name: decodeURIComponent(m[1]), page }
}
