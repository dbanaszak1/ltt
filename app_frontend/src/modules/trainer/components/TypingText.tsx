import { useLayoutEffect, useRef } from 'react'
import type { Session } from '../session'

function charClass({ position, missed, wrongChar }: Session, index: number) {
  if (index === position) return wrongChar === null ? 'bg-accent text-white' : 'bg-wrong text-white'
  if (index > position) return ''
  return missed[index] ? 'text-wrong underline underline-offset-4' : 'text-soft opacity-60'
}

export default function TypingText({ session }: { session: Session }) {
  const boxRef = useRef<HTMLDivElement>(null)
  const cursorRef = useRef<HTMLSpanElement>(null)

  useLayoutEffect(() => {
    const scrollToCursor = () => {
      const box = boxRef.current
      const cursor = cursorRef.current
      if (!box || !cursor) return
      // keep the current line second from the top, so the upcoming ones stay visible
      const lineHeight = parseFloat(getComputedStyle(box).lineHeight)
      const line = Math.floor((cursor.offsetTop + cursor.offsetHeight / 2) / lineHeight)
      box.scrollTop = (line - 1) * lineHeight
    }
    scrollToCursor()
    window.addEventListener('resize', scrollToCursor)
    return () => window.removeEventListener('resize', scrollToCursor)
  }, [session.position])

  return (
    <div
      ref={boxRef}
      data-testid="text"
      className="border-line bg-card relative box-content h-[8.4em] overflow-hidden rounded-lg border px-4 font-mono text-xl leading-[2.1em] whitespace-pre-wrap sm:text-2xl sm:leading-[2.1em]"
    >
      {[...session.text].map((char, index) => (
        <span
          key={index}
          ref={index === session.position ? cursorRef : undefined}
          className={`rounded-sm py-[0.15em] ${charClass(session, index)}`}
        >
          {char}
        </span>
      ))}
    </div>
  )
}
