import { Header } from "@/components/Header"
import { Hero } from "@/sections/Hero"
import { Scene } from "@/components/Scene"
import { Models } from "@/sections/Models"
import { Resolution } from "@/sections/Resolution"
import { Faq } from "@/sections/Faq"
import { Ask } from "@/components/Ask"
import { Button } from "@/components/ui/button"
import { Toaster } from "@/components/ui/sonner"

export default function App() {
  return (
    <div id="top">
      <a href="#main" className="sr-only focus:not-sr-only focus:absolute focus:left-2 focus:top-2 focus:z-50 focus:bg-background focus:p-3">Skip to content</a>
      <Header />
      <main id="main"><Hero /><Scene /><Models /><Resolution /><Faq />
        <section className="dark bg-background px-5 py-24 text-foreground md:px-12" aria-labelledby="cta-h">
          <div className="mx-auto flex max-w-[1440px] flex-wrap items-end justify-between gap-8">
            <h2 id="cta-h" className="text-[clamp(48px,9vw,140px)] font-semibold leading-[.9] tracking-[-.045em]">Want a site<br />like this?</h2>
            <Ask trigger={<Button className="h-14 rounded-sm bg-foreground px-8 text-lg text-background hover:bg-[var(--led)] hover:text-black">Ask for a first look</Button>} />
          </div>
        </section>
      </main>
      <footer className="dark flex justify-between gap-4 border-t border-border bg-background px-5 py-5 text-muted-foreground md:px-12"><span className="mono">May11Leven Labs</span><span className="mono">Concept, not a client</span></footer>
      <Toaster />
    </div>
  )
}
