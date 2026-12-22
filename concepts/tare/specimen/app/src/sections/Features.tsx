const F = [
  ["It waits until the pan is still", "The display stays blank until ten readings in a row agree. You never read a number that is still moving."],
  ["Air stays off the pan", "On the Lab a glass shield keeps drafts out, so a hundredth of a gram stays a hundredth."],
  ["One steel pan", "Brushed in one direction. Wipes clean, does not mark easily."],
] as const
export function Features() {
  return (
    <section id="features" className="mx-auto grid max-w-[1440px] gap-10 px-5 py-24 md:grid-cols-[6fr_5fr] md:gap-20 md:px-10 md:py-40" aria-labelledby="f-h">
      <div className="plate relative aspect-[4/3] overflow-hidden rounded-[12px]"><img src="/img/lab.webp" alt="The glass draft shield of the Tare Lab, close up." className="absolute left-1/2 top-1/2 w-[190%] max-w-none -translate-x-[48%] -translate-y-[56%]" loading="lazy" /></div>
      <div className="flex flex-col justify-between gap-12">
        <h2 id="f-h" className="max-w-[14ch] text-[clamp(36px,4.6vw,72px)] font-semibold leading-[.95] tracking-[-.045em]">A number is only useful once it stops.</h2>
        <dl>{F.map(([t, d]) => <div key={t} className="grid gap-1 border-t border-foreground/25 py-5 md:grid-cols-[1fr_1.4fr] md:gap-8"><dt className="font-semibold">{t}</dt><dd className="text-foreground/75">{d}</dd></div>)}</dl>
      </div>
    </section>
  )
}
