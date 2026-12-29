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
Kopetzki's oversized cropped wordmark, a reference studio's one card on real material with hairline guides and corner dots, a reference studio's large numerals with a unit mark.

## Material
Unsplash concrete photo by Artur Solarz (id FpwR-wfUhDA), graded to the palette.

## Checks actually run
Type check and production build; desktop and phone screenshots through the full scroll; interactions by script (Pear reading settles to 178.20 g, resolution 12.35 g and 12.3 g, tabs, accordion, dialog, mobile menu); no console errors; anti-slop on the rendered DOM: 0 occurrences, 9 advisories (row density, one icon-topped list); axe-core WCAG 2.2 A and AA: 0 violations on the hero view; add to cart updates the header count and opens the cart drawer.
## Not run
Real phone, Lighthouse or axe, numeric contrast check, interrupt-ui on the scroll sequence, frame budget on a mid-range phone, reduced-motion on this React build.
## Known gaps
Take-apart frames are 880 x 660 placeholders (sharp set still rendering). Model images are sharp 2000 px renders with feathered edges; the Pocket image is an upscaled earlier render. All specifications are invented and labelled concept.

## Round 2 (Dec 22, 10:30 PM): flat, type-led, against the mentors
Side-by-side with the reference studios Kopetzki and a reference studio found a store template with card shadows, glass blur, icon list, 3-up cards, slogan copy and a texture background. Rebuilt: flat bone ground, huge headline with the object overlapping it, small quiet controls (radius 10, 44 px high), no card shadows, no icons, plain copy, no texture except none. Objects re-rendered in soft studio light (seam line, printed label, softbox and strip light, smoked-to-clear glass), cropped and sized so Pocket, Bench and Lab are believable next to each other; take-apart frames re-rendered in the same light.
Checks run: axe-core WCAG 2.2 A and AA, 0 violations (whole page, desktop); pear reading settles to 178.20 g; resolution 12.35 g; add to cart updates header; tsc and build; anti-slop 0 occurrences, 4 density advisories; no console errors; phone screenshots.
Not run: real phone, Lighthouse, frame rate on a mid-range phone, reduced-motion on this build, interrupt-ui.

## Round 3 (Dec 22, 10:50 PM): finishing
Entrance motion (headline lines rise, object pulls into focus, reading and controls rise; transform, opacity and one 0.7 s blur; off for reduced motion), favicon, meta and Open Graph tags, robots.txt, subset woff2 fonts (582 KB TTF down to 27 KB), responsive hero images with preload, scroll scene code-split and its frames loaded only near the viewport.
Lighthouse (mobile, throttled, production build): performance 92, accessibility 100, best practices 100, SEO 100; LCP 3.3 s, CLS 0, TBT 40 ms. Before the work: performance 69, LCP 8.1 s.
Also run: axe 0 violations, keyboard order (skip link, logo, five nav links, cart, then the page), reduced motion shows the settled state, cart and pear reading, no console errors.
Not run: real phone, frame rate on a mid-range phone, VoiceOver or NVDA pass.

## Round 4 (Dec 23, 8:30 AM): product depth and phone pass, from Eleven's directives
Added: quantity stepper in the buy box, a Details section (specifications, in the box, delivery and returns, care and calibration; all labelled concept), exact numbers in the copy (about 0.25 s to settle, 78 mm glass shield, 304 steel), per-model dimensions, weight, materials, power, repeatability and warranty, a phone-only sticky buy bar that appears after the hero and hides near the footer, parts list moved clear of the sticky bar.
Lighthouse mobile after removing the entrance animation from the reading (the LCP element): performance 100 (two runs), LCP 0.8 s, TBT 50 to 60 ms (before: 92, 3.3 s). Accessibility 100, best practices 100, SEO 100 on the earlier run.
Also run: axe 0 violations, quantity 2 plus add gives 3 in the cart, no horizontal overflow at 390 px, no console errors.
Not done from Eleven's list: Lab object refine, detail crops and an in-use scene (needs Blender time), and the specimen-label device on every section (declined on purpose: the mentors keep one device and empty space).

## Round 5 (Dec 23, 12:05 PM): new Blender set, one look for all three models
Lab, Bench and Pocket rebuilt in Blender from one script (concepts/tare/render/lab7.py on branch tare-renders): low machined aluminium base with a parting line, brushed steel pan with turning marks, thin glass shield on the Lab, recessed display and touch zones. Displays match the spec (Lab 0.00 and 178.20, Bench and Pocket 0.0). 16 take-apart frames (shield, pan, plate, load cell, board, base) replace the placeholders. Specs aligned to the models: Lab 152 x 152 x 78 mm, pan 100 mm; Bench 230 x 160 x 24 mm, pan 190 x 124 mm; Pocket 104 x 86 x 14 mm, pan 72 mm.
Copy humanized (FAQ, feature heading, care text). Checks run: tsc, build, axe WCAG 2.2 A and AA 0 violations, Lighthouse mobile 100 / 100 / 100 / 100 (LCP 0.8 s, CLS 0, TBT 60 ms), pear reading 178.2 g, no horizontal overflow at 390 px, no console errors.
Not run: real phone, VoiceOver, frame rate on a mid-range phone, reduced motion on this build.
Known: the Lab shield still reads a little floaty (grounding proof from Eleven pending).

## Round 6 (Dec 23, 2:50 PM): Eleven's QA fixes
Scored 7.8 by Eleven on captures. Fixed: Pocket and Bench now pictured in the compare table and phone cards, to scale (104, 152, 230 mm); take-apart canvas larger; hero stacks on tablets under 1280 px so the reading and buy box sit together; Lab hero with the shield seated in channels (collars at the post feet).
Checks run: tsc, build, axe WCAG 2.2 A and AA, Lighthouse mobile, overflow at 1440, 1280, 1024, 820, 390. Clarified for Eleven: the "empty run" in full-page captures is the scroll-pin spacer; real scroll is pinned, reduced motion shows the end frame.
Not run: real phone, VoiceOver/NVDA, mid-range frame rate.

## Round 7 (Dec 23, 3:00 PM): premium posture
Zayn: "We're a premium brand so from now on only premium products." Concept prices raised to premium: Pocket 149, Bench 289, Lab 489 (euros, incl. VAT, invented). No discount or value framing anywhere on the page.
