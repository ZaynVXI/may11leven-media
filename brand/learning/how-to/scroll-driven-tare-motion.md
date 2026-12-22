---
name: scroll-driven-tare-motion
description: How to build four motion pieces for the Tare specimen site (scroll image sequence, settling number, focus-pull reveal, count-up), learned by Eleven from tutorials, saved by Claude.
---

# Four motion techniques (Eleven's how-to, Dec 22)

## 1. Scroll-driven image sequence
- Use canvas, not an img src swap and not scrubbed video.
- Export WebP frames; make a separate smaller set for phones. Preload every 8th frame first, then the rest at low priority. Draw only loaded frames, so the last frame stays and nothing flashes white.
- GSAP: tween a plain object {frame:0} to frameCount-1, snap:'frame', ease:'none', ScrollTrigger with pin and scrub, drawImage in onUpdate.
- A sticky stage plus a pin doubles the scroll space; pick one.
- Reduced motion: show one representative still, no scroll track.
- Sources: gsapvault.com/blog/scroll-image-sequence-tutorial, simonericci.eu/guide/gsap-scrolltrigger/en

## 2. A number that settles
- Fixed-width box with tabular-nums and min-width in ch, so nothing shifts.
- Value driven by scroll velocity: while scrolling, show flicker or offset values; on scroll end (debounce about 120 ms, or ScrollTrigger onScrubComplete) ease to the true value and lock.
- Never fake the final number. aria-live off during the flicker; the final value is in the DOM for screen readers.
- Reduced motion: show the true value at once.

## 3. Focus-pull reveal
- Blur needs paint, so keep it small and short and pair it with opacity and a slight scale or translateY (composited).
- blur(12px) scale(1.04) opacity .6 to blur(0) scale(1) opacity 1, about 600 ms.
- A full-viewport blur is heavy on phones; test on a mid-range phone.
- Reduced motion: sharp, opacity 1, no transform.
- Source: rationalgo.ai/resources/app-builder/ui-and-motion/blur-in-text-animation-with-ai

## 4. Count-up
- React Bits CountUp: adapt, never copy the surface. Licence is MIT with Commons Clause: fine inside a client or product site, not for reselling the component.
- For Tare, the velocity-driven settling number above beats a generic count-up.

## Libraries Eleven has that Claude may not
Untitled UI free React kit (MIT; PRO is paid, do not use), shadcn/ui and Radix (MIT), Base UI and React Aria (check licence per component), Motion and GSAP (free core, check plugin licence), Anime.js and Lottie (MIT). Starting points only; rebuild until the source is unrecognisable; licence gate before shipping.
