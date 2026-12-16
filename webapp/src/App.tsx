import { useEffect, useState } from 'react'
import { LectureView } from './components/LectureView'
import { Help } from './components/Help'
import { Library } from './components/Library'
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
    if (route.view !== 'lecture') document.title = route.view === 'help' ? 'Help · SPLASH Lecture Access' : 'SPLASH Lecture Access'
  }, [route])

  const nav = (h: string) => { location.hash = h }

  return (
    <div className={`app detail-${settings.detail}`}>
      <a className="skip" href="#main">Skip to content</a>
      <header className="top">
        <a className="brand" href="#/" aria-label="SPLASH Lecture Access, home">
          <span className="logo" aria-hidden="true">⠎</span> SPLASH <span className="brand-sub">Lecture Access</span>
        </a>
        <nav className="topnav" aria-label="Main">
          <ul>
            <li><a href="#/" aria-current={route.view === 'library' ? 'page' : undefined}>Lectures</a></li>
            <li><a href="#/help" aria-current={route.view === 'help' ? 'page' : undefined}>Help</a></li>
          </ul>
          <SettingsPanel settings={settings} onChange={setSettings} />
        </nav>
      </header>
      <main id="main" tabIndex={-1}>
        {route.view === 'library' && <Library onOpen={(n) => nav(`#/lecture/${encodeURIComponent(n)}`)} />}
        {route.view === 'help' && <Help />}
        {route.view === 'lecture' && (
          <LectureView key={route.name} name={route.name} page={route.page} mode={route.mode} settings={settings}
            onNavigate={(p, m) => nav(lectureHash(route.name, p, m))}
            onBack={() => nav('#/')} />
        )}
      </main>
      <footer className="foot">
        <p>COMP 8117 SPLASH prototype, University of Windsor. Descriptions are made by AI and can be wrong.
          Not yet tested with blind or low vision students.</p>
      </footer>
    </div>
  )
}
