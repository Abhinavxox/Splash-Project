import { useEffect, useState } from 'react'
import { LectureView } from './components/LectureView'
import { Library } from './components/Library'
import { SettingsPanel } from './components/SettingsPanel'
import { parseHash, type Route } from './routes'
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
    if (route.view === 'library') document.title = 'SPLASH Lecture Access'
  }, [route])

  const nav = (h: string) => { location.hash = h }

  return (
    <div className={`app detail-${settings.detail}`}>
      <a className="skip" href="#main">Skip to content</a>
      <header className="top">
        <a className="brand" href="#/" aria-label="SPLASH Lecture Access, home">
          <span className="logo" aria-hidden="true">⠎</span> SPLASH <span className="brand-sub">Lecture Access</span>
        </a>
        <SettingsPanel settings={settings} onChange={setSettings} />
      </header>
      <main id="main" tabIndex={-1}>
        {route.view === 'library'
          ? <Library onOpen={(n) => nav(`#/lecture/${encodeURIComponent(n)}`)} />
          : <LectureView key={route.name} name={route.name} page={route.page} settings={settings}
              onNavigate={(p) => nav(`#/lecture/${encodeURIComponent(route.name)}/${p}`)}
              onBack={() => nav('#/')} />}
      </main>
      <footer className="foot">
        <p>COMP 8117 SPLASH prototype, University of Windsor. Descriptions are made by AI and can be wrong.
          Not yet tested with blind or low vision students.</p>
      </footer>
    </div>
  )
}
