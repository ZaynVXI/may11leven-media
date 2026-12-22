import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion"
const Q = [
  ["How does it know it has stopped moving?", "It reads the load cell about 40 times a second. When ten readings in a row agree to within one count, it shows the number. Until then it shows a dash."],
  ["What does tare mean?", "It is the weight of the container. Put the empty bowl on the pan, press Tare, and the display goes to zero, so you weigh only what you add."],
  ["Why wait for the number?", "A number that jumps around is not a measurement. Tare would rather show nothing than show something wrong."],
  ["Can I buy one?", "No. Tare is a concept made by May11Leven Labs to show our work. The scale, its specifications and every figure here are invented."],
  ["Who made this site?", "May11Leven Labs, a design and technology studio. If you want a site like this for your own business, write to hello@may11levenlabs.com."],
]
export function Faq() {
  return (
    <section id="faq" className="px-5 py-24 md:px-12 md:py-32" aria-labelledby="faq-h">
      <div className="mx-auto grid max-w-[1440px] gap-10 md:grid-cols-[4fr_6fr]">
        <div><p className="mono">Questions</p><h2 id="faq-h" className="mt-4 text-[clamp(44px,6vw,96px)] font-semibold leading-[.92] tracking-[-.045em]">Asked, and answered.</h2></div>
        <Accordion defaultValue={["q0"]}>
          {Q.map(([q, a], i) => (
            <AccordionItem key={q} value={"q" + i} className="border-foreground/30"><AccordionTrigger className="py-6 text-xl font-semibold tracking-[-.02em] md:text-2xl">{q}</AccordionTrigger><AccordionContent className="max-w-[60ch] text-base text-muted-foreground">{a}</AccordionContent></AccordionItem>
          ))}
        </Accordion>
      </div>
    </section>
  )
}
