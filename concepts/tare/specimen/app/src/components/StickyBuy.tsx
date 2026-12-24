import { useEffect, useState } from "react"
import { Button } from "@/components/ui/button"
import { useCart } from "@/lib/cart"
import { MODELS, eur } from "@/lib/data"
import { cn } from "@/lib/utils"

/** Phone only: a buy bar that appears once the hero's own buy box has scrolled away. */
export function StickyBuy() {
  const [show, setShow] = useState(false)
  const { add, open } = useCart()
  const m = MODELS.find(x => x.id === "lab")!
  useEffect(() => {
    const hero = document.getElementById("weigh"), foot = document.querySelector("footer")
    if (!hero) return
    let heroOut = false, footIn = false
    const upd = () => setShow(heroOut && !footIn)
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.target === hero) heroOut = !e.isIntersecting; else footIn = e.isIntersecting; upd() }), { threshold: 0 })
    io.observe(hero); if (foot) io.observe(foot)
    return () => io.disconnect()
  }, [])
  return (
    <div className={cn("fixed inset-x-0 bottom-0 z-30 border-t border-foreground/15 bg-background px-5 pb-[max(12px,env(safe-area-inset-bottom))] pt-3 transition-transform duration-300 ease-out md:hidden", show && !open ? "translate-y-0" : "translate-y-full")} aria-hidden={!(show && !open)}>
      <div className="flex items-center justify-between gap-4"><div><p className="font-semibold tracking-[-.02em]">Tare {m.name}</p><p className="text-[13px] text-foreground/70 tabular-nums">{eur(m.price)} · concept price</p></div><Button tabIndex={show && !open ? 0 : -1} onClick={() => add("lab")}>Add to cart</Button></div>
    </div>
  )
}
