import type { ReactNode } from 'react'

export default function Stat({ label, children }: { label: string; children: ReactNode }) {
  return (
    <div className="flex min-w-16 flex-col-reverse">
      <dt className="text-soft text-sm">{label}</dt>
      <dd className="text-2xl font-semibold tabular-nums">{children}</dd>
    </div>
  )
}
