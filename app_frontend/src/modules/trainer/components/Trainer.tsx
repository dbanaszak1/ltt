import { Link } from 'react-router-dom'
import { useSettings } from '../hooks/useSettings'
import { useTypingSession } from '../hooks/useTypingSession'
import type { Session } from '../session'
import type { Exercise, KeyboardLayout } from '../types'
import Hands from './Hands'
import Keyboard from './Keyboard'
import LiveStats from './LiveStats'
import ResultCard from './ResultCard'
import SettingsBar from './SettingsBar'
import TypingText from './TypingText'

function message({ capsLock, runningSince, activeMs }: Session) {
  if (capsLock) return 'Caps Lock jest włączony.'
  if (runningSince !== null) return ''
  if (activeMs > 0) return 'Pauza. Pisz dalej, żeby wznowić czas.'
  return 'Zacznij pisać, kiedy chcesz. Czas ruszy od pierwszego znaku.'
}

export default function Trainer({
  exercise,
  layout,
}: {
  exercise: Exercise
  layout: KeyboardLayout
}) {
  const { session, reset } = useTypingSession(exercise.text)
  const { settings, toggle } = useSettings()
  const hint = session.finished ? null : layout.keymap[exercise.text[session.position]]

  return (
    <div className="space-y-4">
      <header className="flex flex-wrap items-end justify-between gap-x-8 gap-y-2">
        <div>
          <Link to={`/training/${exercise.module.slug}`} className="text-soft hover:underline">
            {exercise.module.title} / {exercise.section_title}
          </Link>
          <h1 className="text-2xl">{exercise.title}</h1>
          <p className="text-soft">
            ćwiczenie {exercise.number} z {exercise.section_size}
          </p>
        </div>
        {settings.stats && !session.finished && <LiveStats session={session} />}
      </header>

      {!hint ? (
        <ResultCard exercise={exercise} session={session} onRepeat={reset} />
      ) : (
        <>
          <p role="status" className="text-soft min-h-6">
            {message(session)}
          </p>
          <TypingText session={session} />
          {settings.keyboard && (
            <Keyboard
              layout={layout}
              hint={settings.hints ? hint : null}
              wrongChar={session.wrongChar}
            />
          )}
          {settings.hints && <Hands hint={hint} names={layout.fingers} />}
          <div className="flex flex-wrap items-center gap-x-6 gap-y-3">
            <button
              type="button"
              onClick={(event) => {
                event.currentTarget.blur() // keys typed on a focused button are ignored
                reset()
              }}
              className="border-line rounded-md border px-4 py-2"
            >
              Od nowa (Esc)
            </button>
            <SettingsBar settings={settings} onToggle={toggle} />
          </div>
        </>
      )}
    </div>
  )
}
