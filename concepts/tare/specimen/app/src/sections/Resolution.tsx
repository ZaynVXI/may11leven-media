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
    <section id="resolution" className="mx-auto max-w-[1440px] px-5 py-24 md:px-10 md:py-40" aria-labelledby="res-h">
      <div className="grid gap-10 border-t border-foreground/25 pt-10 md:grid-cols-[1fr_1fr] md:items-end">
        <div>
          <h2 id="res-h" className="max-w-[12ch] text-[clamp(36px,4.6vw,72px)] font-semibold leading-[.95] tracking-[-.045em]">Down to a hundredth of a gram.</h2>
          <p className="mt-6 max-w-[40ch] text-lg text-muted-foreground">The same object, read three ways. Choose how fine the scale is.</p>
          <ToggleGroup value={pick} onValueChange={(g: string[]) => setPick([g.filter(x => x !== pick[0])[0] ?? pick[0]])} aria-label="Resolution" className="mt-8">
            {STEPS.map(([l]) => <ToggleGroupItem key={l} value={l} variant="outline" className="mono">{l}</ToggleGroupItem>)}
          </ToggleGroup>
        </div>
        <div>
          <div className="num text-[clamp(88px,15vw,240px)]" aria-live="polite" aria-label={`${shown.toFixed(d)} grams`}><NumberTicker key={d} value={shown} decimalPlaces={d} startValue={0} className="text-foreground" /><small className="text-[13px] ml-2 text-[.14em] tracking-normal">g</small></div>
          <div className="mt-6 flex h-10 items-end justify-between border-b border-foreground/50" aria-hidden="true">{Array.from({ length: 41 }, (_, i) => <i key={i} className={"w-px bg-foreground " + (i % 10 === 0 ? "h-10" : i % 5 === 0 ? "h-6" : "h-3")} />)}</div>
        </div>
      </div>
    </section>
  )
}
