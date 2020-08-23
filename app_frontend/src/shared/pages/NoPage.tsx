import ButtonLink from '../components/ButtonLink'

export default function NoPage() {
  return (
    <section className="space-y-6 py-10">
      <h1>Nie ma takiej strony</h1>
      <ButtonLink to="/">Wróć na stronę główną</ButtonLink>
    </section>
  )
}
