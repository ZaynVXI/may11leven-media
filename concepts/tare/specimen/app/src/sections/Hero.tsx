import { useState } from "react"
import { Timer, Usb, Wind } from "lucide-react"
import { ToggleGroup, ToggleGroupItem } from "@/components/ui/toggle-group"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { Settling } from "@/components/Settling"
import { Ask } from "@/components/Ask"
import { useCart } from "@/lib/cart"
import { MODELS, eur, type ModelId } from "@/lib/data"

const OBJECTS = [["Empty", 0], ["Coffee", 18], ["Pear", 178.2], ["Phone", 187]] as const

export function Hero() {
  const [id, setId] = useState<ModelId>("lab"), [pick, setPick] = useState("Empty")
  const { add } = useCart()
  const m = MODELS.find(x => x.id === id)!
  const w = OBJECTS.find(o => o[0] === pick)![1]
  return (
    <section id="weigh" className="mx-auto max-w-[1440px] px-5 pb-16 pt-[120px] md:px-12 md:pb-24 md:pt-[136px]" aria-labelledby="h1">
      <div className="grid gap-8 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)] lg:gap-14">
        {/* media */}
        <div className="plate relative isolate aspect-[4/3.4] overflow-hidden rounded-[32px] shadow-[0_1px_2px_rgba(20,18,19,.08),0_24px_48px_-24px_rgba(20,18,19,.35)] ring-1 ring-foreground/10 sm:aspect-[4/3]">
          <img key={m.id} src={m.img} alt={m.alt} width={2000} height={1500} className="absolute inset-x-0 top-[2%] mx-auto w-[92%] animate-in fade-in zoom-in-[.985] duration-500 md:top-0 md:w-[88%]" />
          <div className="absolute inset-x-5 bottom-5 flex items-end justify-between gap-4 md:inset-x-8 md:bottom-7">
            <div className="rounded-2xl bg-background/90 px-5 py-4 shadow-[0_8px_24px_-12px_rgba(20,18,19,.4)] backdrop-blur-md">
              <Settling value={w || 0} digits={m.digits} className="text-[clamp(44px,5.4vw,84px)]" />
              <p className="mono mt-2"><span className="led" />Stable &middot; Net</p>
            </div>
            <Badge variant="outline" className="mono hidden h-8 rounded-full bg-background/85 px-4 backdrop-blur-md sm:inline-flex">Concept, not a client</Badge>
          </div>
        </div>
        {/* buy box */}
        <div className="flex flex-col gap-6 lg:py-4">
          <div>
            <p className="mono text-muted-foreground">Precision scales</p>
            <h1 id="h1" className="mt-3 text-[clamp(44px,5.2vw,80px)] font-semibold leading-[.95] tracking-[-.045em]">Tare {m.name}</h1>
            <p className="mt-4 max-w-[38ch] text-lg text-foreground/80">{m.tagline}</p>
          </div>
          <div className="flex items-center gap-3"><p className="text-4xl font-semibold tracking-[-.03em] tabular-nums">{eur(m.price)}</p><Badge variant="secondary" className="mono h-7 rounded-full px-3">Concept price</Badge></div>
          <div className="grid gap-3">
            <p id="model-l" className="mono text-muted-foreground">Model</p>
            <ToggleGroup value={[id]} onValueChange={(g: string[]) => { const n = g.find(x => x !== id) as ModelId | undefined; if (n) setId(n) }} aria-labelledby="model-l" className="w-full">
              {MODELS.map(x => <ToggleGroupItem key={x.id} value={x.id} variant="outline" className="mono flex-1">{x.name}</ToggleGroupItem>)}
            </ToggleGroup>
          </div>
          <div className="grid gap-3">
            <p id="pan-l" className="mono text-muted-foreground">Place on the pan</p>
            <ToggleGroup value={[pick]} onValueChange={(g: string[]) => { const n = g.find(x => x !== pick); if (n) setPick(n) }} aria-labelledby="pan-l" className="flex-wrap">
              {OBJECTS.map(([n, g]) => <ToggleGroupItem key={n} value={n} variant="outline" className="mono">{n}{g ? ` ${g} g` : ""}</ToggleGroupItem>)}
            </ToggleGroup>
          </div>
          <div className="grid gap-3 pt-2">
            <Button size="lg" className="w-full" onClick={() => add(id)}>Add to cart <span aria-hidden="true">&middot;</span> {eur(m.price)}</Button>
            <Ask trigger={<Button size="lg" variant="outline" className="w-full">Ask for a first look</Button>} />
          </div>
          <ul className="grid gap-4 border-t border-border pt-6">
            {([[Timer, "Shows its number only when still", "About 40 readings a second; ten that agree."], [Wind, "Reads in still air", m.id === "lab" ? "A glass shield keeps drafts off the pan." : "Place it away from open windows."], [Usb, "Powered over USB-C", "No batteries to find."]] as const).map(([I, a, b]) => (
              <li key={a} className="grid grid-cols-[40px_1fr] gap-4"><span className="grid size-10 place-items-center rounded-full bg-secondary"><I className="size-[18px]" aria-hidden="true" /></span><div><p className="font-semibold">{a}</p><p className="text-muted-foreground">{b}</p></div></li>
            ))}
          </ul>
        </div>
      </div>
    </section>
  )
}
