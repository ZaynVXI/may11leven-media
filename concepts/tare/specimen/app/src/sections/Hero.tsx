import { useState } from "react"
import { ToggleGroup, ToggleGroupItem } from "@/components/ui/toggle-group"
import { Button } from "@/components/ui/button"
import { Settling } from "@/components/Settling"

const OBJECTS = [["Empty", 0], ["Coffee", 18], ["Pear", 178.2], ["Phone", 187]] as const

export function Hero() {
  const [v, setV] = useState<number>(205.43)
  const [pick, setPick] = useState<string[]>(["Empty"])
  return (
    <section id="weigh" className="plate relative flex min-h-svh flex-col overflow-hidden pt-16 md:h-svh md:min-h-[760px]" aria-labelledby="h1">
      <div className="pointer-events-none absolute inset-y-0 left-[16%] w-px bg-foreground/40" /><div className="pointer-events-none absolute inset-y-0 right-[8%] hidden w-px bg-foreground/40 md:block" />
      <div className="pointer-events-none absolute inset-x-0 top-[24%] h-px bg-foreground/40" />
      <div className="relative mx-auto grid min-h-0 w-full max-w-[1440px] flex-1 gap-2 px-5 md:grid-cols-[5fr_6fr] md:px-12">
        <div className="z-10 flex flex-col justify-center gap-5 py-4 md:py-8">
          <p className="mono">Tare, precision scales</p>
          <h1 id="h1" className="text-[clamp(48px,6.6vw,104px)] font-semibold leading-[.92] tracking-[-.045em]">Weight,<br />settled.</h1>
          <p className="max-w-[34ch] text-lg text-foreground/80">A scale that shows its number only once it has stopped moving. Put something on the pan.</p>
          <ToggleGroup value={pick} onValueChange={(g: string[]) => { const n = g.filter(x => x !== pick[0])[0] ?? pick[0]; setPick([n]); setV(OBJECTS.find(o => o[0] === n)![1]) }} aria-label="Place on the pan" className="flex-wrap">
            {OBJECTS.map(([n, w]) => (
              <ToggleGroupItem key={n} value={n} variant="outline" className="mono h-11 rounded-sm px-4 data-[pressed]:bg-foreground data-[pressed]:text-background">{n}{w ? ` ${w} g` : ""}</ToggleGroupItem>
            ))}
          </ToggleGroup>
          <div className="flex flex-wrap gap-3"><Button render={<a href="#models" />} className="h-12 rounded-sm px-6 text-base">See the models</Button><Button render={<a href="#resolution" />} variant="outline" className="h-12 rounded-sm px-6 text-base">How fine is a hundredth?</Button></div>
        </div>
        <div className="relative order-first h-[34vh] md:order-none md:h-full">
          <div className="absolute left-1/2 top-1/2 aspect-[1600/1100] w-[125%] -translate-x-1/2 -translate-y-[42%] md:left-[46%] md:w-[112%] md:-translate-y-[46%]">
            <div className="absolute left-[12%] top-[66%] h-[11%] w-[78%] rounded-full bg-black/45 blur-[14px]" aria-hidden="true" />
            <img src="/img/hero.webp" alt="A black precision scale with a brushed steel pan on a concrete surface." className="absolute inset-0 h-full w-full" width={1600} height={1100} />
          </div>
        </div>
      </div>
      <div className="relative z-10 mx-auto flex w-full max-w-[1440px] items-end justify-between gap-4 px-5 pb-5 md:px-12">
        <div><Settling value={v} digits={2} className="text-[clamp(56px,8vw,120px)]" /><p className="mono mt-3"><span className="led" />Stable &middot; Net &middot; Lab 0.01 g</p></div>
        <p className="mono hidden pb-1 md:block">Concept, not a client</p>
      </div>
      <p aria-hidden="true" className="pointer-events-none absolute -bottom-[.2em] right-[2vw] hidden select-none text-[clamp(120px,17vw,270px)] font-bold leading-[.8] tracking-[-.045em] md:block">Tare</p>
    </section>
  )
}
