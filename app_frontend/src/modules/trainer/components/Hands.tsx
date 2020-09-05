import type { Finger, Hint, KeyboardLayout } from '../types'
import { fingerColor } from './fingerColors'

const ORDER: Finger[] = ['l5', 'l4', 'l3', 'l2', 'l1', 'r1', 'r2', 'r3', 'r4', 'r5']
const HEIGHTS: Record<string, string> = {
  1: '1.2rem',
  2: '2.4rem',
  3: '2.8rem',
  4: '2.4rem',
  5: '1.7rem',
}

export default function Hands({ hint, names }: { hint: Hint; names: KeyboardLayout['fingers'] }) {
  return (
    <div aria-hidden className="text-center">
      <div className="flex h-12 items-end justify-center gap-1.5">
        {ORDER.map((finger) => (
          <span
            key={finger}
            style={{ background: fingerColor(finger), height: HEIGHTS[finger[1]] }}
            className={`w-5 rounded-t-full rounded-b-sm ${finger === 'r1' ? 'ml-6' : ''} ${hint.fingers.includes(finger) ? '' : 'opacity-20'}`}
          />
        ))}
      </div>
      <p className="text-soft mt-1 text-sm">
        {hint.fingers.map((finger) => names[finger]).join(' + ')}
      </p>
    </div>
  )
}
