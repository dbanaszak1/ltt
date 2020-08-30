import { describe, expect, it } from 'vitest'
import {
  elapsedMs,
  formatTime,
  hardestChars,
  newSession,
  sessionReducer,
  type Session,
} from './session'

const press = (session: Session, char: string, now: number, capsLock = false) =>
  sessionReducer(session, { type: 'key', char, now, capsLock })

describe('sessionReducer', () => {
  it('starts the clock on the first key and stops it on the last one', () => {
    let session = newSession('ab')
    expect(elapsedMs(session, 5000)).toBe(0)
    session = press(session, 'a', 1000)
    expect(elapsedMs(session, 1500)).toBe(500)
    session = press(session, 'b', 3000)
    expect(session.finished).toBe(true)
    expect(elapsedMs(session, 9000)).toBe(2000)
  })

  it('waits for the correct key and counts every wrong one', () => {
    let session = press(newSession('ab'), 'x', 0)
    session = press(session, 'y', 1)
    expect(session).toMatchObject({ position: 0, errors: 2, missed: { 0: 2 }, wrongChar: 'y' })
    session = press(session, 'a', 2)
    expect(session).toMatchObject({ position: 1, errors: 2, wrongChar: null })
  })

  it('does not count time spent paused', () => {
    let session = press(newSession('abc'), 'a', 0)
    session = sessionReducer(session, { type: 'pause', now: 1000 })
    session = press(session, 'b', 60_000)
    expect(elapsedMs(session, 60_500)).toBe(1500)
  })

  it('warns about Caps Lock without counting an error', () => {
    const session = press(newSession('ab'), 'A', 0, true)
    expect(session).toMatchObject({ capsLock: true, errors: 0, position: 0, runningSince: null })
    expect(press(session, 'a', 1).capsLock).toBe(false)
  })

  it('ignores keys after the end and resets', () => {
    const done = press(newSession('a'), 'a', 0)
    expect(press(done, 'a', 1)).toBe(done)
    expect(sessionReducer(done, { type: 'reset' })).toEqual(newSession('a'))
  })
})

it('sums mistakes per character', () => {
  expect(hardestChars({ ...newSession('aba'), missed: { 0: 1, 1: 2, 2: 2 } })).toEqual([
    ['a', 3],
    ['b', 2],
  ])
})

it('formats time', () => {
  expect(formatTime(65_900)).toBe('01:05')
})
