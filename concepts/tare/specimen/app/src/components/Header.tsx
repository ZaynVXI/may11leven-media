import { useEffect, useState } from "react"
import { Menu, ShoppingBag } from "lucide-react"
import { NavigationMenu, NavigationMenuItem, NavigationMenuLink, NavigationMenuList } from "@/components/ui/navigation-menu"
import { Sheet, SheetContent, SheetHeader, SheetTitle, SheetTrigger } from "@/components/ui/sheet"
import { Button } from "@/components/ui/button"
import { useCart } from "@/lib/cart"
import { cn } from "@/lib/utils"

const LINKS = [["Product", "weigh"], ["Parts", "parts"], ["Resolution", "resolution"], ["Compare", "compare"], ["Questions", "faq"]] as const

export function Header() {
  const [open, setOpen] = useState(false), [scrolled, setScrolled] = useState(false), [active, setActive] = useState<string>("weigh")
  const { count, setOpen: openCart } = useCart()
  useEffect(() => {
    const on = () => setScrolled(scrollY > 8); on(); addEventListener("scroll", on, { passive: true })
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) setActive(e.target.id) }), { rootMargin: "-45% 0px -50% 0px" })
    LINKS.forEach(([, id]) => { const el = document.getElementById(id); if (el) io.observe(el) })
    return () => { removeEventListener("scroll", on); io.disconnect() }
  }, [])
  return (
    <header className={cn("fixed inset-x-0 top-0 z-40 transition-[background-color,box-shadow] duration-200", scrolled ? "bg-background/90 shadow-[0_1px_0_0_rgba(20,18,19,.12)] backdrop-blur-md" : "bg-background")}>
      <div className="bg-foreground py-2 text-center text-background"><p className="mono text-[11px]">Concept store. Nothing here is for sale.</p></div>
      <div className="mx-auto grid h-[72px] max-w-[1440px] grid-cols-[auto_1fr_auto] items-center gap-6 px-5 md:px-12">
        <a href="#top" className="group inline-flex items-center gap-2 rounded-full py-2 text-[24px] font-semibold tracking-[-.045em] outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background" aria-label="Tare, home">
          Tare<span className="size-2.5 rounded-full bg-[var(--led)] ring-1 ring-foreground/40 transition-transform duration-200 group-hover:scale-125" aria-hidden="true" />
        </a>
        <NavigationMenu className="hidden justify-self-center md:flex" aria-label="Sections">
          <NavigationMenuList className="gap-1">
            {LINKS.map(([l, id]) => (
              <NavigationMenuItem key={id}>
                <NavigationMenuLink href={"#" + id} aria-current={active === id ? "location" : undefined}
                  className={cn("relative flex h-11 items-center rounded-full px-4 text-[15px] font-medium text-foreground/75 transition-colors duration-150 hover:bg-foreground/[.06] hover:text-foreground focus-visible:ring-2 focus-visible:ring-ring",
                    "after:absolute after:inset-x-4 after:bottom-2 after:h-[2px] after:origin-left after:scale-x-0 after:rounded-full after:bg-foreground after:transition-transform after:duration-200 after:ease-out",
                    active === id && "text-foreground after:scale-x-100")}>{l}</NavigationMenuLink>
              </NavigationMenuItem>
            ))}
          </NavigationMenuList>
        </NavigationMenu>
        <div className="flex items-center gap-2 justify-self-end">
          <Button variant="outline" size="sm" className="relative gap-2" onClick={() => openCart(true)} aria-label={`Cart, ${count} ${count === 1 ? "item" : "items"}`}>
            <ShoppingBag aria-hidden="true" /><span className="hidden sm:inline">Cart</span>
            <span className={cn("grid size-5 place-items-center rounded-full bg-foreground text-[11px] font-semibold tabular-nums text-background transition-transform", count ? "scale-100" : "scale-0 w-0")} aria-hidden="true">{count}</span>
          </Button>
          <Sheet open={open} onOpenChange={setOpen}>
            <SheetTrigger render={<Button variant="outline" size="icon" className="md:hidden" aria-label="Open menu" />}><Menu /></SheetTrigger>
            <SheetContent side="right" className="w-[86vw] max-w-sm">
              <SheetHeader><SheetTitle className="mono">Menu</SheetTitle></SheetHeader>
              <nav className="grid px-4" aria-label="Main">
                {LINKS.map(([l, id], i) => (<a key={id} href={"#" + id} onClick={() => setOpen(false)} className="flex min-h-14 items-center justify-between border-b border-foreground/15 text-3xl font-semibold tracking-[-.03em] active:bg-foreground/[.05]">{l}<span className="mono text-[11px] text-muted-foreground">0{i + 1}</span></a>))}
              </nav>
            </SheetContent>
          </Sheet>
        </div>
      </div>
    </header>
  )
}
