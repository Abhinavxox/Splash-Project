import type { Settings } from '../settings'

interface Props { settings: Settings; onChange: (s: Settings) => void }

export function SettingsPanel({ settings, onChange }: Props) {
  const set = <K extends keyof Settings>(k: K, v: Settings[K]) => onChange({ ...settings, [k]: v })
  return (
    <section className="settings">
      <h1>Reading settings</h1>
      <p className="lead">Changes apply right away and are saved in this browser.</p>
      <form onSubmit={(e) => e.preventDefault()}>
        <label>
          Detail level
          <select value={settings.detail} onChange={(e) => set('detail', e.target.value as Settings['detail'])}>
            <option value="full">Full (overview, parts, relationships, formulas, tables)</option>
            <option value="brief">Brief (overview only)</option>
          </select>
        </label>
        <label>
          Text size
          <select value={settings.size} onChange={(e) => set('size', Number(e.target.value))}>
            <option value={1}>Normal</option>
            <option value={1.25}>Large</option>
            <option value={1.6}>Extra large</option>
            <option value={2}>Huge</option>
          </select>
        </label>
        <label className="check">
          <input type="checkbox" checked={settings.contrast} onChange={(e) => set('contrast', e.target.checked)} />
          High contrast (yellow on black)
        </label>
        <label className="check">
          <input type="checkbox" checked={settings.slideText} onChange={(e) => set('slideText', e.target.checked)} />
          Include the slide's own text
        </label>
        <label className="check">
          <input type="checkbox" checked={settings.images} onChange={(e) => set('images', e.target.checked)} />
          Include the original slide image (for magnification)
        </label>
      </form>
    </section>
  )
}
