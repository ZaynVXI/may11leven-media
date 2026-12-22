# Tare specimen site, build notes
Direction: specimen (Zayn chose it). Idea: the scale is shown like a lab specimen on a real concrete plate, readings printed like a label, one number that settles when you stop scrolling.
Mentor moves transformed: Kopetzki oversized cropped wordmark, Lebedev one card on real material with hairline guides and corner dots, Nuevo numerals with a unit mark. No surface copied.
Material: Unsplash concrete photo (Artur Solarz, id FpwR-wfUhDA), graded to the palette.
Libraries and how-to used: GSAP ScrollTrigger (free core) for the pinned scroll sequence on canvas; Eleven's how-to notes in brand/learning/how-to/scroll-driven-tare-motion.md (canvas sequence, settling number with fixed-width tabular numerals, focus-pull reveal). React Bits CountUp not used (the settling number is custom).
Human touch: invented specimen label with odd values (205.43 g, 12.34 g, 178.2 g pear), real material, hairline plate guides; rule broken on purpose: wordmark cropped by the page edge.
Checks actually run: anti-slop (1 redundant-border flag unlocated, advisories: brand font Inter Tight, row density in the parts list), desktop and phone screenshots through the scroll, reduced-motion path, console errors none, keyboard tab reaches the email link.
Not run: real phone, Lighthouse or axe, numeric contrast check, interrupt-ui on the scroll sequence, frame budget on a mid-range phone.
Known gaps: frames are 880x660 placeholders; sharp re-render in progress (hero 2400 px, 20 take-apart frames at 1100 px). Specs are invented and labelled concept.
