const F = [
  ["It waits until the pan is still", "The display shows a dash until ten readings in a row agree to within one count. That takes about a quarter of a second."],
  ["Air stays off the pan", "On the Lab a 78 mm glass shield keeps air off the pan, so 0.01 g stays 0.01 g."],
  ["One steel pan", "304 steel, brushed in one direction. Wipe it with a damp cloth."],
] as const
export function Features() {
  return (
    <section id="features" className="mx-auto grid max-w-[1440px] gap-10 px-5 py-24 md:grid-cols-[6fr_5fr] md:gap-20 md:px-10 md:py-40" aria-labelledby="f-h">
      <div className="plate relative aspect-[4/3] overflow-hidden rounded-[12px]"><img src="/img/lab-inuse.webp" alt="The Tare Lab with a pear on the pan, reading 178.200 grams." className="absolute inset-0 h-full w-full object-contain" loading="lazy" /></div>
      <div className="flex flex-col justify-between gap-12">
        <h2 id="f-h" className="max-w-[14ch] text-[clamp(36px,4.6vw,72px)] font-semibold leading-[.95] tracking-[-.045em]">Most scales guess early. This one waits.</h2>
        <dl>{F.map(([t, d]) => <div key={t} className="grid gap-1 border-t border-foreground/25 py-5 md:grid-cols-[1fr_1.4fr] md:gap-8"><dt className="font-semibold">{t}</dt><dd className="text-foreground/75">{d}</dd></div>)}</dl>
      </div>
    </section>
  )
}
