import type { Finger } from '../types'

const COLORS: Record<string, string> = {
  1: 'var(--color-thumb)',
  2: 'var(--color-index)',
  3: 'var(--color-middle)',
  4: 'var(--color-ring)',
  5: 'var(--color-pinky)',
}

export const fingerColor = (finger: Finger) => COLORS[finger[1]]
