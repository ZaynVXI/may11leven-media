# Accessibility — study and standards

Accessibility is part of quality. Minimal design and accessible design want the same things: clear hierarchy, readable type, honest contrast, calm motion.

## The standard
- Build to WCAG 2.2 AA. WCAG 3 is still a working draft (latest update March 2026), so it isn't the target yet. Watch its contrast model (APCA-style) but don't design to it.
- European Accessibility Act: in force since 28 June 2025 for e-commerce, banking, booking/transport, e-books and similar consumer services sold to EU customers, including companies outside the EU. Exempt only if fewer than 10 staff AND under EUR 2m turnover. Standard: EN 301 549 (WCAG 2.1 AA now, moving to 2.2 AA). Needs an accessibility statement. Fines are set per country (Germany up to EUR 100k).
- Selling point for clients: EU shop/booking clients need it by law; African and Gulf clients selling to Europe need it too. We build it in from day one, never as a bolt-on.

## Our rules (designers)
- Contrast: body and small text at least 4.5:1; large text (24px+, or 19px+ bold) and icons, borders of controls and focus rings at least 3:1.
- Hierarchy by opacity, with a floor: muted text no lighter than ink at about 62% on light backgrounds, or paper at about 50% on dark. Below that, only for decoration, never for words people need.
- Colour is never the only signal: errors get text and an icon, selected states get weight or a mark, not just a colour change.
- Type: body 16-17px on web (never under 14px), line height about 1.5, line length 45-75 characters. Left-aligned body copy.
- Touch targets at least 44x44 px; WCAG 2.2 minimum is 24x24 with spacing.
- Focus: visible focus ring on everything clickable (2px, offset, 3:1). Never remove outlines without a replacement.
- Motion: respect prefers-reduced-motion (cross-fade instead of slides/springs); nothing flashes more than 3 times a second; anything that moves for over 5 s can be paused.
- Glass layers: keep text legible; respect prefers-reduced-transparency (solid fallback).

## Our rules (build)
- Semantic HTML first: header, nav, main, footer, h1-h6 in order, button for actions, a for links, label for every input. ARIA only as a fallback.
- lang attribute, descriptive page titles, alt text on meaningful images (alt="" on decorative ones), icon buttons get aria-label.
- Forms: visible labels (not placeholders), autocomplete attributes, errors described in text next to the field, status messages in an aria-live region.
- Keyboard: everything reachable with Tab in reading order, Escape closes dialogs, focus trapped in modals and returned on close, a skip link.
- Layout reflows at 320px width and survives 200% text zoom (rem/em spacing).
- Video on sites: captions; no autoplay with sound.
- Test before handover: axe-core or pa11y run (free), keyboard-only pass, a screen reader pass (VoiceOver or NVDA), contrast check of every token pair. Publish an accessibility statement for EU-facing clients.

