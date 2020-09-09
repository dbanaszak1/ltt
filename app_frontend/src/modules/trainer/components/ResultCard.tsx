import { useEffect, useRef } from 'react'
import ButtonLink from '../../../shared/components/ButtonLink'
import Stars from '../../../shared/components/Stars'
import { useSaveResult } from '../hooks/useSaveResult'
import { charsPerMinute, formatTime, hardestChars, type Session } from '../session'
import type { Exercise, Result } from '../types'
import Stat from './Stat'

interface ResultCardProps {
  exercise: Exercise
  session: Session
  onRepeat: () => void
}

function describe(result: Result | undefined, failed: boolean) {
  if (failed) {
    return {
      title: 'Koniec ćwiczenia',
      note: 'Nie udało się zapisać wyniku. Sprawdź, czy backend działa, i powtórz ćwiczenie.',
    }
  }
  if (!result) return { title: 'Zapisuję wynik...', note: '' }
  if (result.stars === 0) {
    return {
      title: 'Jeszcze raz',
      note: 'Do zaliczenia potrzeba 90% poprawności. Zwolnij i pilnuj trafień, tempo przyjdzie samo.',
    }
  }
  return { title: result.is_record ? 'Nowy rekord!' : 'Zaliczone', note: '' }
}

function bestAfter(result: Result | undefined, before: number | null) {
  if (!result) return before
  if (result.stars === 0) return result.previous_best_cpm
  return Math.max(result.cpm, result.previous_best_cpm ?? 0)
}

export default function ResultCard({ exercise, session, onRepeat }: ResultCardProps) {
  const { mutate, data: result, isError } = useSaveResult()
  const nextRef = useRef<HTMLAnchorElement>(null)
  const savedRef = useRef(false)
  const { errors } = session
  const durationMs = Math.max(100, Math.round(session.activeMs))

  useEffect(() => {
    nextRef.current?.focus() // Enter goes to the next exercise
    if (savedRef.current) return // StrictMode runs effects twice
    savedRef.current = true
    mutate({ exercise_slug: exercise.slug, errors, duration_ms: durationMs })
  }, [mutate, exercise.slug, errors, durationMs])

  const { title, note } = describe(result, isError)
  const accuracy = (100 * session.text.length) / (session.text.length + errors)
  const hardest = hardestChars(session)

  return (
    <article data-testid="result" className="border-line bg-card space-y-4 rounded-lg border p-8">
      <div className="h-12 text-5xl leading-none">{result && <Stars count={result.stars} />}</div>
      <div role="status">
        <h2 className="text-2xl">{title}</h2>
        {note && <p>{note}</p>}
      </div>
      <dl className="flex flex-wrap gap-x-8 gap-y-3">
        <Stat label="zn/min">{charsPerMinute(session.text.length, durationMs)}</Stat>
        <Stat label="poprawność">{accuracy.toFixed(1).replace('.', ',')}%</Stat>
        <Stat label="czas">{formatTime(durationMs)}</Stat>
        <Stat label="błędy">{errors}</Stat>
        <Stat label="rekord">{bestAfter(result, exercise.best_cpm) ?? '-'}</Stat>
      </dl>
      {hardest.length > 0 && (
        <p>
          Najwięcej pomyłek:{' '}
          {hardest
            .map(([char, count]) => `${char === ' ' ? 'spacja' : char} (${count})`)
            .join(' · ')}
        </p>
      )}
      <div className="flex flex-wrap gap-4">
        <button
          type="button"
          onClick={onRepeat}
          className="border-line rounded-md border px-5 py-3"
        >
          Powtórz (Esc)
        </button>
        <ButtonLink ref={nextRef} to={exercise.next ? `/exercise/${exercise.next.slug}` : '/'}>
          {exercise.next ? `Następne: ${exercise.next.title}` : 'Koniec kursu'} (Enter)
        </ButtonLink>
      </div>
    </article>
  )
}
