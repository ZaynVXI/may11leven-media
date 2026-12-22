import { useState } from "react"
import { Menu } from "lucide-react"
import { NavigationMenu, NavigationMenuItem, NavigationMenuLink, NavigationMenuList } from "@/components/ui/navigation-menu"
import { Sheet, SheetContent, SheetHeader, SheetTitle, SheetTrigger } from "@/components/ui/sheet"
import { Button } from "@/components/ui/button"
import { Ask } from "@/components/Ask"

const LINKS = [["Weigh", "#weigh"], ["Parts", "#parts"], ["Models", "#models"], ["Resolution", "#resolution"], ["Questions", "#faq"]]

export function Header() {
  const [open, setOpen] = useState(false)
  return (
    <header className="fixed inset-x-0 top-0 z-40 border-b border-foreground/15 bg-background/85 backdrop-blur-sm">
      <div className="mx-auto flex h-16 max-w-[1440px] items-center justify-between px-5 md:px-12">
        <a href="#top" className="text-xl font-semibold tracking-[-.04em]">Tare</a>
        <NavigationMenu className="hidden md:flex">
          <NavigationMenuList>
            {LINKS.map(([l, h]) => (
              <NavigationMenuItem key={l}><NavigationMenuLink href={h} className="mono rounded-sm px-3 py-2 hover:bg-secondary focus-visible:outline-2">{l}</NavigationMenuLink></NavigationMenuItem>
            ))}
          </NavigationMenuList>
        </NavigationMenu>
        <div className="flex items-center gap-2">
          <Ask trigger={<Button size="sm" className="hidden rounded-sm md:inline-flex">Ask for a first look</Button>} />
          <Sheet open={open} onOpenChange={setOpen}>
            <SheetTrigger render={<Button variant="ghost" size="icon" className="md:hidden" aria-label="Open menu" />}><Menu /></SheetTrigger>
            <SheetContent side="right" className="w-[80vw]">
              <SheetHeader><SheetTitle className="mono">Menu</SheetTitle></SheetHeader>
              <nav className="grid gap-1 px-4" aria-label="Main">
                {LINKS.map(([l, h]) => (<a key={l} href={h} onClick={() => setOpen(false)} className="border-b border-foreground/15 py-4 text-3xl font-semibold tracking-[-.03em]">{l}</a>))}
              </nav>
              <div className="px-4 pt-6"><Ask trigger={<Button className="w-full rounded-sm">Ask for a first look</Button>} /></div>
            </SheetContent>
          </Sheet>
        </div>
      </div>
    </header>
  )
}