## Our rules (social)
- Reels: burned-in captions/on-screen text big enough (48-60px+ on a 1080 canvas), strong contrast, inside the middle safe zone, each block held 2-4 s.
- Add alt text to image posts and reel covers where the tool allows (Instagram app: Advanced settings, Write alt text).
- Hashtags in CamelCase (#BrandIdentity) so screen readers read them properly.
- No flashing; text not baked into busy photo areas without a shade band.

## Self-check on our recent work
- Imisozi muted grey #8A837A: 3.24:1 on paper and 2.88:1 on tile. Fails for small text. Fix: #6A635A (5.13:1 paper, 4.56:1 tile).
- ata reel MID #78746E on paper: 4.04:1. Fails for small labels; fine for 24px+ headings. Use about #6A665F for small text.
- Imisozi hairlines #DCD5CA: 1.26:1. Fine as decorative dividers, but never as the only edge of a button or input (needs 3:1).
- Ink on paper (14.95:1), closing-card grey on ink (5.46:1), MoMo button (5.74:1) and the stock pill (7.61:1) pass.

## Free tools
axe-core / @axe-core/playwright, pa11y, Lighthouse, WebAIM contrast checker, VoiceOver (Mac/iOS), NVDA (Windows), TalkBack (Android). Local references: the design-skills accessibility-audit skill and the design-superpowers accessibility knowledge file.

Sources: W3C WAI (WCAG 3 draft, March 2026), testparty.ai EAA checklist, OpusClip reels captions guide.

## Pass on all scheduled posts (done)
- Tool: brand/code/a11y (Pillow hook + HTML audit). 7 posts fixed: brand clinic, barber app, three-lights reel, Inzu, Bathu, ata reel, Imisozi.
- Fixed: muted greys and faded list items below 4.5:1; white labels over light photo areas; labels on clay/moss/gum swatches; text under 20 px on posts (24 px on reels); Imisozi site grey #8A837A to #6A635A and labels 10-11 px to 12 px; Inzu booking button clay to #9E5532.
- Reels: three-lights labels moved out of Instagram's bottom caption zone; stronger shade bands so white text stays white over bright shots (fix photos with shade, not by recolouring text).
- Every post now has alt text per slide and CamelCase hashtags.
- Lessons: measure the bulk of the background, not thin borders of the same colour; component boxes must size from the actual font size.

## Lesson: alt text for a data graphic (WCAG 1.1.1, nightingaledvs.com)
- A chart's alt text says three things: the chart type, what it measures, and the point it makes. The source link goes in the caption, not in the alt text.
- Applied to the Zanzibar tile: "Timeline chart from 0 to 12 seconds of how long independent Zanzibar hotel websites take to show their main content on a mid-range phone. The median is 9.6 seconds, well past Google's poor line at 4 seconds. The first thing appears at 3.5 seconds."
- Contrast: webaudit on the tile returned no failures (grey #8F8F8F: 6.1:1 on #0B0B0B; on the #161616 zone 5.6:1, checked by hand because the audit reads the page background, not the zone; smallest text 20 px). The infrared line is never the only carrier: the 9.6 s value is also written as text.

## Lesson: target size, WCAG 2.2 SC 2.5.8 (getstark.co, deque)
- AA minimum is a 24x24 CSS-px target, OR a target smaller than that with enough space that a 24px circle centred on it doesn't overlap a neighbour's circle. Exceptions: inline links in a sentence, an equivalent larger control elsewhere on the page, and where a platform convention sets the size. Native iOS/Android still expect 44x44pt / 48x48dp, which is the stronger bar we design to.
- Applied to Mita: the amount chips were 44px tall but sat in a 4-up row - at 390px wide that's ~86px each with 8px gaps, so both the 24px-circle spacing rule and the 44pt native bar pass. The four nav tabs are 64px wide boxes, well clear. The "Why units vary" link is an inline text link, so it's exempt from the 24px rule but still sits on its own 44px row. Checked: webaudit returns 0 contrast failures; ink on the green block is 11.4:1 by hand (the audit reads the page ground, not the coloured block).

## Lesson: hierarchy by opacity still has to pass contrast (WCAG 1.4.3 and 1.4.1)
- Studio grids fade the items that aren't selected (Holographik's price ladder, our opacity list reel). On a web page those faded items are still content a buyer reads, so they must pass 4.5:1 (small text) or 3:1 (24 px+ regular). And if "faded" means "sold", the fade alone breaks 1.4.1 (colour or tone can't be the only carrier of meaning).
- Applied to Ikiyaga: the first build used 0.62 ink for sold/reserved rows (4.3:1) and 0.30 for their prices (1.85:1); webaudit flagged 12 lines. Fix: meta text at 0.72 (5.9:1 on #E8EDF0), prices at 0.55 (3.5:1, 26 px so the 3:1 floor applies), the word "Sold" or "Reserved" written in every row, and sold prices struck through. The selected row says "Available, selected" in text and has aria-current. Re-run: 0 failures. The photo credit moved off the photo onto a solid strip (it read 1.1:1 on the grass).

## Lesson: states need 3:1 too, and a hold is never the only way (WCAG 1.4.11 and 2.5.1)
- 1.4.11 Non-text Contrast: the parts you need to see to use a control (a button's edge, a progress ring, a selected state, a check icon) need 3:1 against what's next to them. A dark-on-dark outline button that's only a hairline often fails.
- Hold-to-confirm and swipe-to-pay look calm but are gestures; 2.5.1 Pointer Gestures (and plain usability) says the same action must work with a single tap. Hakikisha's own redesign went from "dial 1 within 15 seconds" to a plain Yes or No.
- Applied to Tuma (practice): "Not them" border is 3.2:1 against its track; "Yes, send" fill is 7.0:1 against the track and its label 8.3:1; the sent check and the stopped cross carry a word beside them ("Sent", "Not sent") so the icon is never the only signal (1.4.1). Grey text is 7.8:1 on the card and at least 6.7:1 on the brightest part of the aura, measured on a render with the text hidden. No hold or swipe: two taps of equal size.

## Lesson: a consent notice must not hide the focused control (WCAG 2.2 SC 2.4.11, AA)
- Text: "When a user interface component receives keyboard focus, the component is not entirely hidden due to author-created content." W3C's Understanding page names cookie banners: sticky content that entirely covers a focused component fails. Ways to pass: make it modal so it's answered first, keep it out of the content's way with scroll padding (technique C43), or close it when focus leaves. Failure F110 is a sticky header or footer hiding the focused element. (w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum)
- Applied to Miwa: the first draft had a sticky cookie bar across the bottom with only "Accept" (it would cover the add button and the last menu rows as you tab and scroll, and it offered no way to refuse). The final puts the notice in the page flow as a band at the top of the drink panel, with "No thanks" and "Yes, count" both 124 x 48 px (clear of the 24 px target rule), and `scroll-padding-top` set for the header. Checked with Playwright: tabbed through every control and tested what sits on top of each focused element: 0 obscured. Our own contrast pass over every text node returned 0 failures; the lowest is the quiet grey #5F564A at 6.4:1 on the pulp ground. The menu rows became a listbox with `aria-selected`, so the selected drink is announced, not just shown.

## Lesson: a state shown only by a pale fill fails non-text contrast (WCAG 1.4.11 and 1.4.1)
- 1.4.11 asks 3:1 for the parts of a control needed to understand its state. In the first coach seat picker, "taken" seats were a pale fill (#D9D6CD) on paper (#F1EFE8): 1.26:1. Free seats had an ink border (16.3:1), so taken and free differed only by a fill most people with low vision can't see. Source: w3.org/WAI/WCAG22/Understanding/non-text-contrast.
- Applied: taken seats keep the pale fill and get a diagonal stroke in #6F6C65 (3.6:1 on the fill, 4.6:1 on the paper), the same mark in the legend; your seats are filled accent (#A63E25, 5.5:1 on paper) and carry their letter in white (6.3:1), so colour is never the only signal (1.4.1). Each seat has an aria-label ("Seat 9A, yours"); seats are 40 px tall, clear of the 24 px target size. Contrast computed with our own WCAG formula script (no /home/claude/a11y or webaudit this session).

## Lesson: a value that changes on its own must not move faster than people can read (WCAG 2.2.2 and 2.3.3)
- 2.2.2 Pause, Stop, Hide (A): content that moves or updates automatically, starts with the page and runs longer than 5 seconds needs a way to pause, stop or hide it, unless it's essential. Auto-updating data counts. 2.3.3 Animation from Interactions (AAA) asks that motion can be turned off. Apple's 2026 Design Awards gave the Inclusivity award to apps built around Dynamic Type and high contrast (apple.com/newsroom, June 2026), so this is a judged quality, not a footnote.
- Applied to the Mita widgets: the widget values only change when the meter reading changes (once per refresh, never on a loop); the 8 s loop exists only in the practice reel. On the phone, the swap honours Reduce Motion (the value replaces in place with no rise), and the sentence is the accessible label of the whole widget ("About 4 days of power left at your usual 3.1 kWh a day. Top up before Sunday night."), so VoiceOver reads the answer, not "12.4".
- Contrast checked with our own WCAG script: grey words #9A9A92 on the tile #1F201C 5.8:1, lit values #F4F3EE 14.8:1, ink on the LCD green 11.4:1, taxes swatch #8E8E86 5.0:1 (non-text 3:1 met), caption grey on Bone 5.3:1.

## Lesson: a result that appears after you type must be announced, and not by colour alone (WCAG 4.1.3, 1.4.1, 1.1.1)
- **The rule:** when a page answers an input without moving focus (a fit check, a price that updates, a delivery date), screen reader users hear nothing unless the answer sits in a live region. WCAG 2.2 SC 4.1.3 Status Messages (AA) asks that such messages can be presented by assistive tech without receiving focus: `role="status"` (polite) is the usual tool. The answer must not rely on a red or green fill (1.4.1), and a drawing that carries the answer needs a text alternative that says the same thing (1.1.1).
- **Applied to Sebule:** the door width input has a visible label and the unit inside its accessible name ("Your door width, in centimetres"); the result line ("Goes through on its back, 4 cm to spare") is a `role="status"` region that updates as you type; "fits" and "too tight" are words, and the accent colour only marks the door line, never the state; the scale drawing is an SVG with a `<title>` that repeats the sum. Reduced motion: the profile jumps to its place instead of sliding.

## Lesson: the field's edge is part of the control, a card's edge is not (WCAG 1.4.11)
- **The rule:** SC 1.4.11 Non-text Contrast (AA) asks for 3:1 against neighbouring colours for the visual information needed to identify a user interface component. A text field with no fill is identified only by its border, so the border has to reach 3:1. A card or panel border that only groups content is not a component, so it is exempt. Keep it soft, but don't let the same soft line draw a control.
- **Applied to Ikaze desk:** the source cards keep a 1.42:1 hairline (#CBC6BB on #ECEAE4) because they're groups. The "Ask a test question" field was drawn with the same line, so it failed. Its border is now #86817A, 3.54:1 on the paper column. "Run again" was mono text that looked like a label; it now has its own 3.2:1 outline, so it reads as a button. Text contrast was checked by script: secondary grey 5.6:1 on ash, clay labels 5.5:1 on the clay wash, light text on the agent card 8.3:1.
- **Inclusive design, same screen:** every agent reply is labelled "Ikaze desk · automated" in text, not only by a colour or an icon, so a guest always knows when a machine is answering.

## Lesson: a choice of plans is a radio group, and "selected" needs more than colour (WCAG 1.3.1, 1.4.1, 1.4.11, 2.5.8, 4.1.3)
- **The rule:** plan cards that look like buttons are often built as divs with a click handler, so a keyboard and a screen reader can't tell they're one choice among three. Use real radio inputs in a fieldset with a legend (1.3.1 Info and Relationships), arrow keys move between them for free. Show the selected plan with a shape change, not only a colour (1.4.1): a filled dot and a heavier border. The radio ring is the part that identifies the control, so it needs 3:1 (1.4.11); the card's hairline is grouping and doesn't. Each target at least 24 by 24 px (2.5.8, AA); we use 44 px. A result that changes when the input changes goes in a polite live region (4.1.3).
- **Applied to Akazi's plan sheet:** two fieldsets (days a week, plan) with hidden legends; the day digits are 44 px labels with accessible names ("2 days a week"); selected day is a raised paper tile, selected plan has an ink border and a filled dot; radio ring #8F857A on paper is 3.13:1, the 1.35:1 card hairline only groups; the answer sentence is `role="status"`; the "Cheapest for you" tag is `aria-hidden` because the sentence already says which plan is cheapest. Checked: arrow keys move the day choice and the sentence updates (Playwright); no horizontal scroll at 320 px; text contrast by our own WCAG script: secondary #5E554C on paper 6.31:1, oak #8A4E22 on paper 5.69:1, tag oak on its wash 5.19:1, button text 16.1:1. Reduced motion sets the duration and the number rise to zero.

## Lesson: text on a product is still text (WCAG 1.4.4, 1.3.1, 4.1.3, 2.3.3)
- **The rule:** when information lives on an object (a pack face, a label, a 3D model), it's easy to treat it as a picture: tiny type, no text in the page, and motion nobody can stop. Keep it real text in the DOM, so it resizes (1.4.4) and is read in order (1.3.1); set a floor of 11 px for anything a buyer must read on the object and 13 px for its body; announce the newly shown face in a polite live region (4.1.3); and give the turn a reduced-motion path with no rotation at all (2.3.3 is AAA, but it's cheap and right).
- **Applied to Isoko:** the four box faces are HTML; the tab list is a real `role="tablist"` with arrow keys, Home and End; the hidden faces are `aria-hidden`; the face that turns forward is read through a live region (checked in Playwright: two Arrow Down presses select "Where does it grow?" and the region reads it); the first draft had 9.5 px labels and notes on the box, now 11 px, with face body text at 13 px; under reduced motion the turn duration is 0 s (checked). Contrast by our own WCAG script: box text 7.95:1 on kraft, secondary text 6.12:1 on stone, idle questions 5.52:1, button text 6.26:1. The shaded side faces drop to about 4:1, but they're decorative glimpses and hidden from assistive tech.
- **Inclusive design, same screen:** on a phone the questions sit right under the box, so the thing that moves and the control that moves it are on screen together.

## Lesson: a swipe needs a button, and depth needs an edge (WCAG 2.2 SC 2.5.7 Dragging Movements, AA; 1.4.11)
- **The rule (w3.org/WAI/standards-guidelines/wcag/new-in-22):** "All functionality that uses a dragging movement for operation can be achieved by a single pointer without dragging." A carousel you can only swipe fails people who use a head pointer, a mouth stick, a tremor-steadied tap or switch access. Give every swipe a tap path (buttons) and a keyboard path (arrow keys).
- **Soft UI trap (1.4.11):** neumorphic controls show their edge with a light and a dark shadow only. Those shadows rarely reach 3:1 against the surface, so the control's boundary disappears for low-vision users. Keep the depth, add a 1 px edge that passes.
- **Applied to Bolt:** the cloth swatch swipes, and also has Previous and Next buttons (52 px targets) and Arrow Left and Right on the focused swatch; a polite live region reads "Bolt 15, Ochre leaf, 11 yards left" on each change (checked in Playwright: Arrow Right, then a Next click, then "Sold 1 yd" reads "1 yard left on Bolt 16", singular fixed after the first draft said "1 yards"). Edges measured with our WCAG script: #7F7972 on the material 3.39:1 and on the plate 3.12:1; muted text 5.53:1 and 6.01:1; ink 11.79:1; the button text 14.93:1. Focus ring 2 px ink on every control. Tab order: Sold, swatch, Previous, Next, Add photo, Post to Status.

## Lesson: a state must be said in words, not only in colour, and the change must be announced (WCAG 1.4.1, 4.1.3, 1.3.1)
- **The rule:** 1.4.1 Use of Color: colour can't be the only way to show a state. 4.1.3 Status Messages: a change that happens without moving focus must reach a screen reader through a status role. 1.3.1: if the biggest number on screen is hidden from screen readers for styling, its meaning has to be in the text.
- **Applied to Zamu:** the room states (due out, cleaning, ready, stay-over) each have a colour, and also a word in every row and in the hero ("Due out, guest has left"). The stay-over dot is a ring, not a fill, so it differs by shape too. Pressing "Start room 214" updates a polite live region: "Room 214: Cleaning, started 11:02. Front desk can see you are in 214..." (checked in Playwright). The big "214" is aria-hidden, so the label reads "Next room 214" through a visually hidden span; the draft missed this and a screen reader heard "Next room" with no number.
- **Contrast, measured on the render with the text hidden:** white on the lightest part of each aura: clay 5.24, dusk 5.98, eucalyptus 5.30 (the draft's eucalyptus highlight was 3.44 and the clay highlight 4.43, both darkened). Muted text on linen 5.88; the Report button's edge 3.24 against the linen (1.4.11).

## Lesson: a label that appears on hover must be reachable, dismissible and on focus too (WCAG 1.4.13 Content on Hover or Focus, 2.5.8 Target Size, 4.1.2 Name, Role, Value)
- **The rule:** 1.4.13 (AA): extra content that appears on hover or focus must be dismissible without moving the pointer or focus (Esc), hoverable if it's pointer-triggered, and stay until dismissed or no longer relevant. 2.5.8 (AA): targets at least 24 by 24 CSS px. 4.1.2: an icon-only button still needs an accessible name and its state.
- **Applied to Pima:** every rail tool is a radio button with an aria-label ("Name a room") and aria-keyshortcuts ("R"); the visible label pill is aria-hidden so the name isn't read twice. The pill shows on hover and on keyboard focus, and Esc hides it (checked in Playwright: opacity 1 on focus, 0 after Esc). Tools are 68 px on desktop, 44 px on phones and 40 px at 320 px wide, all above 24. On touch screens the hover label is off (hover:none), so the tools rely on their icons and names; arrow keys move the selection and a polite live region says "Measure tool". The units switch is a radio group too.
- **Still to fix:** the tooltip isn't hoverable (pointer-events none), which is allowed only because it never covers anything you need; and on phones the plan's room labels scale down to about 7 px, so the canvas needs pinch-zoom before this is real.

## Lesson: the name a link speaks should start with the words it shows (WCAG 2.5.3 Label in Name, A; 2.4.4 Link Purpose)
- A row that is a whole link (a programme line, a product row) is tempting to "improve" with an aria-label written as a nicer sentence. But a voice-control user says what they see ("click Saba Strings"), and the label must contain that visible text; "Wed" said as "Wednesday" or "8,000" read as "8,000 francs" breaks the match.
- The fix is usually to delete the aria-label and let the visible text be the name, written so it reads well aloud: day, act, time, price, seats, description. Decorative arrows get aria-hidden.
- Applied to Inanga Room: the five programme rows lost their aria-labels; Playwright's accessibility snapshot now reads "Tonight · Wed Saba Strings 20:30 8,000 · 14 of 60 left Inanga and bass". Also checked: sold out is said in words ("Sold out · waitlist"), not only by the dashed border; nav links padded to 44 px tall (2.5.8); reduced motion sets every transition to 0 s.

## Lesson: colour must never be the only way to tell things apart (WCAG 2.2 SC 1.4.1 Use of Color, A)
- About 1 in 12 men and 1 in 200 women have a colour-vision deficiency; pink and orange, or green and gold, can look alike to them, and in bright morning sun anyone's colour reading drops. If the only difference between two items is colour, some people can't tell them apart.
- The rule: every colour that means something also has a word or a number beside it, and the meaning still works in greyscale. Contrast still counts: a part that carries meaning needs 3:1 against what's next to it (1.4.11).
- Applied to Paa Safaris (practice): each roof colour has a car number (01–07) and a plain name ("Manyara pink"); the guest's message gives the colour, the name and the door number in words; every roof is 3:1 or more against the sand body (lowest: Tarangire orange, 3.29:1), and white text on every roof is 4.5:1 or more (checked by script). What's still untested: a real colour-blind check of the seven roofs side by side (Tarangire and Manyara may be close for protanopes), and how the roof reads from 30 m in sun.

## Lesson: type the words in sentence case and let CSS make the capitals (WCAG 1.3.1 Info and Relationships, and screen-reader practice)
- **What:** some screen readers spell out words typed in capitals letter by letter, or read them as shouting, and capitals typed into the HTML can't be undone by a user's own style sheet. Set the text in sentence case and use `text-transform: uppercase` for the look. Long capitals also slow every reader, so keep them to labels of one to three words.
- **Applied today (Binyebwa):** the draft had the nav, the lede and the lid labels typed in capitals; the after has sentence-case nav and lede, and the lids' "groundnut" is typed in lower case and shown in capitals by CSS. The stand-in photo has alt text that says what is in it, and the label "Stand-in photo · a market heap" says it is not the client's own.

## Lesson: a slider must say its name, its value in words, and the result it changes (WCAG 4.1.2 Name, Role, Value; 4.1.3 Status Messages; 2.5.8 Target Size; 1.4.3 Contrast)
- **What:** a range input with no label reads as "slider, 12" with no unit and no meaning. Give it a visible `<label>`, an `aria-valuetext` that says the unit and what it means ("12 years, 48 percent yours"), and put the computed result in a polite live region so a screen reader hears the change. The thumb needs a 24 px target at least (ours is 28 px inside a 44 px tall input). Text on glass has no single background colour, so measure contrast against the pixels actually behind it, not the CSS colour.
- **Applied today (Urugo):** the draft's slider had no label at all and no focus ring; the after has "Years you live there" as its label, the value in words, the reading "After 12 years: 48.0% yours, RWF 14.4M" as `aria-live="polite"`, and a 2 px ink focus ring. Contrast was sampled from screenshots with the text hidden: every text 4.5:1 or more except the large clay numerals (3.6 to 3.8:1, which pass the 3:1 rule for large text); the small clay "100,000" was darkened to #8A361E (5.1:1) and the footer set in ink after it measured 4.37:1 in the draft.

## Lesson: a social tile is an image of text, so the alt text and the caption must carry every word (WCAG 1.4.5 Images of Text, AA; 1.1.1 Non-text Content, A)
- **What:** 1.4.5 asks for real text instead of pictures of text, except where the presentation is essential (a logotype) or can be customised. A feed post is always a picture, so the words on it can't be resized, translated or read by a screen reader. The fix on social is to repeat them: the alt text says what the image shows and every word on it, and the caption carries the one fact as real text.
- **Applied today (Jahazi tile):** the SVG has a title ("A dhow's lateen sail in cream on a dusk sky, with "6:23" in large serif numerals...") and the post's alt text is written below with every word on the tile; the time is also in the caption draft. On the tile itself: all text measured at 7.1:1 or more (lowest is the muted handle on dusk), the numeral 13.8:1 on the sail, and the sun, the one colour, at 4.3:1 against the sky so it isn't lost.
## Lesson: accent text and quiet tracks need their own contrast check (WCAG 1.4.3, 1.4.11, 2.5.8)
- W3C 2.5.8 Target Size (Minimum, AA): 24 x 24 CSS px, or a smaller target whose 24 px circle does not touch a neighbour's. (Read on the W3C Understanding page.) 2.4.11 Focus Not Obscured could not be fetched this run, so its wording is unverified here.
- Applied to the chama screen (measured with a script): accent #B5472A on #EFE9DF was 4.46:1 at 14 px, just under 4.5, so it went to #A53D21 (5.29:1). The progress track #C9C0B0 was 1.49:1, so it went to #8E8676 (2.99:1, a hair under 3:1 by rounding; treat as to-fix next). Button 56 px, rows 48 px, focus ring 3 px, motion off under prefers-reduced-motion.

## Looping motion needs a way to stop (WCAG 2.2.2, applied to Matofali)
- Any moving content that starts on its own, lasts more than five seconds and sits beside other content needs a way to pause, stop or hide it (SC 2.2.2, level A). Our 8 s order-tracker loop is a social video, where the platform gives the controls; the same loop on a web page needs a visible Pause button.
- Also: honour `prefers-reduced-motion` (Matofali shows the finished state, no spring and no counter), keep the counter's end value as real text so a screen reader reads "1,200", and do not use the counting number as the only way to learn the status (the status line says "Delivered to site" in words).
- Contrast on a photo: the audit tool reads the page ground, not the card, so we hand-checked white on clay 5.8:1, bone on umber 12.1:1, muted on bone 6.9:1.
