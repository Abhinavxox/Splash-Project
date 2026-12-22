import { useEffect, useState } from 'react'
import { LectureView } from './components/LectureView'
import { Help } from './components/Help'
import { Examples } from './components/Examples'
import { Library } from './components/Library'
import { ReviewView } from './components/ReviewView'
import { SettingsPanel } from './components/SettingsPanel'
import { lectureHash, parseHash, type Route } from './routes'
import { useSettings } from './settings'

export default function App() {
  const [route, setRoute] = useState<Route>(() => parseHash(location.hash))
  const [settings, setSettings] = useSettings()

  useEffect(() => {
    const on = () => setRoute(parseHash(location.hash))
    window.addEventListener('hashchange', on)
    return () => window.removeEventListener('hashchange', on)
  }, [])

  useEffect(() => {
    const names = { library: 'Lectern', help: 'Help · Lectern', examples: 'Examples · Lectern', settings: 'Reading settings · Lectern', review: 'Review · Lectern' } as const
    if (route.view !== 'lecture') document.title = names[route.view]
  }, [route])

  const nav = (h: string) => { location.hash = h }

  return (
    <div className={`app detail-${settings.detail}`}>
      <a className="skip" href="#main">Skip to content</a>
      <header className="top">
        <a className="brand" href="#/" aria-label="Lectern, home">Lectern</a>
        <nav className="topnav" aria-label="Main">
          <ul>
            <li><a href="#/" aria-current={route.view === 'library' ? 'page' : undefined}>Lectures</a></li>
            <li><a href="#/examples" aria-current={route.view === 'examples' ? 'page' : undefined}>Examples</a></li>
            <li><a href="#/review" aria-current={route.view === 'review' ? 'page' : undefined}>Review</a></li>
            <li><a href="#/settings" aria-current={route.view === 'settings' ? 'page' : undefined}>Settings</a></li>
            <li><a href="#/help" aria-current={route.view === 'help' ? 'page' : undefined}>Help</a></li>
          </ul>
        </nav>
      </header>
      <main id="main" tabIndex={-1}>
        {route.view === 'library' && <Library onOpen={(n) => nav(`#/lecture/${encodeURIComponent(n)}`)} />}
        {route.view === 'help' && <Help />}
        {route.view === 'examples' && <Examples />}
        {route.view === 'review' && <ReviewView name={route.name} page={route.page} />}
        {route.view === 'settings' && <SettingsPanel settings={settings} onChange={setSettings} />}
        {route.view === 'lecture' && (
          <LectureView key={route.name} name={route.name} page={route.page} mode={route.mode} settings={settings}
            onNavigate={(p, m) => nav(lectureHash(route.name, p, m))}
            onBack={() => nav('#/')} />
        )}
      </main>
      <footer className="foot">
        <p>Lectern is a student prototype (COMP 8117, University of Windsor). Descriptions are made by AI and can be wrong.
          Not yet tested with blind or low vision students.</p>
      </footer>
    </div>
  )
}
