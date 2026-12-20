import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import axe from 'axe-core'
import { afterEach, describe, expect, it, vi } from 'vitest'
import type { Slide } from './api'
import { lectureHash, parseHash } from './routes'
import { SlideView } from './components/SlideView'
import { Welcome, WELCOME_KEY } from './components/Welcome'
import { DEFAULTS } from './settings'

const slide: Slide = {
  page: 23,
  title: 'Distance Metric',
  text: '56 32',
  image: '/files/l/images/page-023.png',
  description: {
    has_visual: true,
    overview: 'Two grids are compared.',
    parts: ['Test image grid'],
    relationships: 'Each cell is subtracted.',
    math: [{ latex: 'a+b', spoken_context: 'A sum.', mathml: null }],
    tables: [{ caption: 'test image', rows: [['56', '32'], ['90', '23']] }],
  },
}

afterEach(() => vi.unstubAllGlobals())

describe('routing', () => {
  it('parses library, slide and braille routes', () => {
    expect(parseHash('')).toEqual({ view: 'library' })
    expect(parseHash('#/help')).toEqual({ view: 'help' })
    expect(parseHash('#/settings')).toEqual({ view: 'settings' })
    expect(parseHash('#/lecture/lec%201/23')).toEqual({ view: 'lecture', name: 'lec 1', page: 23, mode: 'explain' })
    expect(parseHash('#/lecture/x/23/listen')).toEqual({ view: 'lecture', name: 'x', page: 23, mode: 'listen' })
    expect(parseHash('#/lecture/x/braille')).toEqual({ view: 'lecture', name: 'x', page: null, mode: 'braille' })
    expect(parseHash('#/lecture/x')).toEqual({ view: 'lecture', name: 'x', page: null, mode: 'explain' })
  })

  it('builds hashes that parse back to the same route', () => {
    for (const [p, m] of [[23, 'explain'], [23, 'listen'], [null, 'braille']] as const) {
      const r = parseHash(lectureHash('lec 1', p, m))
      expect(r).toEqual({ view: 'lecture', name: 'lec 1', page: p, mode: m })
    }
  })
})

describe('SlideView', () => {
  it('shows all layers in full detail, with a real table', () => {
    render(<SlideView slide={slide} settings={DEFAULTS} focusOnShow={false} />)
    expect(screen.getByRole('heading', { level: 2, name: /Distance Metric/ })).toBeInTheDocument()
    expect(screen.getByRole('heading', { name: 'Parts' })).toBeInTheDocument()
    expect(screen.getByRole('heading', { name: 'How the parts relate' })).toBeInTheDocument()
    expect(screen.getByRole('table', { name: 'test image' })).toBeInTheDocument()
    expect(screen.getByRole('rowheader', { name: 'Row 1' })).toBeInTheDocument()
  })

  it('brief detail shows only the overview', () => {
    render(<SlideView slide={slide} settings={{ ...DEFAULTS, detail: 'brief' }} focusOnShow={false} />)
    expect(screen.getByText('Two grids are compared.')).toBeInTheDocument()
    expect(screen.queryByRole('heading', { name: 'Parts' })).toBeNull()
  })

  it('moves focus to the slide heading when navigated to', () => {
    render(<SlideView slide={slide} settings={DEFAULTS} focusOnShow />)
    expect(document.activeElement).toBe(screen.getByRole('heading', { level: 2 }))
  })

  it('has no axe violations (structure rules; colour is checked in the browser)', async () => {
    const { container } = render(<SlideView slide={slide} settings={DEFAULTS} focusOnShow={false} />)
    const r = await axe.run(container, { rules: { 'color-contrast': { enabled: false }, region: { enabled: false } } })
    expect(r.violations.map((v) => v.id)).toEqual([])
  })
})

describe('examples and onboarding', () => {
  it('welcome guide focuses its heading and remembers it was seen', async () => {
    localStorage.clear()
    const done = vi.fn(), go = vi.fn()
    render(<Welcome onDone={done} onTry={go} />)
    expect(document.activeElement).toBe(screen.getByRole('heading', { name: 'Welcome to Lectern' }))
    await userEvent.click(screen.getByRole('button', { name: 'Try the example lecture' }))
    expect(localStorage.getItem(WELCOME_KEY)).toBe('1')
    expect(go).toHaveBeenCalledWith('#/lecture/lecture2/23')
    expect(done).toHaveBeenCalled()
  })
})
