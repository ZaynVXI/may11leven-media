import { useState } from "react"
import { ToggleGroup, ToggleGroupItem } from "@/components/ui/toggle-group"
import { NumberTicker } from "@/components/ui/number-ticker"

const TRUE_WEIGHT = 12.3456
const STEPS = [["1 g", 0], ["0.1 g", 1], ["0.01 g", 2]] as const
export function Resolution() {
  const [pick, setPick] = useState<string[]>(["0.01 g"])
  const d = STEPS.find(s => s[0] === pick[0])![1]
  const shown = Number(TRUE_WEIGHT.toFixed(d))
  return (
    <section id="resolution" className="plate relative px-5 py-24 md:px-12 md:py-32" aria-labelledby="res-h">
      <div className="mx-auto grid max-w-[1440px] gap-10 md:grid-cols-[1fr_1fr] md:items-end">
        <div>
          <p className="mono">Resolution</p>
          <h2 id="res-h" className="mt-4 text-[clamp(44px,7vw,110px)] font-semibold leading-[.92] tracking-[-.045em]">Down to a hundredth of a gram.</h2>
          <p className="mt-6 max-w-[40ch] text-lg text-muted-foreground">The same object, three ways. Pick how finely the scale reads it.</p>
          <ToggleGroup value={pick} onValueChange={(g: string[]) => setPick([g.filter(x => x !== pick[0])[0] ?? pick[0]])} aria-label="Resolution" className="mt-8">
            {STEPS.map(([l]) => <ToggleGroupItem key={l} value={l} variant="outline" className="mono h-11 rounded-sm px-5 data-[pressed]:bg-foreground data-[pressed]:text-background">{l}</ToggleGroupItem>)}
          </ToggleGroup>
        </div>
        <div>
          <div className="num text-[clamp(88px,15vw,240px)]" aria-live="polite" aria-label={`${shown.toFixed(d)} grams`}><NumberTicker key={d} value={shown} decimalPlaces={d} startValue={0} className="text-foreground" /><small className="mono ml-2 text-[.14em] tracking-normal">g</small></div>
          <div className="mt-6 flex h-10 items-end justify-between border-b border-foreground/50" aria-hidden="true">{Array.from({ length: 41 }, (_, i) => <i key={i} className={"w-px bg-foreground " + (i % 10 === 0 ? "h-10" : i % 5 === 0 ? "h-6" : "h-3")} />)}</div>
        </div>
      </div>
    </section>
  )
}
