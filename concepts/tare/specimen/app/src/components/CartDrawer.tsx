import { Minus, Plus, ShoppingBag } from "lucide-react"
import { Sheet, SheetContent, SheetDescription, SheetFooter, SheetHeader, SheetTitle } from "@/components/ui/sheet"
import { Button } from "@/components/ui/button"
import { useCart } from "@/lib/cart"
import { MODELS, eur } from "@/lib/data"
import { toast } from "sonner"

export function CartDrawer() {
  const { lines, open, setOpen, setQty, total } = useCart()
  return (
    <Sheet open={open} onOpenChange={setOpen}>
      <SheetContent side="right" className="flex w-[92vw] max-w-md flex-col gap-0 p-0">
        <SheetHeader className="border-b border-border p-6"><SheetTitle className="text-2xl font-semibold tracking-[-.03em]">Your cart</SheetTitle><SheetDescription>Concept store. Nothing here is for sale.</SheetDescription></SheetHeader>
        <div className="flex-1 overflow-y-auto overscroll-contain p-6">
          {lines.length === 0 ? (
            <div className="grid h-full place-items-center text-center"><div><ShoppingBag className="mx-auto size-8 text-muted-foreground" aria-hidden="true" /><p className="mt-4 text-lg font-semibold">Your cart is empty</p><p className="mt-1 text-muted-foreground">Pick a model and add it to see how checkout would feel.</p><Button className="mt-6" onClick={() => setOpen(false)}>Back to the scale</Button></div></div>
          ) : (
            <ul className="grid gap-4">{lines.map(l => { const m = MODELS.find(x => x.id === l.id)!; return (
              <li key={l.id} className="grid grid-cols-[88px_1fr] gap-4 rounded-2xl border border-border bg-card p-3">
                <div className="plate grid aspect-square place-items-center overflow-hidden rounded-xl"><img src={m.img} alt="" className="w-[130%] max-w-none" /></div>
                <div className="flex flex-col justify-between"><div className="flex items-start justify-between gap-2"><div><p className="font-semibold">Tare {m.name}</p><p className="text-[13px] mt-1 text-muted-foreground">{eur(m.price)}</p></div><p className="font-semibold tabular-nums">{eur(m.price * l.qty)}</p></div>
                  <div className="flex items-center gap-1" role="group" aria-label={`Quantity for Tare ${m.name}`}>
                    <Button variant="outline" size="icon" className="size-11" aria-label="Decrease quantity" onClick={() => setQty(l.id, l.qty - 1)}><Minus /></Button>
                    <span className="w-10 text-center font-semibold tabular-nums" aria-live="polite">{l.qty}</span>
                    <Button variant="outline" size="icon" className="size-11" aria-label="Increase quantity" onClick={() => setQty(l.id, l.qty + 1)}><Plus /></Button>
                  </div></div>
              </li>) })}</ul>
          )}
        </div>
        {lines.length > 0 && (
          <SheetFooter className="border-t border-border p-6">
            <div className="flex items-baseline justify-between"><span className="text-muted-foreground">Subtotal</span><span className="text-3xl font-semibold tracking-[-.03em] tabular-nums">{eur(total)}</span></div>
            <Button size="lg" className="w-full" onClick={() => toast("There is no checkout", { description: "Tare is a concept by May11Leven Labs. Nothing was ordered." })}>Checkout</Button>
            <p className="text-[13px] text-center text-muted-foreground">Concept, not a client</p>
          </SheetFooter>
        )}
      </SheetContent>
    </Sheet>
  )
}
