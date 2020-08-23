import type { ComponentProps } from 'react'
import { Link } from 'react-router-dom'

export default function ButtonLink(props: ComponentProps<typeof Link>) {
  return (
    <Link
      {...props}
      className="bg-accent inline-block rounded-md px-5 py-3 font-medium text-white hover:brightness-110"
    />
  )
}
