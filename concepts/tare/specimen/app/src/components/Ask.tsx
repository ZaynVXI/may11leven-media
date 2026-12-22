import { useState, type ReactElement } from "react"
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle, DialogTrigger } from "@/components/ui/dialog"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Button } from "@/components/ui/button"
import { toast } from "sonner"

const MAIL = "hello@may11levenlabs.com"
/** Contact dialog. It writes nothing anywhere: it opens the visitor's own email app. */
export function Ask({ trigger }: { trigger: ReactElement }) {
  const [site, setSite] = useState(""), [email, setEmail] = useState(""), [open, setOpen] = useState(false)
  const submit = (e: React.FormEvent) => {
    e.preventDefault()
    const body = `My website: ${site}\nMy email: ${email}\n\nI saw the Tare concept and would like a first look at my own site.`
    location.href = `mailto:${MAIL}?subject=${encodeURIComponent("A first look at my website")}&body=${encodeURIComponent(body)}`
    toast("Opening your email app", { description: "Nothing is sent from this page." }); setOpen(false)
  }
  return (
    <Dialog open={open} onOpenChange={setOpen}>
      <DialogTrigger render={trigger} />
      <DialogContent className="sm:max-w-md">
        <DialogHeader>
          <DialogTitle className="text-3xl font-semibold tracking-[-.04em]">Want a site like this?</DialogTitle>
          <DialogDescription>Tare is a concept by May11Leven Labs, not a real product. Send us your site and we will tell you the first thing we would change.</DialogDescription>
        </DialogHeader>
        <form onSubmit={submit} className="grid gap-4">
          <div className="grid gap-2"><Label htmlFor="site">Your website</Label><Input id="site" required placeholder="yourbusiness.com" value={site} onChange={e => setSite(e.target.value)} /></div>
          <div className="grid gap-2"><Label htmlFor="email">Your email</Label><Input id="email" type="email" required autoComplete="email" placeholder="you@yourbusiness.com" value={email} onChange={e => setEmail(e.target.value)} /></div>
          <div className="flex flex-wrap gap-2">
            <Button type="submit" className="rounded-sm">Open email</Button>
            <Button type="button" variant="outline" className="rounded-sm" onClick={() => { navigator.clipboard?.writeText(MAIL); toast("Copied", { description: MAIL }) }}>Copy address</Button>
          </div>
        </form>
      </DialogContent>
    </Dialog>
  )
}
