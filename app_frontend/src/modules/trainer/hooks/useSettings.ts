import { useState } from 'react'

const STORAGE_KEY = 'ltt-settings'
const DEFAULTS = { keyboard: true, hints: true, stats: true }

export type Settings = typeof DEFAULTS

function readSettings(): Settings {
  try {
    return { ...DEFAULTS, ...JSON.parse(localStorage.getItem(STORAGE_KEY) ?? '{}') }
  } catch {
    return DEFAULTS
  }
}

export function useSettings() {
  const [settings, setSettings] = useState(readSettings)

  const toggle = (name: keyof Settings) => {
    const changed = { ...settings, [name]: !settings[name] }
    localStorage.setItem(STORAGE_KEY, JSON.stringify(changed))
    setSettings(changed)
  }

  return { settings, toggle }
}
