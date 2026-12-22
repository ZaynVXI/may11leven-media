const COLS = [["Product", [["Tare Pocket", "#weigh"], ["Tare Bench", "#weigh"], ["Tare Lab", "#weigh"], ["Compare", "#compare"]]], ["Learn", [["How it works", "#parts"], ["Resolution", "#resolution"], ["Questions", "#faq"]]], ["Studio", [["May11Leven Labs", "mailto:hello@may11levenlabs.com"], ["hello@may11levenlabs.com", "mailto:hello@may11levenlabs.com"]]]] as const
export function Footer() {
  return (
    <footer className="dark bg-background px-5 pb-8 pt-20 text-foreground md:px-12">
      <div className="mx-auto grid max-w-[1440px] gap-12 md:grid-cols-[2fr_1fr_1fr_1fr]">
        <div><p className="flex items-center gap-2 text-4xl font-semibold tracking-[-.045em]">Tare<span className="size-3 rounded-full bg-[var(--led)]" aria-hidden="true" /></p><p className="mt-4 max-w-[34ch] text-muted-foreground">A scale that shows its number only once it has stopped moving. A concept made by May11Leven Labs to show our work.</p></div>
        {COLS.map(([h, links]) => (<nav key={h} aria-label={h}><p className="mono text-muted-foreground">{h}</p><ul className="mt-4 grid gap-1">{links.map(([l, href]) => <li key={l}><a href={href} className="inline-flex min-h-11 items-center rounded-full text-[15px] text-foreground/90 underline-offset-4 transition-colors hover:text-[var(--led)] hover:underline focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background">{l}</a></li>)}</ul></nav>))}
      </div>
      <div className="mx-auto mt-16 flex max-w-[1440px] flex-wrap justify-between gap-3 border-t border-border pt-6"><p className="mono text-muted-foreground">Concept, not a client. Nothing here is for sale.</p><p className="mono text-muted-foreground">Photography of the concrete: Artur Solarz, Unsplash</p></div>
    </footer>
  )
}
