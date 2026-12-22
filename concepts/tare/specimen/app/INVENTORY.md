# Tare site (React), build notes
Stack: Vite, React, TypeScript, Tailwind v4, shadcn/ui (Base UI flavour). Restyled to the Tare tokens in src/index.css (bone, ink, one LED accent, Inter Tight and Plex Mono, 4 px radius). No component ships in a library default look.

## Libraries and components taken
- shadcn/ui: Navigation Menu (header links), Sheet (mobile menu), Dialog + Input + Label (contact), Toggle Group (place on the pan, resolution), Tabs (models), Accordion (questions), Badge, Button, Sonner (toasts).
- Magic UI: NumberTicker (the resolution readout).
- React Bits: CountUp installed, not used (the settling number is custom, per Eleven's how-to). Licence MIT + Commons Clause, fine inside our own work.
- GSAP + ScrollTrigger (free core): pinned canvas image sequence for the take-apart, per Eleven's how-to (brand/learning/how-to/scroll-driven-tare-motion.md).
- Not used: Animate UI, Skiper UI, affectUI, BoardUI (no fit for this page).

## Rebuilt as a product page (Dec 22, 9:50 PM, after Zayn: "I need a real product design, not something that looks like a prototype")
Structure: concept-store bar, header with cart and scrollspy, hero buy box (model selector, price, place-on-the-pan chips, add to cart), feature cards, pinned take-apart, resolution card, comparison table (cards on phone), FAQ, footer with columns, working cart drawer (no checkout: it says so).
Design system: one Button spec (pill, 48 px default, 44 px small, 56 px large, hover to LED accent, 0.97 press, 2 px offset focus ring), toggle chips 44 px, inputs 48 px, cards radius 28 to 32 with a hairline ring and layered shadow, 8 pt spacing, one LED accent.

## Idea
A scale that shows its number only once it has stopped moving. The page behaves the same way: readings flicker while you scroll or choose an object, then lock.

## Mentor moves transformed, nothing copied
Kopetzki's oversized cropped wordmark, Lebedev's one card on real material with hairline guides and corner dots, Nuevo's large numerals with a unit mark.

## Material
Unsplash concrete photo by Artur Solarz (id FpwR-wfUhDA), graded to the palette.

## Checks actually run
Type check and production build; desktop and phone screenshots through the full scroll; interactions by script (Pear reading settles to 178.20 g, resolution 12.35 g and 12.3 g, tabs, accordion, dialog, mobile menu); no console errors; anti-slop on the rendered DOM: 0 occurrences, 9 advisories (row density, one icon-topped list); axe-core WCAG 2.2 A and AA: 0 violations on the hero view; add to cart updates the header count and opens the cart drawer.
## Not run
Real phone, Lighthouse or axe, numeric contrast check, interrupt-ui on the scroll sequence, frame budget on a mid-range phone, reduced-motion on this React build.
## Known gaps
Take-apart frames are 880 x 660 placeholders (sharp set still rendering). Model images are sharp 2000 px renders with feathered edges; the Pocket image is an upscaled earlier render. All specifications are invented and labelled concept.
