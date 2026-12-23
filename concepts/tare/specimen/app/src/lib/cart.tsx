import { createContext, useContext, useMemo, useState, type ReactNode } from "react"
import { MODELS, type ModelId } from "@/lib/data"

type Line = { id: ModelId; qty: number }
type Cart = { lines: Line[]; open: boolean; setOpen: (o: boolean) => void; add: (id: ModelId, qty?: number) => void; setQty: (id: ModelId, q: number) => void; count: number; total: number }
const Ctx = createContext<Cart>(null!)
export const useCart = () => useContext(Ctx)
export function CartProvider({ children }: { children: ReactNode }) {
  const [lines, setLines] = useState<Line[]>([]), [open, setOpen] = useState(false)
  const v = useMemo<Cart>(() => ({
    lines, open, setOpen,
    add: (id, n = 1) => { setLines(l => l.some(x => x.id === id) ? l.map(x => x.id === id ? { ...x, qty: Math.min(9, x.qty + n) } : x) : [...l, { id, qty: Math.min(9, n) }]); setOpen(true) },
    setQty: (id, q) => setLines(l => q <= 0 ? l.filter(x => x.id !== id) : l.map(x => x.id === id ? { ...x, qty: Math.min(9, q) } : x)),
    count: lines.reduce((a, l) => a + l.qty, 0),
    total: lines.reduce((a, l) => a + l.qty * MODELS.find(m => m.id === l.id)!.price, 0),
  }), [lines, open])
  return <Ctx.Provider value={v}>{children}</Ctx.Provider>
}
