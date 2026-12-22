import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"
import { Badge } from "@/components/ui/badge"

const M = [
  { id: "pocket", name: "Pocket", img: "/img/m0.webp", alt: "The small Pocket scale from above.", note: "For a bag. Two buttons, one display.", rows: [["Capacity", "200 g"], ["Resolution", "0.1 g"], ["Pan", "Steel, 98 mm"], ["Power", "USB-C"]] },
  { id: "bench", name: "Bench", img: "/img/m1.webp", alt: "The Bench scale, wider, with a brushed steel pan.", note: "For a counter. Reads when the pan is still.", rows: [["Capacity", "1,000 g"], ["Resolution", "0.1 g"], ["Pan", "Steel, 230 mm"], ["Power", "USB-C"]] },
  { id: "lab", name: "Lab", img: "/img/m2.webp", alt: "The Lab scale with a glass draft shield over the pan.", note: "For small amounts. A glass shield keeps air off the pan.", rows: [["Capacity", "600 g"], ["Resolution", "0.01 g"], ["Pan", "Steel, 152 mm"], ["Power", "USB-C"]] },
]
export function Models() {
  return (
    <section id="models" className="plate-dark dark relative px-5 py-24 text-foreground md:px-12 md:py-32" aria-labelledby="models-h">
      <div className="mx-auto max-w-[1440px]">
        <p className="mono">Models</p>
        <h2 id="models-h" className="mt-4 text-[clamp(44px,8vw,128px)] font-semibold leading-[.92] tracking-[-.045em]">One scale.<br />Three sizes.</h2>
        <Tabs defaultValue="lab" className="mt-12">
          <TabsList className="h-12 rounded-sm bg-secondary p-1">
            {M.map(m => <TabsTrigger key={m.id} value={m.id} className="mono h-10 rounded-sm px-6 data-[active]:bg-foreground data-[active]:text-background">{m.name}</TabsTrigger>)}
          </TabsList>
          {M.map(m => (
            <TabsContent key={m.id} value={m.id} className="mt-8 grid items-center gap-8 md:grid-cols-[6fr_4fr]">
              <img src={m.img} alt={m.alt} className="w-full" width={1000} height={750} loading="lazy" />
              <div className="rounded-sm bg-card p-7 text-card-foreground">
                <div className="flex items-center justify-between"><p className="mono text-muted-foreground">Specimen label</p><Badge variant="outline" className="mono rounded-sm">Concept</Badge></div>
                <h3 className="mt-5 text-5xl font-semibold tracking-[-.04em]">Tare {m.name}</h3>
                <p className="mt-3 text-muted-foreground">{m.note}</p>
                <table className="mt-6 w-full"><tbody>{m.rows.map(([a, b]) => <tr key={a} className="border-t border-border"><th scope="row" className="mono py-3 text-left font-medium">{a}</th><td className="mono py-3 text-right">{b}</td></tr>)}</tbody></table>
                <p className="mono mt-5 text-muted-foreground">Specifications are invented.</p>
              </div>
            </TabsContent>
          ))}
        </Tabs>
      </div>
    </section>
  )
}
