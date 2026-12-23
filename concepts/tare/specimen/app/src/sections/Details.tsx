import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion"
import { MODELS } from "@/lib/data"

const lab = MODELS.find(m => m.id === "lab")!
const BOX = ["Tare Lab scale", "Glass draft shield", "100 g calibration weight", "USB-C cable, 1.5 m", "Quick guide"]
export function Details() {
  return (
    <section id="details" className="mx-auto grid max-w-[1440px] gap-10 px-5 py-24 md:grid-cols-[4fr_6fr] md:gap-20 md:px-10 md:py-40" aria-labelledby="d-h">
      <div><h2 id="d-h" className="max-w-[10ch] text-[clamp(36px,4.6vw,72px)] font-semibold leading-[.95] tracking-[-.045em]">The details.</h2><p className="mt-5 text-foreground/75">Shown for the Lab. Pocket and Bench are in the comparison above.</p></div>
      <Accordion defaultValue={["spec"]}>
        <AccordionItem value="spec" className="border-foreground/30"><AccordionTrigger className="py-6 text-xl font-semibold tracking-[-.02em] md:text-2xl">Specifications</AccordionTrigger><AccordionContent><dl className="max-w-[60ch]">{lab.details.map(([a, b]) => <div key={a} className="grid grid-cols-[1fr_1.4fr] gap-4 border-t border-foreground/20 py-3"><dt className="text-foreground/70">{a}</dt><dd className="tabular-nums">{b}</dd></div>)}</dl></AccordionContent></AccordionItem>
        <AccordionItem value="box" className="border-foreground/30"><AccordionTrigger className="py-6 text-xl font-semibold tracking-[-.02em] md:text-2xl">In the box</AccordionTrigger><AccordionContent><ul className="max-w-[60ch]">{BOX.map(b => <li key={b} className="border-t border-foreground/20 py-3">{b}</li>)}</ul></AccordionContent></AccordionItem>
        <AccordionItem value="ship" className="border-foreground/30"><AccordionTrigger className="py-6 text-xl font-semibold tracking-[-.02em] md:text-2xl">Delivery and returns</AccordionTrigger><AccordionContent className="max-w-[60ch] text-foreground/75">Free delivery in 3 to 4 working days. Send it back within 30 days for a full refund. Two-year warranty. This is a concept, so none of it is real.</AccordionContent></AccordionItem>
        <AccordionItem value="care" className="border-foreground/30"><AccordionTrigger className="py-6 text-xl font-semibold tracking-[-.02em] md:text-2xl">Care and calibration</AccordionTrigger><AccordionContent className="max-w-[60ch] text-foreground/75">Wipe the pan with a damp cloth. Check it once a year against the 100 g weight in the box. Keep it on a level surface away from open windows.</AccordionContent></AccordionItem>
      </Accordion>
    </section>
  )
}
