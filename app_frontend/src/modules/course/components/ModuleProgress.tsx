import type { Module } from '../types'

export default function ModuleProgress({ module }: { module: Module }) {
  const exercises = module.sections.flatMap((section) => section.exercises)
  const done = exercises.filter((exercise) => exercise.stars > 0).length

  return (
    <div className="flex items-center gap-3">
      <div
        role="progressbar"
        aria-label={`Postęp: ${module.title}`}
        aria-valuenow={done}
        aria-valuemax={exercises.length}
        className="bg-line h-2 flex-1 overflow-hidden rounded-full"
      >
        <div
          className="bg-accent h-full"
          style={{ width: `${(100 * done) / exercises.length}%` }}
        />
      </div>
      <span className="tabular-nums">
        {done} / {exercises.length}
      </span>
    </div>
  )
}
