import { Button } from "@/components/ui/button"
import { useCart } from "@/lib/cart"
import { MODELS, eur } from "@/lib/data"

export function Compare() {
  const { add } = useCart()
  const rows = MODELS[0].rows.map(r => r[0])
  return (
    <section id="compare" className="mx-auto max-w-[1440px] px-5 py-24 md:px-12 md:py-32" aria-labelledby="c-h">
      <p className="mono text-muted-foreground">Compare</p>
      <h2 id="c-h" className="mt-3 text-[clamp(40px,5.4vw,84px)] font-semibold leading-[.95] tracking-[-.045em]">One scale. Three sizes.</h2>
      <ul className="mt-10 grid gap-4 md:hidden">{MODELS.map(m => <li key={m.id} className="rounded-[28px] bg-card p-6 ring-1 ring-foreground/10 shadow-[0_16px_32px_-24px_rgba(20,18,19,.3)]"><div className="plate -mx-2 grid aspect-[4/3] place-items-center overflow-hidden rounded-2xl"><img src={m.img} alt={m.alt} className="w-[92%]" loading="lazy" /></div><div className="mt-5 flex items-baseline justify-between"><h3 className="text-3xl font-semibold tracking-[-.03em]">{m.name}</h3><p className="text-xl font-semibold tabular-nums">{eur(m.price)}</p></div><dl className="mt-4">{m.rows.map(([a, b]) => <div key={a} className="flex justify-between border-t border-border py-3"><dt className="mono text-muted-foreground">{a}</dt><dd className="font-medium tabular-nums">{b}</dd></div>)}</dl><Button variant={m.id === "lab" ? "default" : "outline"} className="mt-4 w-full" onClick={() => add(m.id)}>Add {m.name}</Button></li>)}</ul>
      <div className="mt-12 hidden overflow-x-auto rounded-[28px] bg-card ring-1 ring-foreground/10 shadow-[0_16px_32px_-24px_rgba(20,18,19,.3)] md:block">
        <table className="w-full min-w-[720px] border-collapse text-left">
          <caption className="sr-only">Comparison of the three Tare models</caption>
          <thead><tr><td className="w-[22%] p-6" />
            {MODELS.map(m => <th key={m.id} scope="col" className="p-6 align-bottom"><img src={m.img} alt="" className="mb-3 h-24 w-auto" loading="lazy" /><p className="text-2xl font-semibold tracking-[-.03em]">{m.name}</p><p className="mono mt-1 font-medium text-muted-foreground">{eur(m.price)}</p></th>)}</tr></thead>
          <tbody>
            {rows.map((r, i) => <tr key={r} className="border-t border-border"><th scope="row" className="mono p-6 font-medium text-muted-foreground">{r}</th>{MODELS.map(m => <td key={m.id} className="p-6 text-lg font-medium tabular-nums">{m.rows[i][1]}</td>)}</tr>)}
            <tr className="border-t border-border"><td className="p-6" />{MODELS.map(m => <td key={m.id} className="p-6"><Button variant={m.id === "lab" ? "default" : "outline"} className="w-full" onClick={() => add(m.id)}>Add {m.name}</Button></td>)}</tr>
          </tbody>
        </table>
      </div>
    </section>
  )
}
