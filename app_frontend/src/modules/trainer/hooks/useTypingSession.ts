import { useEffect, useReducer } from 'react'
import { newSession, sessionReducer } from '../session'

/** Runs a session on keys pressed anywhere on the page. */
export function useTypingSession(text: string) {
  const [session, dispatch] = useReducer(sessionReducer, text, newSession)
  const { finished } = session

  useEffect(() => {
    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key === 'Escape') {
        event.preventDefault()
        dispatch({ type: 'reset' })
        return
      }
      if (finished || event.repeat || event.key.length !== 1) return
      // AltGr is reported as Ctrl+Alt on Windows, so only Ctrl without Alt is a browser shortcut
      if ((event.ctrlKey && !event.altKey) || event.metaKey) return
      if (event.target instanceof Element && event.target.closest('a, button, input')) return

      event.preventDefault() // space scrolls the page, ' and / open quick find in Firefox
      dispatch({
        type: 'key',
        char: event.key,
        capsLock: event.getModifierState('CapsLock'),
        now: performance.now(),
      })
    }
    document.addEventListener('keydown', handleKeyDown)
    return () => document.removeEventListener('keydown', handleKeyDown)
  }, [finished])

  useEffect(() => {
    const pause = () => dispatch({ type: 'pause', now: performance.now() })
    window.addEventListener('blur', pause)
    return () => window.removeEventListener('blur', pause)
  }, [])

  return { session, reset: () => dispatch({ type: 'reset' }) }
}
