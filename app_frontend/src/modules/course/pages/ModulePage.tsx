import { Link, useParams } from 'react-router-dom'
import QueryStatus from '../../../shared/components/QueryStatus'
import Stars from '../../../shared/components/Stars'
import NoPage from '../../../shared/pages/NoPage'
import ModuleProgress from '../components/ModuleProgress'
import { useCourse } from '../hooks/useCourse'

export default function ModulePage() {
  const { moduleSlug } = useParams()
  const { data: modules, error, refetch } = useCourse()
  if (!modules) return <QueryStatus error={error} onRetry={refetch} />

  const module = modules.find(({ slug }) => slug === moduleSlug)
  if (!module) return <NoPage />

  return (
    <div className="space-y-8 pt-4">
      <header className="space-y-3">
        <h1>{module.title}</h1>
        <p>
          {module.description} Trzecia gwiazdka wymaga {module.target_cpm} zn/min i 97% poprawności.
        </p>
        <ModuleProgress module={module} />
      </header>

      {module.sections.map((section) => (
        <section key={section.slug} className="space-y-3">
          <div>
            <h2>{section.title}</h2>
            <p className="text-soft">{section.description}</p>
          </div>
          <ol className="grid grid-cols-[repeat(auto-fill,minmax(200px,1fr))] gap-2.5">
            {section.exercises.map((exercise) => (
              <li key={exercise.slug}>
                <Link
                  to={`/exercise/${exercise.slug}`}
                  className={`border-line hover:border-accent flex h-full flex-col justify-between gap-1.5 rounded-lg border px-4 py-3 ${exercise.stars > 0 ? 'bg-raised' : 'bg-card'}`}
                >
                  <span className="font-semibold">{exercise.title}</span>
                  <span className="text-soft text-sm">
                    {exercise.stars > 0 ? (
                      <>
                        <Stars count={exercise.stars} /> {exercise.best_cpm} zn/min
                      </>
                    ) : (
                      'do zrobienia'
                    )}
                  </span>
                </Link>
              </li>
            ))}
          </ol>
        </section>
      ))}
    </div>
  )
}
