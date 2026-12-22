const F = [
  ["Waits for stillness", "The display stays blank until ten readings agree. You never read a number that is still moving.", "/img/lab.webp", "object-[50%_78%] scale-[2.4]"],
  ["Glass draft shield", "On the Lab, a glass shield keeps air off the pan so a hundredth of a gram stays a hundredth.", "/img/lab.webp", "object-[50%_40%] scale-[1.25]"],
  ["Brushed steel pan", "A single steel pan, brushed in one direction, easy to wipe and hard to scratch.", "/img/bench.webp", "object-[50%_30%] scale-[1.9]"],
] as const
export function Features() {
  return (
    <section id="features" className="mx-auto max-w-[1440px] px-5 pb-24 md:px-12 md:pb-32" aria-labelledby="f-h">
      <div className="flex flex-wrap items-end justify-between gap-6"><div><p className="mono text-muted-foreground">Why it waits</p><h2 id="f-h" className="mt-3 max-w-[16ch] text-[clamp(40px,5.4vw,84px)] font-semibold leading-[.95] tracking-[-.045em]">Built around one idea.</h2></div><p className="max-w-[40ch] text-lg text-foreground/80">A number that jumps around is not a measurement. Everything on this scale serves the moment it stops.</p></div>
      <ul className="mt-12 grid gap-5 md:grid-cols-3">
        {F.map(([t, d, img, cls]) => (
          <li key={t} className="overflow-hidden rounded-[28px] bg-card shadow-[0_1px_2px_rgba(20,18,19,.06),0_16px_32px_-20px_rgba(20,18,19,.3)] ring-1 ring-foreground/10">
            <div className="plate relative aspect-[4/3] overflow-hidden"><img src={img} alt="" className={"absolute inset-0 h-full w-full object-cover " + cls} loading="lazy" /></div>
            <div className="p-7"><h3 className="text-2xl font-semibold tracking-[-.03em]">{t}</h3><p className="mt-2 text-muted-foreground">{d}</p></div>
          </li>
        ))}
      </ul>
    </section>
  )
}
