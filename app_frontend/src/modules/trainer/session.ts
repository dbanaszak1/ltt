/** State of one attempt at an exercise. Time comes in with the actions, so the reducer stays pure. */
export interface Session {
  text: string
  position: number
  errors: number
  /** position in the text -> number of wrong keys pressed there */
  missed: Record<number, number>
  /** last wrong character, cleared by the next correct key */
  wrongChar: string | null
  activeMs: number
  runningSince: number | null
  capsLock: boolean
  finished: boolean
}

export type SessionAction =
  | { type: 'key'; char: string; capsLock: boolean; now: number }
  | { type: 'pause'; now: number }
  | { type: 'reset' }

export const newSession = (text: string): Session => ({
  text,
  position: 0,
  errors: 0,
  missed: {},
  wrongChar: null,
  activeMs: 0,
  runningSince: null,
  capsLock: false,
  finished: false,
})

export const elapsedMs = ({ activeMs, runningSince }: Session, now: number) =>
  activeMs + (runningSince === null ? 0 : now - runningSince)

export function sessionReducer(session: Session, action: SessionAction): Session {
  switch (action.type) {
    case 'reset':
      return newSession(session.text)

    case 'pause':
      if (session.finished || session.runningSince === null) return session
      return { ...session, activeMs: elapsedMs(session, action.now), runningSince: null }

    case 'key': {
      if (session.finished) return session
      const { char, now } = action
      const expected = session.text[session.position]

      // Caps Lock left on is not a typing mistake, so warn instead of counting errors
      if (action.capsLock && char !== expected && char.toLowerCase() === expected.toLowerCase()) {
        return { ...session, capsLock: true }
      }

      const running = { ...session, capsLock: false, runningSince: session.runningSince ?? now }
      if (char !== expected) {
        const missedHere = (session.missed[session.position] ?? 0) + 1
        return {
          ...running,
          errors: session.errors + 1,
          missed: { ...session.missed, [session.position]: missedHere },
          wrongChar: char,
        }
      }

      const position = session.position + 1
      if (position < session.text.length) return { ...running, position, wrongChar: null }
      return {
        ...running,
        position,
        wrongChar: null,
        activeMs: elapsedMs(running, now),
        runningSince: null,
        finished: true,
      }
    }
  }
}

/** Characters with the most mistakes, worst first. */
export function hardestChars({ text, missed }: Session, limit = 5): [string, number][] {
  const counts = new Map<string, number>()
  for (const [position, count] of Object.entries(missed)) {
    const char = text[Number(position)]
    counts.set(char, (counts.get(char) ?? 0) + count)
  }
  return [...counts].sort((a, b) => b[1] - a[1]).slice(0, limit)
}

export const charsPerMinute = (chars: number, ms: number) =>
  ms > 0 ? Math.round((chars * 60_000) / ms) : 0

export function formatTime(ms: number) {
  const seconds = Math.floor(ms / 1000)
  return `${String(Math.floor(seconds / 60)).padStart(2, '0')}:${String(seconds % 60).padStart(2, '0')}`
}
