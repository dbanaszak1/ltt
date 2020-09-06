import { useEffect, useState } from 'react'
import { charsPerMinute, elapsedMs, formatTime, type Session } from '../session'
import Stat from './Stat'

export default function LiveStats({ session }: { session: Session }) {
  const [now, setNow] = useState(() => performance.now())
  const running = session.runningSince !== null

  useEffect(() => {
    if (!running) return
    const timer = setInterval(() => setNow(performance.now()), 250)
    return () => clearInterval(timer)
  }, [running])

  // "now" ticks every 250 ms, so right after the start it is older than the first key
  const ms = Math.max(0, elapsedMs(session, now))
  return (
    <dl className="flex gap-6">
      {/* the first second gives meaningless speeds */}
      <Stat label="zn/min">{ms < 1000 ? 0 : charsPerMinute(session.position, ms)}</Stat>
      <Stat label="czas">{formatTime(ms)}</Stat>
      <Stat label="błędy">{session.errors}</Stat>
    </dl>
  )
}
