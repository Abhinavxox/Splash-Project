import { fireEvent, render, screen, waitFor, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import axe from 'axe-core'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { resetAppMode } from './api'
import type { CheckInfo, Narration, ReviewItem, Slide } from './api'
import { CheckBadge } from './components/CheckBadge'
import { Library } from './components/Library'
import { ListenPanel } from './components/ListenPanel'
import { ReviewView } from './components/ReviewView'
import { SlideView } from './components/SlideView'
import { lectureHash, parseHash, reviewHash } from './routes'
import { DEFAULTS } from './settings'

const claims = (n: number, wrong = 0): CheckInfo['claims'] =>
  Array.from({ length: n }, (_, i) => ({
    id: `c${i + 1}`, text: `Claim ${i + 1}`, type: 'label', source: 'slide',
    verdict: i < wrong ? 'wrong' : 'supported', evidence: `Evidence ${i + 1}`,
  }))

const base: Slide = {
  page: 23, title: 'Distance Metric', text: '56', image: '/files/l/images/page-023.png',
  description: { has_visual: true, overview: 'Two grids are compared.', parts: ['Test grid'], relationships: 'Subtract.', math: [], tables: [] },
}
const okCheck: CheckInfo = { n_claims: 3, n_supported: 3, n_wrong: 0, n_unsure: 0, needs_human_check: false, reasons: [], rounds_used: 0, changed: false, claims: claims(3) }
const badCheck: CheckInfo = { n_claims: 3, n_supported: 2, n_wrong: 1, n_unsure: 0, needs_human_check: true, reasons: ['1 claim(s) the check could not confirm from the slide'], rounds_used: 2, changed: false, claims: claims(3, 1) }
const narration: Narration = {
  page: 23, voice: 'Sulafat', needs_human_check: false, audio_seconds: 6,
  check: { n_lines: 2, n_supported: 2, first_pass_wrong: 0, rounds_used: 0, dropped: [] },
  lines: [{ i: 0, text: 'First line.', seconds: 3, audio: '/files/l/narration/a.wav' }, { i: 1, text: 'Second line.', seconds: 3, audio: '/files/l/narration/b.wav' }],
}

function mockFetch(routes: Record<string, unknown>) {
  const f = vi.fn((url: string, init?: RequestInit) => {
    const key = Object.keys(routes).find((k) => url.startsWith(k))
    return Promise.resolve({ ok: !!key, status: key ? 200 : 404, json: () => Promise.resolve(key ? routes[key] : { error: 'nope' }), init })
  })
  vi.stubGlobal('fetch', f)
  return f
}
const axeOk = async (el: HTMLElement) =>
  (await axe.run(el, { rules: { 'color-contrast': { enabled: false }, region: { enabled: false } } })).violations.map((v) => v.id)

beforeEach(() => { localStorage.clear(); resetAppMode() })
afterEach(() => vi.unstubAllGlobals())

describe('routes', () => {
  it('listen and review routes round-trip', () => {
    expect(parseHash('#/lecture/x/23/listen')).toEqual({ view: 'lecture', name: 'x', page: 23, mode: 'listen' })
    expect(parseHash(lectureHash('lec 1', 23, 'listen'))).toEqual({ view: 'lecture', name: 'lec 1', page: 23, mode: 'listen' })
    expect(parseHash('#/review')).toEqual({ view: 'review', name: null, page: null })
    expect(parseHash(reviewHash('a b', 4))).toEqual({ view: 'review', name: 'a b', page: 4 })
  })
})

describe('accuracy badge (N1)', () => {
  it('says how many claims were checked when all are supported', () => {
    render(<CheckBadge lecture="l" slide={{ ...base, check: okCheck }} />)
    expect(screen.getByText('Checked: 3 claims, all supported.')).toBeInTheDocument()
  })

  it('does not claim a check when there was nothing to check', () => {
    render(<CheckBadge lecture="l" slide={{ ...base, check: { ...okCheck, n_claims: 0, n_supported: 0, claims: [] } }} />)
    expect(screen.getByText(/Nothing to check/)).toBeInTheDocument()
  })

  it('says a person must check when a claim was not confirmed', () => {
    render(<CheckBadge lecture="l" slide={{ ...base, check: badCheck }} />)
    expect(screen.getByText('Needs a person to check.')).toBeInTheDocument()
    expect(screen.getByText(/could not confirm from the slide/)).toBeInTheDocument()
  })

  it('shows approval by a person once approved', () => {
    render(<CheckBadge lecture="l" slide={{ ...base, check: badCheck, review: { status: 'approved', edited: true, updated_at: null, note: '' } }} />)
    expect(screen.getByText(/A person reviewed this description and approved it/)).toBeInTheDocument()
    expect(screen.queryByText('Needs a person to check.')).toBeNull()
  })

  it('the report is on demand and lists every claim with a word, not only a colour', async () => {
    render(<CheckBadge lecture="l" slide={{ ...base, check: badCheck }} />)
    const details = screen.getByText('Show the check report').closest('details')!
    expect(details.open).toBe(false)
    await userEvent.click(screen.getByText('Show the check report'))
    const list = screen.getByRole('list', { name: 'Claims checked on slide 23' })
    expect(within(list).getAllByRole('listitem')).toHaveLength(3)
    expect(within(list).getByText('Wrong.')).toBeInTheDocument()
  })

  it('offers a check when none was made, and asks the server for it', async () => {
    const f = mockFetch({ '/api/config': { mode: 'full' }, '/api/lectures/l/check': { ...base, check: okCheck } })
    const onSlide = vi.fn()
    render(<CheckBadge lecture="l" slide={base} onSlide={onSlide} />)
    expect(screen.getByText('Not checked yet.')).toBeInTheDocument()
    await userEvent.click(screen.getByRole('button', { name: 'Check this slide' }))
    await waitFor(() => expect(onSlide).toHaveBeenCalled())
    expect(f.mock.calls.some(([u]) => u === '/api/lectures/l/check')).toBe(true)
  })

  it('in the demo it explains instead of calling the server', async () => {
    const f = mockFetch({ '/api/config': { mode: 'demo' } })
    render(<CheckBadge lecture="l" slide={base} />)
    await userEvent.click(screen.getByRole('button', { name: 'Check this slide' }))
    await waitFor(() => expect(screen.getByRole('status')).toHaveTextContent('demo website'))
    expect(f.mock.calls.every(([u]) => u === '/api/config')).toBe(true)
  })

  it('SlideView shows the badge and has no axe violations', async () => {
    const { container } = render(<SlideView slide={{ ...base, check: okCheck }} settings={DEFAULTS} focusOnShow={false} lecture="l" />)
    expect(screen.getByText('Checked: 3 claims, all supported.')).toBeInTheDocument()
    expect(await axeOk(container)).toEqual([])
  })
})

describe('Listen (R4)', () => {
  let play: ReturnType<typeof vi.fn>, pause: ReturnType<typeof vi.fn>
  beforeEach(() => {
    play = vi.fn().mockResolvedValue(undefined)
    pause = vi.fn()
    HTMLMediaElement.prototype.play = play as never
    HTMLMediaElement.prototype.pause = pause as never
  })

  it('never autoplays and has no autoplay attribute', () => {
    const { container } = render(<ListenPanel lecture="l" slide={{ ...base, narration }} onSlide={() => {}} />)
    expect(play).not.toHaveBeenCalled()
    expect(container.querySelector('audio')!.autoplay).toBe(false)
  })

  it('plays and pauses on request', async () => {
    render(<ListenPanel lecture="l" slide={{ ...base, narration }} onSlide={() => {}} />)
    await userEvent.click(screen.getByRole('button', { name: 'Play narration' }))
    expect(play).toHaveBeenCalledTimes(1)
    await waitFor(() => expect(screen.getByRole('button', { name: 'Pause narration' })).toBeInTheDocument())
    await userEvent.click(screen.getByRole('button', { name: 'Pause narration' }))
    expect(pause).toHaveBeenCalled()
  })

  it('goes on to the next line by itself when a line ends', async () => {
    const { container } = render(<ListenPanel lecture="l" slide={{ ...base, narration }} onSlide={() => {}} />)
    await userEvent.click(screen.getByRole('button', { name: 'Play narration' }))
    const a = container.querySelector('audio')!
    Object.defineProperty(a, 'ended', { value: true, configurable: true })
    fireEvent.pause(a)
    fireEvent.ended(a)
    Object.defineProperty(a, 'ended', { value: false, configurable: true })
    await waitFor(() => expect(play).toHaveBeenCalledTimes(2))
    expect(screen.getByText(/Line 2 of/)).toBeInTheDocument()
    expect(screen.getByRole('button', { name: 'Pause narration' })).toBeInTheDocument()
  })

  it('speed runs from 0.75x to 3x and is applied to the audio', async () => {
    const { container } = render(<ListenPanel lecture="l" slide={{ ...base, narration }} onSlide={() => {}} />)
    const select = screen.getByLabelText('Speed') as HTMLSelectElement
    const values = Array.from(select.options).map((o) => Number(o.value))
    expect([values[0], values[values.length - 1]]).toEqual([0.75, 3])
    await userEvent.selectOptions(select, '2')
    expect(container.querySelector('audio')!.playbackRate).toBe(2)
  })

  it('shows the whole transcript as text and marks the current line', async () => {
    render(<ListenPanel lecture="l" slide={{ ...base, narration }} onSlide={() => {}} />)
    const items = screen.getAllByRole('listitem')
    expect(items).toHaveLength(2)
    expect(items[0]).toHaveAttribute('aria-current', 'true')
    expect(items[0]).toHaveTextContent('First line.')
    await userEvent.click(screen.getByRole('button', { name: 'Next line' }))
    expect(items[1]).toHaveAttribute('aria-current', 'true')
  })

  it('has no live region that could talk over a screen reader while playing', () => {
    const { container } = render(<ListenPanel lecture="l" slide={{ ...base, narration }} onSlide={() => {}} />)
    expect(container.querySelector('.transcript [aria-live]')).toBeNull()
  })

  it('without narration offers to make it; in the demo it explains', async () => {
    mockFetch({ '/api/config': { mode: 'demo' } })
    render(<ListenPanel lecture="l" slide={base} onSlide={() => {}} />)
    expect(screen.getByRole('heading', { name: 'No narration for this slide yet' })).toBeInTheDocument()
    await userEvent.click(screen.getByRole('button', { name: 'Make narration' }))
    await waitFor(() => expect(screen.getByRole('status')).toHaveTextContent('demo website'))
  })

  it('says when lines were left out, and has no axe violations', async () => {
    const n = { ...narration, needs_human_check: true, check: { ...narration.check, dropped: [{ text: 'x', evidence: 'y' }] } }
    const { container } = render(<ListenPanel lecture="l" slide={{ ...base, narration: n }} onSlide={() => {}} />)
    expect(screen.getByText(/Needs a person to check: 1 line/)).toBeInTheDocument()
    expect(await axeOk(container)).toEqual([])
  })
})

describe('SAS review view (PD-1)', () => {
  const items: ReviewItem[] = [
    { lecture: 'l', lecture_title: 'Lec', page: 4, title: 'Flagged', overview: 'o', reasons: ['1 claim(s) the check could not confirm from the slide'], needs_review: true, status: 'pending', edited: false, checked: true },
    { lecture: 'l', lecture_title: 'Lec', page: 5, title: 'Fine', overview: 'o', reasons: [], needs_review: false, status: 'pending', edited: false, checked: true },
  ]

  it('lists only slides that need a person, and all slides on request', async () => {
    mockFetch({ '/api/config': { mode: 'full' }, '/api/review': items })
    render(<ReviewView name={null} page={null} />)
    await waitFor(() => expect(screen.getByText(/Lec, slide 4: Flagged/)).toBeInTheDocument())
    expect(screen.queryByText(/slide 5/)).toBeNull()
    await userEvent.click(screen.getByRole('checkbox'))
    expect(screen.getByText(/slide 5: Fine/)).toBeInTheDocument()
  })

  it('says so when nothing needs a person', async () => {
    mockFetch({ '/api/config': { mode: 'full' }, '/api/review': [items[1]] })
    render(<ReviewView name={null} page={null} />)
    await waitFor(() => expect(screen.getByText(/Nothing needs a person right now/)).toBeInTheDocument())
  })

  it('edits the description and approves it', async () => {
    const slide: Slide = { ...base, page: 4, check: badCheck, reasons: badCheck.reasons, needs_review: true, review: { status: 'pending', edited: false, updated_at: null, note: '' } }
    const lecture = { name: 'l', title: 'Lec', slides: [slide], braille: null }
    const approved = { ...slide, needs_review: false, review: { status: 'approved', edited: true, updated_at: 'now', note: '' } }
    const f = mockFetch({ '/api/config': { mode: 'full' }, '/api/review': items, '/api/lectures/l/review': approved, '/api/lectures/l': lecture })
    render(<ReviewView name="l" page={4} />)
    const ov = await screen.findByLabelText('Overview')
    expect(document.activeElement).toBe(screen.getByRole('heading', { name: /Review slide 4 of Lec/ }))
    await userEvent.clear(ov)
    await userEvent.type(ov, 'A corrected overview.')
    await userEvent.click(screen.getByRole('button', { name: 'Save and approve' }))
    await waitFor(() => expect(screen.getByRole('status')).toHaveTextContent('Saved and approved.'))
    const call = f.mock.calls.find(([u]) => u === '/api/lectures/l/review')!
    const body = JSON.parse((call[1] as RequestInit).body as string)
    expect(body.status).toBe('approved')
    expect(body.page).toBe(4)
    expect(body.description.overview).toBe('A corrected overview.')
    expect(body.description.parts).toEqual(['Test grid'])
  })

  it('in the demo, edits stay in this browser', async () => {
    const slide: Slide = { ...base, page: 4, reasons: ['x'], needs_review: true, review: { status: 'pending', edited: false, updated_at: null, note: '' } }
    const f = mockFetch({ '/api/config': { mode: 'demo' }, '/api/review': items, '/api/lectures/l': { name: 'l', title: 'Lec', slides: [slide], braille: null } })
    render(<ReviewView name="l" page={4} />)
    await screen.findByLabelText('Overview')
    await userEvent.click(screen.getByRole('button', { name: 'Save and approve' }))
    await waitFor(() => expect(screen.getByRole('status')).toHaveTextContent('Saved and approved.'))
    expect(f.mock.calls.some(([u]) => String(u).endsWith('/l/review'))).toBe(false)
    expect(JSON.parse(localStorage.getItem('lectern-demo-review')!)['l/4'].status).toBe('approved')
  })

  it('has no axe violations', async () => {
    mockFetch({ '/api/config': { mode: 'full' }, '/api/review': items })
    const { container } = render(<ReviewView name={null} page={null} />)
    await screen.findByText(/Flagged/)
    expect(await axeOk(container)).toEqual([])
  })
})

describe('Upload page', () => {
  it('accepts a PDF, a research paper or a YouTube address', async () => {
    mockFetch({ '/api/config': { mode: 'full' }, '/api/lectures': [] })
    render(<Library onOpen={() => {}} />)
    expect(await screen.findByLabelText('PDF file')).toBeInTheDocument()
    expect(screen.getByRole('radio', { name: 'Lecture slides (PDF)' })).toBeChecked()
    await userEvent.click(screen.getByRole('radio', { name: 'Research paper (PDF)' }))
    expect(screen.getByLabelText('PDF file')).toBeInTheDocument()
    expect(screen.getByText(/Only pages with figures, tables or equations/)).toBeInTheDocument()
    await userEvent.click(screen.getByRole('radio', { name: 'YouTube video' }))
    expect(screen.getByLabelText('YouTube address')).toBeInTheDocument()
  })

  it('sends a YouTube address to the server and opens the result', async () => {
    const onOpen = vi.fn()
    const f = mockFetch({ '/api/config': { mode: 'full' }, '/api/lectures': [], '/api/upload-url': { name: 'youtube-abc' } })
    render(<Library onOpen={onOpen} />)
    await userEvent.click(await screen.findByRole('radio', { name: 'YouTube video' }))
    await userEvent.type(screen.getByLabelText('YouTube address'), 'https://youtu.be/abcdefg')
    await userEvent.click(screen.getByRole('button', { name: 'Make accessible' }))
    await waitFor(() => expect(onOpen).toHaveBeenCalledWith('youtube-abc'))
    const call = f.mock.calls.find(([u]) => u === '/api/upload-url')!
    expect(JSON.parse((call[1] as RequestInit).body as string)).toEqual({ url: 'https://youtu.be/abcdefg' })
  })

  it('asks for the missing input in plain words', async () => {
    mockFetch({ '/api/config': { mode: 'full' }, '/api/lectures': [] })
    render(<Library onOpen={() => {}} />)
    await userEvent.click(await screen.findByRole('radio', { name: 'YouTube video' }))
    await userEvent.click(screen.getByRole('button', { name: 'Make accessible' }))
    expect(screen.getByRole('alert')).toHaveTextContent('Please paste a YouTube address first.')
  })
})
