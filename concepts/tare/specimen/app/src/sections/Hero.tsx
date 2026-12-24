import { useState } from "react"
import { Minus, Plus } from "lucide-react"
import { ToggleGroup, ToggleGroupItem } from "@/components/ui/toggle-group"
import { Button } from "@/components/ui/button"
import { Settling } from "@/components/Settling"
import { Ask } from "@/components/Ask"
import { useCart } from "@/lib/cart"
import { MODELS, eur, type ModelId } from "@/lib/data"

const OBJECTS = [["Empty", 0], ["Coffee", 18], ["Pear", 178.2], ["Phone", 187]] as const

export function Hero() {
  const [id, setId] = useState<ModelId>("lab"), [pick, setPick] = useState("Empty"), [qty, setQty] = useState(1)
  const { add } = useCart()
  const m = MODELS.find(x => x.id === id)!
  const w = OBJECTS.find(o => o[0] === pick)![1]
  return (
    <section id="weigh" className="relative mx-auto flex min-h-svh max-w-[1440px] flex-col px-5 pt-[68px] md:px-10" aria-labelledby="h1">
      <h1 id="h1" className="relative z-0 mt-6 text-[clamp(64px,13vw,204px)] font-semibold leading-[.84] tracking-[-.055em] md:mt-8"><span className="rise block">Weight,</span><span className="rise block" style={{ "--d": ".08s" } as React.CSSProperties}>settled.</span></h1>
      <div className="relative z-10 -mt-6 xl:absolute xl:inset-x-0 xl:bottom-[7vh] xl:top-[18vh] xl:mt-0 xl:pointer-events-none">
        <img key={m.id} src={m.img.replace(".webp", "-1200.webp")} srcSet={`${m.img.replace(".webp", "-1200.webp")} 1200w, ${m.img} 2000w`} sizes="(min-width: 768px) 62vw, 112vw" fetchPriority="high" decoding="async" alt={m.alt} width={2000} height={1500} style={{ "--iw": `${m.iw}vw`, "--d": ".15s" } as React.CSSProperties} className="pull mx-auto w-[112%] max-w-none -translate-x-[6%] md:max-w-full md:mx-auto md:w-[70%] md:translate-x-0 xl:absolute xl:right-[34%] xl:top-[14vh] xl:mx-0 xl:w-[var(--iw)] xl:max-w-none" />
      </div>
      <div className="relative z-20 mt-auto grid gap-8 pb-8 pt-4 xl:grid-cols-[1fr_minmax(340px,430px)] xl:items-end md:pb-10 md:mx-auto md:w-full md:max-w-[560px] xl:max-w-none xl:mx-0">
        <div>
          <Settling value={w || 0} digits={m.digits} className="text-[clamp(64px,9vw,136px)]" />
          <p className="mt-3 flex items-center text-[13px] text-foreground/80"><span className="led" />Stable. Net weight, {m.rows[1][1]} steps.</p>
        </div>
        <div className="rise grid gap-5" style={{ "--d": ".25s" } as React.CSSProperties}>
          <div className="flex items-baseline justify-between"><p className="text-2xl font-semibold tracking-[-.03em]">Tare {m.name}</p><p className="text-2xl font-semibold tabular-nums tracking-[-.03em]">{eur(m.price)}</p></div>
          <p className="-mt-3 text-[15px] text-foreground/75">{m.tagline}</p>
          <ToggleGroup value={[id]} onValueChange={(g: string[]) => { const n = g.find(x => x !== id) as ModelId | undefined; if (n) setId(n) }} aria-label="Model" className="w-full">
            {MODELS.map(x => <ToggleGroupItem key={x.id} value={x.id} variant="outline" className="flex-1">{x.name}</ToggleGroupItem>)}
          </ToggleGroup>
          <ToggleGroup value={[pick]} onValueChange={(g: string[]) => { const n = g.find(x => x !== pick); if (n) setPick(n) }} aria-label="Place on the pan" className="flex-wrap">
            {OBJECTS.map(([n, g]) => <ToggleGroupItem key={n} value={n} variant="outline" className="text-[13px]">{n}{g ? ` ${g} g` : ""}</ToggleGroupItem>)}
          </ToggleGroup>
          <div className="flex gap-2"><div className="flex items-center rounded-[10px] border border-foreground/30" role="group" aria-label="Quantity"><Button variant="ghost" size="icon" aria-label="Decrease quantity" onClick={() => setQty(q => Math.max(1, q - 1))}><Minus /></Button><span className="w-6 text-center text-sm font-medium tabular-nums" aria-live="polite">{qty}</span><Button variant="ghost" size="icon" aria-label="Increase quantity" onClick={() => setQty(q => Math.min(9, q + 1))}><Plus /></Button></div><Button className="flex-1" onClick={() => add(id, qty)}>Add to cart</Button></div>
          <Ask trigger={<Button variant="outline" className="w-full">Ask a question</Button>} />
          <p className="text-[12px] text-muted-foreground">Ships free in 3 to 4 days, 30-day returns. Concept, not a client: nothing here is for sale.</p>
        </div>
      </div>
    </section>
  )
}
