import { render, screen, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import axe from 'axe-core'
import { afterEach, describe, expect, it, vi } from 'vitest'
import type { Slide } from './api'
import { lectureHash, parseHash } from './routes'
import { AskPanel } from './components/AskPanel'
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

function mockFetch(reply: unknown, ok = true) {
  const f = vi.fn().mockResolvedValue({ ok, status: ok ? 200 : 400, json: () => Promise.resolve(reply) })
  vi.stubGlobal('fetch', f)
  return f
}

afterEach(() => vi.unstubAllGlobals())

describe('routing', () => {
  it('parses library, slide and braille routes', () => {
    expect(parseHash('')).toEqual({ view: 'library' })
    expect(parseHash('#/help')).toEqual({ view: 'help' })
    expect(parseHash('#/settings')).toEqual({ view: 'settings' })
    expect(parseHash('#/lecture/lec%201/23')).toEqual({ view: 'lecture', name: 'lec 1', page: 23, mode: 'explain' })
    expect(parseHash('#/lecture/x/23/ask')).toEqual({ view: 'lecture', name: 'x', page: 23, mode: 'ask' })
    expect(parseHash('#/lecture/x/braille')).toEqual({ view: 'lecture', name: 'x', page: null, mode: 'braille' })
    expect(parseHash('#/lecture/x')).toEqual({ view: 'lecture', name: 'x', page: null, mode: 'explain' })
  })

  it('builds hashes that parse back to the same route', () => {
    for (const [p, m] of [[23, 'explain'], [23, 'ask'], [null, 'braille']] as const) {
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

describe('AskPanel (R2)', () => {
  it('sends earlier turns as history and announces the answer', async () => {
    const f = mockFetch({ answer: 'It is 46.', found_on_slide: true })
    const user = userEvent.setup()
    render(<AskPanel lecture="l" page={23} />)
    await user.type(screen.getByLabelText('Your question about this slide'), 'Top left?{Enter}')
    await waitFor(() => expect(screen.getByText('It is 46.')).toBeInTheDocument())
    expect(screen.getByText('Answer: It is 46.')).toHaveAttribute('aria-live', 'polite')

    await user.type(screen.getByLabelText('Ask a follow-up question'), 'Why?{Enter}')
    await waitFor(() => expect(f).toHaveBeenCalledTimes(2))
    const body = JSON.parse(f.mock.calls[1][1].body)
    expect(body).toEqual({ page: 23, question: 'Why?', history: [{ question: 'Top left?', answer: 'It is 46.' }] })
    expect(screen.getByRole('list', { name: 'Conversation about slide 23' }).children).toHaveLength(2)
  })

  it('does not call the server for an empty question', async () => {
    const f = mockFetch({})
    render(<AskPanel lecture="l" page={23} />)
    await userEvent.click(screen.getByRole('button', { name: 'Ask' }))
    expect(screen.getByRole('alert')).toHaveTextContent('Please type a question first.')
    expect(f).not.toHaveBeenCalled()
  })

  it('shows server errors in plain words', async () => {
    mockFetch({ error: 'Slide 23 has not been processed.' }, false)
    render(<AskPanel lecture="l" page={23} />)
    await userEvent.type(screen.getByLabelText('Your question about this slide'), 'x{Enter}')
    await waitFor(() => expect(screen.getByRole('alert')).toHaveTextContent('Slide 23 has not been processed.'))
  })
})

describe('examples and onboarding', () => {
  it('a ready-made question is asked with one click', async () => {
    const f = mockFetch({ answer: 'It is 456.', found_on_slide: true })
    render(<AskPanel lecture="lecture2" page={23} />)
    await userEvent.click(screen.getByRole('button', { name: 'What is the L1 distance between the two images in the example?' }))
    await waitFor(() => expect(screen.getByText('It is 456.')).toBeInTheDocument())
    expect(JSON.parse(f.mock.calls[0][1].body).question).toBe('What is the L1 distance between the two images in the example?')
    expect(screen.queryByRole('heading', { name: 'Try a question' })).toBeNull()
  })

  it('other lectures get general example questions', () => {
    render(<AskPanel lecture="other" page={4} />)
    expect(screen.getByRole('button', { name: 'What is this slide about, in one sentence?' })).toBeInTheDocument()
  })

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
