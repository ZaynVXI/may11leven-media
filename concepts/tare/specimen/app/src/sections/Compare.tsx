import { Button } from "@/components/ui/button"
import { useCart } from "@/lib/cart"
import { MODELS, eur } from "@/lib/data"

const REAL: Record<string, number> = { pocket: 104, lab: 152, bench: 230 }
const pic = (id: string) => (
  <div className="flex h-[150px] items-end md:h-[170px]" aria-hidden="true"><img src={`/img/${id}-1200.webp`} alt="" width={1200} height={900} loading="lazy" decoding="async" style={{ width: `${Math.round(REAL[id] / 230 * 100)}%` }} className="h-auto max-w-none" /></div>
)

export function Compare() {
  const { add } = useCart()
  const rows = MODELS[0].rows.map(r => r[0])
  return (
    <section id="compare" className="mx-auto max-w-[1440px] px-5 py-24 md:px-10 md:py-40" aria-labelledby="c-h">
      <h2 id="c-h" className="max-w-[12ch] text-[clamp(36px,4.6vw,72px)] font-semibold leading-[.95] tracking-[-.045em]">Three sizes of the same scale.</h2>
      <div className="mt-10 grid gap-12 md:hidden">
        {MODELS.map(m => (
          <article key={m.id} aria-labelledby={"cm-" + m.id}>
            {pic(m.id)}
            <div className="flex items-baseline justify-between"><h3 id={"cm-" + m.id} className="text-3xl font-semibold tracking-[-.04em]">{m.name}</h3><p className="tabular-nums text-foreground/70">{eur(m.price)}</p></div>
            <dl className="mt-4">{m.rows.map(([a, b]) => <div key={a} className="flex justify-between gap-4 border-t border-foreground/25 py-3"><dt className="text-[14px] text-foreground/70">{a}</dt><dd className="tabular-nums">{b}</dd></div>)}</dl>
            <Button className="mt-4 w-full" variant={m.id === "lab" ? "default" : "outline"} onClick={() => add(m.id)}>Add {m.name}</Button>
          </article>
        ))}
      </div>
      <div className="mt-14 hidden overflow-x-auto md:block">
        <table className="w-full min-w-[640px] border-collapse text-left">
          <caption className="sr-only">Comparison of the three Tare models</caption>
          <thead><tr className="align-bottom"><td className="w-[24%] pb-5" />{MODELS.map(m => <th key={m.id} scope="col" className="pb-5 pr-4 align-bottom">{pic(m.id)}<span className="mt-3 block text-3xl font-semibold tracking-[-.04em]">{m.name}</span><span className="mt-1 block text-foreground/70 tabular-nums">{eur(m.price)}</span></th>)}</tr></thead>
          <tbody>
            {rows.map((r, i) => <tr key={r} className="border-t border-foreground/25"><th scope="row" className="py-4 pr-4 text-[14px] font-normal text-foreground/70">{r}</th>{MODELS.map(m => <td key={m.id} className="py-4 pr-4 text-[17px] tabular-nums">{m.rows[i][1]}</td>)}</tr>)}
            <tr className="border-t border-foreground/25"><td className="py-5" />{MODELS.map(m => <td key={m.id} className="py-5 pr-4"><Button variant={m.id === "lab" ? "default" : "outline"} onClick={() => add(m.id)}>Add {m.name}</Button></td>)}</tr>
          </tbody>
        </table>
      </div>
    </section>
  )
}
