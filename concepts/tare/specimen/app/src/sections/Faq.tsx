import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion"
const Q = [
  ["How does it know it has stopped moving?", "It reads the load cell about 40 times a second. When ten readings in a row land within one count of each other, it shows the number. Until then you get a dash."],
  ["What does tare mean?", "It's the weight of the container. Put the empty bowl on the pan, press Tare, and the display goes to zero. After that you only weigh what you add."],
  ["Why wait for the number?", "Because a number that keeps changing isn't a measurement. If the pan is still moving, the display stays blank."],
  ["Can I buy one?", "No. Tare is a concept we made to show our work. The scale, its specs and every price on this page are invented."],
  ["Who made this site?", "May11Leven Labs, a small design and tech studio. If you want a site like this for your own business, write to hello@may11levenlabs.com."],
]
export function Faq() {
  return (
    <section id="faq" className="px-5 py-24 md:px-10 md:py-40" aria-labelledby="faq-h">
      <div className="mx-auto grid max-w-[1440px] gap-10 md:grid-cols-[4fr_6fr]">
        <div><h2 id="faq-h" className="max-w-[10ch] text-[clamp(36px,4.6vw,72px)] font-semibold leading-[.95] tracking-[-.045em]">Questions.</h2></div>
        <Accordion defaultValue={["q0"]}>
          {Q.map(([q, a], i) => (
            <AccordionItem key={q} value={"q" + i} className="border-foreground/30"><AccordionTrigger className="py-6 text-xl font-semibold tracking-[-.02em] md:text-2xl">{q}</AccordionTrigger><AccordionContent className="max-w-[60ch] text-base text-muted-foreground">{a}</AccordionContent></AccordionItem>
          ))}
        </Accordion>
      </div>
    </section>
  )
}
