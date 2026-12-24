import { useEffect, useRef, useState } from "react"
import gsap from "gsap"
import { ScrollTrigger } from "gsap/ScrollTrigger"
gsap.registerPlugin(ScrollTrigger)

const FRAMES = 16
const PARTS = [["01 Pan", "Brushed steel"], ["02 Load cell", "Measures the push"], ["03 Board", "Reads 40 times a second"], ["04 Base", "Holds still"]]

/** Scroll-driven image sequence on canvas (Eleven's how-to): coarse frames first, then the rest; pinned and scrubbed. */
export function Scene() {
  const sec = useRef<HTMLElement>(null), cv = useRef<HTMLCanvasElement>(null)
  const [on, setOn] = useState(0)
  useEffect(() => {
    const phone = matchMedia("(max-width:760px)").matches, reduce = matchMedia("(prefers-reduced-motion: reduce)").matches
    const imgs: HTMLImageElement[] = [], c = cv.current!, x = c.getContext("2d")!; let cur = 0
    const src = (i: number) => `/frames/${phone ? "p" : "d"}${String(i).padStart(2, "0")}.webp`
    const ok = (im?: HTMLImageElement) => !!im && im.complete && im.naturalWidth > 0
    const draw = (i: number) => {
      let im = imgs[i]
      if (!ok(im)) { for (let d = 1; d < FRAMES; d++) { if (ok(imgs[i - d])) { im = imgs[i - d]; break } if (ok(imgs[i + d])) { im = imgs[i + d]; break } } }
      if (!ok(im)) return
      if (c.width !== im.naturalWidth) { c.width = im.naturalWidth; c.height = im.naturalHeight }
      x.clearRect(0, 0, c.width, c.height); x.drawImage(im, 0, 0)
    }
    const load = (i: number) => { const im = new Image(); im.decoding = "async"; im.onload = () => { if (i === cur) draw(cur) }; im.src = src(i); imgs[i] = im }
    let started = false, t = 0
    const start = () => { if (started) return; started = true; for (let i = 0; i < FRAMES; i += 8) load(i); load(FRAMES - 1); t = window.setTimeout(() => { for (let i = 0; i < FRAMES; i++) if (!imgs[i]) load(i) }, 300) }
    const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { start(); io.disconnect() } }, { rootMargin: "1800px 0px" }); io.observe(sec.current!)
    if (reduce) { start(); cur = FRAMES - 1; draw(cur); setOn(3); return () => { clearTimeout(t); io.disconnect() } }
    const o = { f: 0 }
    const tween = gsap.to(o, { f: FRAMES - 1, snap: "f", ease: "none",
      scrollTrigger: { trigger: sec.current, start: "top top", end: "+=240%", scrub: .4, pin: true, onUpdate: s => setOn(Math.min(3, Math.floor(s.progress * 4))) },
      onUpdate: () => { cur = Math.round(o.f); draw(cur) } })
    return () => { clearTimeout(t); io.disconnect(); tween.scrollTrigger?.kill(); tween.kill() }
  }, [])
  return (
    <section ref={sec} id="parts" className="relative h-svh overflow-hidden bg-background" aria-labelledby="parts-h">
      <div className="absolute left-5 top-28 max-w-[80vw] md:left-12">
        <h2 id="parts-h" className="text-[clamp(36px,4.6vw,72px)] font-semibold leading-[.95] tracking-[-.045em]">What is inside.</h2>
      </div>
      <canvas ref={cv} width={880} height={660} role="img" aria-label="The scale lifts apart into its pan, load cell, circuit board and base."
        className="absolute left-1/2 top-1/2 h-auto w-[130vw] -translate-x-1/2 -translate-y-[52%] md:w-[min(78vw,calc(86svh*1.333),1040px)] md:top-[55%]" />
      <ol className="absolute bottom-24 left-5 right-5 grid gap-2 md:bottom-6 md:left-auto md:right-12 md:min-w-[300px]">
        {PARTS.map(([a, b], i) => (
          <li key={a} className={"text-[13px] flex justify-between gap-5 border-t border-foreground/40 pt-2 transition-opacity " + (i === on ? "opacity-100" : "opacity-70")}><span>{a}</span><span>{b}</span></li>
        ))}
      </ol>
    </section>
  )
}
