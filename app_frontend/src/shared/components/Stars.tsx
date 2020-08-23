interface StarsProps {
  count: number
  className?: string
}

export default function Stars({ count, className }: StarsProps) {
  return (
    <span role="img" aria-label={`Gwiazdki: ${count} z 3`} className={className}>
      {[0, 1, 2].map((i) => (
        <span key={i} className={i < count ? 'text-star' : 'text-line'}>
          ★
        </span>
      ))}
    </span>
  )
}
