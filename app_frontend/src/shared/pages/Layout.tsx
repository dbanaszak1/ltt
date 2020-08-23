import { NavLink, Outlet } from 'react-router-dom'

const LINKS = [
  { to: '/training/basics', label: 'Podstawy' },
  { to: '/training/words', label: 'Słowa' },
  { to: '/training/texts', label: 'Teksty' },
]

export default function Layout() {
  return (
    <div className="mx-auto max-w-5xl px-4 pb-12">
      <nav className="flex items-center justify-between py-5">
        <NavLink to="/" className="text-accent font-bold tracking-widest">
          LTT
        </NavLink>
        <div className="flex gap-5">
          {LINKS.map(({ to, label }) => (
            <NavLink
              key={to}
              to={to}
              className={({ isActive }) =>
                isActive
                  ? 'text-accent underline underline-offset-4'
                  : 'text-accent hover:underline'
              }
            >
              {label}
            </NavLink>
          ))}
        </div>
      </nav>
      <main>
        <Outlet />
      </main>
    </div>
  )
}
