import type { ReactNode } from 'react'
import { Link } from 'react-router-dom'
import ButtonLink from '../../../shared/components/ButtonLink'
import QueryStatus from '../../../shared/components/QueryStatus'
import ModuleProgress from '../components/ModuleProgress'
import { useCourse } from '../hooks/useCourse'

const Kbd = ({ children }: { children: ReactNode }) => (
  <kbd className="border-line bg-raised rounded border border-b-2 px-1.5 py-0.5 text-sm">
    {children}
  </kbd>
)

export default function HomePage() {
  const { data: modules, error, refetch } = useCourse()
  if (!modules) return <QueryStatus error={error} onRetry={refetch} />

  const exercises = modules.flatMap((module) =>
    module.sections.flatMap((section) => section.exercises),
  )
  const next = exercises.find((exercise) => exercise.stars === 0)
  const started = exercises.some((exercise) => exercise.stars > 0)

  return (
    <div className="space-y-10">
      <section className="space-y-5 pt-8">
        <h1>Pisz, nie patrząc na klawiaturę</h1>
        <p>
          {exercises.length} ćwiczeń, od F i J po całe teksty. Postęp zapisuje się sam w tej
          przeglądarce.
        </p>
        {next ? (
          <ButtonLink to={`/exercise/${next.slug}`}>
            {started ? 'Kontynuuj' : 'Zacznij'}: {next.title}
          </ButtonLink>
        ) : (
          <p className="font-bold">
            Cały kurs ukończony. Wróć do dowolnego ćwiczenia i popraw rekord.
          </p>
        )}
      </section>

      <div className="grid gap-4 md:grid-cols-3">
        {modules.map((module) => (
          <article
            key={module.slug}
            className="border-line bg-card flex flex-col gap-3 rounded-lg border p-5"
          >
            <div>
              <h2>{module.title}</h2>
              <p className="text-soft">{module.subtitle}</p>
            </div>
            <p className="mb-auto">{module.description}</p>
            <ModuleProgress module={module} />
            <Link
              to={`/training/${module.slug}`}
              className="text-accent underline underline-offset-4"
            >
              Zobacz ćwiczenia
            </Link>
          </article>
        ))}
      </div>

      <section className="space-y-3">
        <h2>Jak ułożyć palce</h2>
        <ul className="list-disc space-y-2 pl-5">
          <li>
            Palce wskazujące oprzyj na <Kbd>F</Kbd> i <Kbd>J</Kbd>. Oba klawisze mają wypustki, więc
            znajdziesz je bez patrzenia.
          </li>
          <li>
            Pozostałe palce lewej dłoni leżą na <Kbd>D</Kbd> <Kbd>S</Kbd> <Kbd>A</Kbd>, prawej na{' '}
            <Kbd>K</Kbd> <Kbd>L</Kbd> <Kbd>;</Kbd>.
          </li>
          <li>Spację wciska kciuk. Po każdym innym klawiszu palec wraca na swoje miejsce.</li>
          <li>Polskie litery piszesz z prawym Altem (układ „Polski programisty”).</li>
        </ul>
      </section>
    </div>
  )
}
