import type { Settings } from '../hooks/useSettings'

const LABELS: Record<keyof Settings, string> = {
  keyboard: 'Klawiatura',
  hints: 'Podpowiedzi palców',
  stats: 'Wynik na żywo',
}

interface SettingsBarProps {
  settings: Settings
  onToggle: (name: keyof Settings) => void
}

export default function SettingsBar({ settings, onToggle }: SettingsBarProps) {
  return (Object.keys(LABELS) as (keyof Settings)[]).map((name) => (
    <label key={name} className="flex cursor-pointer items-center gap-2">
      <input
        type="checkbox"
        className="accent-accent size-4"
        checked={settings[name]}
        onChange={(event) => {
          onToggle(name)
          event.currentTarget.blur() // otherwise the next space would flip the setting
        }}
      />
      {LABELS[name]}
    </label>
  ))
}
