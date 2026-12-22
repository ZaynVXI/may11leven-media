import { useEffect, useRef, useState } from "react"
import { cn } from "@/lib/utils"

/** A reading that flickers while the page moves or the value changes, then locks to the true value once still.
 *  The true value is always in the DOM for screen readers; the flicker is aria-hidden. */
export function Settling({ value, digits = 2, unit = "g", className, watchScroll = true }: {
  value: number; digits?: number; unit?: string; className?: string; watchScroll?: boolean
}) {
  const [shown, setShown] = useState(value)
  const [stable, setStable] = useState(true)
  const box = useRef<HTMLDivElement>(null)
  const timer = useRef<number | undefined>(undefined)
  const raf = useRef<number | undefined>(undefined)
  const last = useRef({ y: 0, t: 0 })
  const shownRef = useRef(value)
  shownRef.current = shown
  const reduce = typeof matchMedia !== "undefined" && matchMedia("(prefers-reduced-motion: reduce)").matches

  const lock = (target: number) => {
    const from = shownRef.current, t0 = performance.now()
    const step = (t: number) => {
      const k = Math.min(1, (t - t0) / 500), e = 1 - Math.pow(1 - k, 3)
      setShown(from + (target - from) * e)
      if (k < 1) raf.current = requestAnimationFrame(step); else { setShown(target); setStable(true) }
    }
    raf.current = requestAnimationFrame(step)
  }
  const jitter = (target: number, amount: number) => {
    cancelAnimationFrame(raf.current!); setStable(false)
    setShown(target + (Math.random() - .5) * 2 * Math.max(.4, Math.abs(target)) * amount)
    clearTimeout(timer.current); timer.current = window.setTimeout(() => lock(target), 140)
  }
  // value changed (an object was placed): flicker then settle
  useEffect(() => { if (reduce) { setShown(value); return } jitter(value, .25) /* eslint-disable-next-line */ }, [value])
  // page is moving: flicker then settle
  useEffect(() => {
    if (!watchScroll || reduce) return
    last.current = { y: scrollY, t: performance.now() }
    const on = () => {
      const r = box.current?.getBoundingClientRect(); if (!r || r.bottom < 0 || r.top > innerHeight) return
      const now = performance.now(), v = Math.abs(scrollY - last.current.y) / Math.max(1, now - last.current.t)
      last.current = { y: scrollY, t: now }; jitter(value, Math.min(.3, v / 8))
    }
    addEventListener("scroll", on, { passive: true }); return () => removeEventListener("scroll", on)
    // eslint-disable-next-line
  }, [value, watchScroll])
  useEffect(() => () => { clearTimeout(timer.current); cancelAnimationFrame(raf.current!) }, [])

  return (
    <div ref={box} className={cn("num", className)} style={{ minWidth: `${value.toFixed(digits).length + 1}ch` }}>
      <span aria-hidden="true">{(stable ? value : shown).toFixed(digits)}<small className="ml-[.2em] font-sans text-[.16em] font-medium tracking-normal">{unit}</small></span>
      <span className="sr-only">Reading: {value.toFixed(digits)} {unit === "g" ? "grams" : unit}, stable.</span>
    </div>
  )
}
