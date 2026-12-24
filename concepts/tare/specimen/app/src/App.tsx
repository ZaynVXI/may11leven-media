import { lazy, Suspense } from "react"
import { Header } from "@/components/Header"
import { Hero } from "@/sections/Hero"
import { Features } from "@/sections/Features"
import { Resolution } from "@/sections/Resolution"
import { Compare } from "@/sections/Compare"
import { Details } from "@/sections/Details"
import { StickyBuy } from "@/components/StickyBuy"
import { Faq } from "@/sections/Faq"
import { Footer } from "@/sections/Footer"
import { CartProvider } from "@/lib/cart"
import { CartDrawer } from "@/components/CartDrawer"
import { Toaster } from "@/components/ui/sonner"

const Scene = lazy(() => import("@/components/Scene").then(m => ({ default: m.Scene })))

export default function App() {
  return (
    <CartProvider>
      <div id="top">
        <a href="#main" className="sr-only focus:not-sr-only focus:absolute focus:left-2 focus:top-2 focus:z-50 focus:rounded-full focus:bg-background focus:p-3">Skip to content</a>
        <Header />
        <main id="main"><Hero /><Features /><Suspense fallback={<section id="parts" className="h-svh" aria-label="Loading" />}><Scene /></Suspense><Resolution /><Compare /><Details /><Faq /></main>
        <Footer /><StickyBuy /><CartDrawer /><Toaster />
      </div>
    </CartProvider>
  )
}
