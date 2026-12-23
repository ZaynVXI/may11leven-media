import { useEffect, useState } from "react"
import { Menu } from "lucide-react"
import { Sheet, SheetContent, SheetHeader, SheetTitle, SheetTrigger } from "@/components/ui/sheet"
import { Button } from "@/components/ui/button"
import { useCart } from "@/lib/cart"
import { cn } from "@/lib/utils"

const LINKS = [["Product", "weigh"], ["How it works", "parts"], ["Resolution", "resolution"], ["Models", "compare"], ["Questions", "faq"]] as const

export function Header() {
  const [open, setOpen] = useState(false), [active, setActive] = useState<string>("weigh"), [scrolled, setScrolled] = useState(false)
  const { count, setOpen: openCart } = useCart()
  useEffect(() => {
    const on = () => setScrolled(scrollY > 40); on(); addEventListener("scroll", on, { passive: true })
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) setActive(e.target.id) }), { rootMargin: "-45% 0px -50% 0px" })
    LINKS.forEach(([, id]) => { const el = document.getElementById(id); if (el) io.observe(el) })
    return () => { removeEventListener("scroll", on); io.disconnect() }
  }, [])
  return (
    <header className={cn("fixed inset-x-0 top-0 z-40 transition-colors duration-200", scrolled ? "bg-background" : "bg-transparent")}>
      <div className="mx-auto flex h-[68px] max-w-[1440px] items-center justify-between px-5 md:px-10">
        <a href="#top" className="inline-flex min-h-11 min-w-11 items-center rounded-md text-[22px] font-semibold tracking-[-.05em] outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background" aria-label="Tare, home">Tare</a>
        <nav className="hidden items-center gap-0.5 rounded-[14px] bg-foreground p-1 md:flex" aria-label="Sections">
          {LINKS.map(([l, id]) => (
            <a key={id} href={"#" + id} aria-current={active === id ? "location" : undefined}
              className={cn("flex h-11 items-center rounded-[8px] px-3.5 text-[13px] font-medium text-background/70 outline-none transition-colors duration-150 hover:text-background focus-visible:ring-2 focus-visible:ring-background", active === id && "bg-background text-foreground hover:text-foreground")}>{l}</a>
          ))}
        </nav>
        <div className="flex items-center gap-1">
          <Button variant="ghost" size="sm" className="text-[13px]" onClick={() => openCart(true)} aria-label={`Cart, ${count} ${count === 1 ? "item" : "items"}`}>Cart <span className="tabular-nums" aria-hidden="true">({count})</span></Button>
          <Sheet open={open} onOpenChange={setOpen}>
            <SheetTrigger render={<Button variant="ghost" size="icon" className="md:hidden" aria-label="Open menu" />}><Menu /></SheetTrigger>
            <SheetContent side="right" className="w-[86vw] max-w-sm">
              <SheetHeader><SheetTitle className="text-[13px] font-medium text-muted-foreground">Menu</SheetTitle></SheetHeader>
              <nav className="grid px-4" aria-label="Main">
                {LINKS.map(([l, id]) => (<a key={id} href={"#" + id} onClick={() => setOpen(false)} className="flex min-h-14 items-center border-b border-foreground/15 text-3xl font-semibold tracking-[-.04em] active:bg-foreground/[.05]">{l}</a>))}
              </nav>
            </SheetContent>
          </Sheet>
        </div>
      </div>
    </header>
  )
}
