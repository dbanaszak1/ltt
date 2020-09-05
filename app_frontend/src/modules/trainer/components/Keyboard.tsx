import type { Hint, Key, KeyboardLayout } from '../types'
import { fingerColor } from './fingerColors'

interface KeyboardProps {
  layout: KeyboardLayout
  /** keys to press now, null when hints are off */
  hint: Hint | null
  wrongChar: string | null
}

function keyStyle({ id, finger, width }: Key, hint: Hint | null, wrongKey?: string) {
  const color = fingerColor(finger)
  const base = { flex: `${width} 1 0`, borderBottomColor: color }
  if (id === wrongKey) return { ...base, background: 'var(--color-wrong)', color: 'white' }
  if (hint?.keys.includes(id)) return { ...base, background: color, color: 'white' }
  return base
}

export default function Keyboard({ layout, hint, wrongChar }: KeyboardProps) {
  const wrongKey = wrongChar === null ? undefined : layout.keymap[wrongChar]?.keys[0]

  return (
    <div aria-hidden className="mx-auto max-w-[860px] space-y-1 select-none">
      {layout.rows.map((row, index) => (
        <div key={index} className="flex gap-1">
          {row.map((key) => (
            <div
              key={key.id}
              data-key={key.id}
              style={keyStyle(key, hint, wrongKey)}
              className="border-line bg-card relative flex h-8 min-w-0 items-center justify-center rounded-md border border-b-[3px] text-[0.6rem] sm:h-12 sm:text-base"
            >
              <span className="absolute top-0 left-1 text-[0.65em] opacity-70">{key.shifted}</span>
              <span
                className={key.id === 'f' || key.id === 'j' ? 'underline underline-offset-4' : ''}
              >
                {key.label}
              </span>
              <span className="absolute right-1 bottom-0 text-[0.65em] opacity-70">{key.alt}</span>
            </div>
          ))}
        </div>
      ))}
    </div>
  )
}
