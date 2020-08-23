import NoPage from '../pages/NoPage'
import { ApiError } from '../utils/api'

interface QueryStatusProps {
  error: Error | null
  onRetry: () => void
}

/** What to show while a page has no data yet: loading, a missing resource or a failed request. */
export default function QueryStatus({ error, onRetry }: QueryStatusProps) {
  if (!error) {
    return (
      <p role="status" className="text-soft py-10">
        Wczytuję...
      </p>
    )
  }
  if (error instanceof ApiError && error.status === 404) return <NoPage />
  return (
    <div role="alert" className="space-y-4 py-10">
      <p>Nie udało się pobrać danych. Sprawdź, czy backend działa.</p>
      <button type="button" onClick={onRetry} className="border-line rounded-md border px-4 py-2">
        Spróbuj ponownie
      </button>
    </div>
  )
}
