# Term v2: full carousel (concept)

8 slides in the a reference studio structure, our style:
1. Hero loop `s1-hero.mp4` (8 s): the phone lies top-down on a folded maroon school jumper, the same uniform maroon as the Form 2 card, under soft window light from the top left; the camera breathes in 2.5% and back. Knit: free Unsplash photo RZrVd3en1Dc, recoloured to maroon; phone body, shadows and light drawn by us (`hero_knit.py`). The screen wakes, Friday's KES 750 lands (21,550 to 22,300), the Fridays count drops 8 to 7, the family total moves 40,450 to 41,200, the Covered chip glows, the phone sleeps. Cover `s1-cover.jpg` (the frame at 3 s, after the money lands). Alt text: "A phone showing the Term app lies on a folded maroon school jumper."
2. Manifesto `s2.jpg`: what it does; grey line "Seven Fridays to go."; fanned cards in uniform colours; dashed "Add a child".
3. Split `s3.jpg`: Kenyan classroom (Unsplash, Hennie Stander, GhsQRlwb3sU, no faces) with "January arrives as one bill."; weekly plan card on ruled paper with a "Saved" pill.
4. Full screen `s4.jpg`: Form 2 detail: Term tabs (raised selection), locked card, Fridays strip, rules, recent saves.
5. Loop `s5-deposit.mp4` (7.2 s): the Form 2 pill opens into the card, an M-Pesa pill drops and merges, the amount rolls, the chip counts down, "+ 750" floats, the card folds back. Cover `s5-cover.jpg`.
6. Receipt `s6.jpg`: paid to the school, KES 0 charge, bursar's receipt received; Grade 5 covered chip.
7. Family `s7.jpg`: 89% donut (rounded segments, transitions.dev donut logic), legend rows.
8. Offer `s8.jpg`.

- Data checks: 21,550 + 750 = 22,300; 27,500 - 22,300 = 5,200; 5,200 / 750 = 6.9 -> 7 Fridays (before: 5,950 / 750 = 7.9 -> 8); 40,450 + 750 = 41,200; 41,200 / 46,400 = 88.8% -> 89%; bar widths 22,300/46,400 = 48%, 18,900/46,400 = 41%; progress 22,300/27,500 = 81.1% (before 78.4%).
- Details pass: nested radii (card 28/p18, tabs 20/p4 -> 16, receipt 40/p40 -> 16), tone-on-tone chips with ringed dots, ringed avatar dot, colour-tinted card shadows, dashed only for "Add a child", one icon stroke.
- Skills: product-research (RESEARCH.md from v1), design-styles (soft glass, ruled exercise book), ui-details, may11leven-transitions (number roll, text morph, donut), motion-learnings (loops end where they begin; screen wake/sleep as the loop's cause).
- QA: preflight pass (spelling warnings: colours, paybill, OCR). Every slide checked at 100%; +750 moved off the card label after the first check.
- Buffer: Instagram carousels may mix images and videos (up to 20; the first item sets the aspect ratio), per Buffer's help article.
