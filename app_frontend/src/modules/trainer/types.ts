export interface ExerciseLink {
  slug: string
  title: string
}

export interface Exercise {
  slug: string
  title: string
  text: string
  number: number
  section_title: string
  section_size: number
  module: ExerciseLink
  next: ExerciseLink | null
  best_cpm: number | null
}

export type Finger = 'l5' | 'l4' | 'l3' | 'l2' | 'l1' | 'r1' | 'r2' | 'r3' | 'r4' | 'r5'

export interface Key {
  id: string
  label: string
  shifted: string
  alt: string
  finger: Finger
  width: number
}

export interface Hint {
  keys: string[]
  fingers: Finger[]
}

export interface KeyboardLayout {
  rows: Key[][]
  keymap: Record<string, Hint>
  fingers: Record<Finger, string>
}

export interface Result {
  cpm: number
  accuracy: number
  errors: number
  duration_ms: number
  stars: number
  is_record: boolean
  previous_best_cpm: number | null
}
