import { useEffect, useState } from 'react'

export interface Settings {
  detail: 'full' | 'brief'
  size: number
  contrast: boolean
  slideText: boolean
  images: boolean
}

export const DEFAULTS: Settings = { detail: 'full', size: 1, contrast: false, slideText: true, images: true }
const KEY = 'splash-app-settings'

export function loadSettings(): Settings {
  try {
    return { ...DEFAULTS, ...JSON.parse(localStorage.getItem(KEY) || '{}') }
  } catch {
    return DEFAULTS
  }
}

// Reading settings, saved in the browser (design-rationale ERQ10: remembered between visits).
export function useSettings() {
  const [settings, setSettings] = useState<Settings>(loadSettings)
  useEffect(() => {
    localStorage.setItem(KEY, JSON.stringify(settings))
    document.documentElement.style.fontSize = `${settings.size * 100}%`
    document.documentElement.dataset.contrast = settings.contrast ? 'high' : 'normal'
  }, [settings])
  return [settings, setSettings] as const
}
