# Website design and building: what's current
## What juries reward
- Award winners combine three things: a specific art direction, directed motion and real-device speed. Sites that miss one of these tend to score in the mid-7s (hontran.dev)
- Static frames must work without motion, and motion has a "director": choreographed reveals and continuous transitions, not hard cuts or plain fades (hontran.dev)
- Penalised: 3D heroes that drop frames on mid-range Android, heavy pages (~9MB), templates with effects bolted on, missing reduced-motion paths (hontran.dev)
- Lovie Silver (Best Web Design, Aesthetic) went to a VFX studio site with time-of-day lighting and camera-move transitions (kota.co.uk)
- Webby categories to aim at: Best Home Page, Visual Design (Function and Aesthetic), Navigation/Structure, UX (webbyawards.com)
- Awwwards scoring is design ~40, usability ~30, creativity ~20, content ~10, plus a separate Developer Award (awwwards.com)
## Platform and tools
- Now Baseline: scroll-driven animations (animation-timeline: scroll()/view()), @starting-style entry animations, relative colour oklch(from …), @scope (modern-css.com)
- New and usable: contrast-color() for auto-accessible text, shape() responsive clip-paths, sibling-index() for CSS-only stagger, field-sizing: content, :open (modern-css.com)
- Still rolling out (use only with fallbacks): cross-document view transitions (no Firefox), grid lanes/masonry, gap decorations, @mixin (modern-css.com)
- GSAP is 100% free for commercial use, including SplitText, ScrollSmoother, MorphSVG and DrawSVG (unpkg.com/gsap)
- Framer 3.0 adds in-canvas AI agents, branching, and external agents (Claude Code, Codex, Cursor) (alternativeto.net)
## What's NOT working
- AI-built sameness: indigo gradients, Inter, light grey, rounded cards with faint shadows, three-icon feature grids, gradient hero text (dev.to)
- Fix: name the palette in hex, pick the typeface, describe the layout, and work from a reference or design system (dev.to)
## Market angles
- UAE: bilingual done properly. Design for Arabic from the start, use logical CSS properties, /en/ and /ar/ folders with hreflang, Arabic fonts (IBM Plex Sans Arabic, Tajawal, Cairo), a visible language switcher, and WhatsApp CTAs in both languages (element8.ae)
- Africa: WhatsApp Business Platform service replies inside the 24h window are now billable; in Nigeria that's about $0.01 per utility message and $0.06 per marketing message (msmeafricaonline.com)
- Africa, what that means: the website has to answer questions, show prices and take bookings itself, so fewer chats are needed (msmeafricaonline.com)
- Holographik DeepBook (Awwwards SOTD): black + one blue, isometric 3D icons, monitors in a dark room for the reveal; celebrate awards with a collage post (behance.net/Holographik)
## How we use it
- Every concept: one art-direction idea that works as a still, then motion layered on. Test at 4x CPU throttle on a 390 mobile; hold 60fps or cut the 3D.
- Use native CSS first (scroll-driven reveals, @starting-style, sibling-index stagger); bring in GSAP/Lenis only for choreography CSS can't do. Always ship a prefers-reduced-motion path.
- Before shipping, run a sameness check: no indigo, no Inter default, no 3-card icon grid. Name the hex palette and typeface in every brief.
- Page transitions should feel like camera moves (continuous), never hard cuts. Use same-document View Transitions where possible.
- UAE pitches: bilingual EN/AR built RTL-first, shown side by side in the reel (mirror moment).
- Africa pitches: "a site that answers before WhatsApp has to", with FAQ, prices, booking and order status on-page. Sell it as cutting message costs.
- Build every concept as real HTML, record a scroll reel and a flow prototype; mockups only through the preflight.
## Tools
- GSAP official agent skills (MIT): `npx skills add https://github.com/greensock/gsap-skills` (core, timeline, scrolltrigger, plugins, performance)
- Already vendored: brand/tools/ui-skills, brand/tools/ui-ux-pro-max

## Holographik CoMinVi lessons (web)
- Industry sites can be premium: one cinematic 3D hero, then calm white cards. Dark for drama, white for reading.
- Turn the client's product into the interface: a mineral list that swaps a 3D rock; clients as a wheel picker; operations on a dark map with one lit region.
- Numbers as design: big figure + mono caption + tiny line icon, hairline above.
- Section system: boxed index (S.01) + black pill label; same everywhere, so it feels engineered.
- Photo-filled headline type for the story section.

## Satto lessons (web templates)
- Index-first portfolio: a numbered table (Num, Project, Client, Role, Year) where hovering a row floats its image; active row inverted black.
- Header as a grid of small cells (page name, studio ©, email, nav) instead of a classic navbar.
- Present sites as a stacked pair of screens on a blurred photo from the same project.

## Deep dive: the price-first property site (Wed)
What the category does: almost every developer site hides the unit price ("From X, check brochure", "call for price"). Of ten top real-estate sites reviewed by toimi.pro, only 111 West 57th had a unit selector with a stated price range; Airbnb's upfront total price is the trust move the rest of the web learned from.
- Africa (Kigali, Nairobi, Dar, Kampala): buyers include the diaspora, who browse at night from Europe and the Gulf with nobody to call. A Kigali listing like The ONE Residence (Kimihurura) shows only "From 374,000,000 RWF" and a 30% deposit. Angle: a developer site that lists every unit with price, size, floor and status, plus the deposit and handover split in RWF, works on a mid-range phone and has a Kinyarwanda / Swahili toggle in the nav, not the footer. Practice piece today: Ikiyaga.
- The Gulf: bilingual EN/AR is the baseline. From element8.ae: mirror navigation, arrows, sliders and forms with CSS logical properties (inline-start/end); keep Western Arabic numerals (1, 2, 3) for prices and phone numbers and never mix systems on one page; give Arabic more line-height and never track it (it disconnects joined letters); use fonts built for Arabic (IBM Plex Sans Arabic is already in our library); the language switch is visible, one click from anywhere, and remembered, never guessed from IP. Angle: the same price ladder, mirrored, with the price column on the left in Arabic.
- Rest of the world: the 2026 trend reports agree on minimal copy and "TL;DR" first screens (Webflow: Ruul, Flabbergast) and warn against bento grids for single-message pages (Orbix). Angle: sell price transparency as the design idea itself, the way Compass leaves colour to the photos and Airbnb leads with the total.
- Build notes: list as an ordered list (not a table of pills); status as text plus tone plus strike-through; tabular numerals; one selected row drives the detail strip; one CTA naming the unit ("Book a viewing of 5B").

## Deep dive: required notices as part of the design (Wed)
The parts of a site the law makes you show (cookie consent, age, delivery limits) are usually a template bar bolted on at the end. Today's view: design them as content, in the brand's voice, with refusing as easy as accepting.
- Africa: Kenya's Data Protection Act 2019 has no cookie-specific clause; a consent vendor's guide (flexyconsent.com, Kenya DPA guide) reads the ODPC's guidance as requiring a clear opt-in for non-essential cookies and a first-layer "reject" as prominent as "accept". That's a vendor's reading, so check the ODPC text before a client build. Nigeria has its own regime (NDPA 2023 and the GAID 2025 directive, ndpc.gov.ng); not read yet, read it before any Nigerian site. Angle: a Nairobi shop or hotel site whose notice says in one plain line what it keeps and why, with two equal buttons, and still works if you say no (Miwa practice piece).
- The Gulf: Saudi Arabia and the UAE both have a PDPL, and consent platforms now ship banners made for each (osano.com, "new Saudi Arabia, UAE banners"; cookieyes.com has an Arabic PDPL page). Angle: the notice in Arabic and English, mirrored with logical properties, the two buttons equal in both directions, and the language choice remembered.
- Rest of the world: WCAG 2.2 SC 2.4.11 fails any sticky banner that fully hides a focused control; scroll padding or keeping the notice in the page flow fixes it. Godly's feed shows the same idea from the craft side: small states like a security check or a badge are now worth a whole post. Angle: a "details" post of one notice done well, before and after.
- Build notes: notice in the page flow, never fixed over content; one sentence on what is kept, one question; "No thanks" and "Yes" the same size and weight of border; the site works fully after "No".

## Deep dive: the product page that answers "will it fit?" (Wed)
Furniture and other big objects sold online fail at the door, not at the checkout. The fix is a product page that does the measuring sum for the buyer and shows it as a drawing at true scale (practice: Sebule, brand/practice/wed-sebule-*.jpg).
- Africa: Nairobi listings round sizes to 0.1 m and mix up the names. MoKo's Jiji 2-seater gives "Width (back to front) 0.8M, Length (left to right) 1.6M" and no height; Mr Biggie gives 850 x 820 x 1856 mm (moko.co.ke). Most buying happens on a phone, so the check must work in one input at 390 px. Angle for Kigali and Dar too: rentals with narrow stairwells; the page should ask for the narrowest gap (door, stair turn or lift), not the room size. A short Swahili line ("Itapita mlangoni?") belongs beside the English, checked by a native speaker before any client use.
- The Gulf: tower living makes the lift the gap that matters. Angle: the same check with "lift door" and "lift depth" as the inputs, in Arabic and English with right-to-left layout tested; the delivery promise (lift booking, two-person carry) written into the result line rather than the small print. No Gulf-specific source read yet; research this before using it with a client.
- Rest of the world: retailers already publish this as PDFs and checklists (megafurniture.sg's "Will it fit the lift?" series per flat type, Costco's measuring-for-delivery guide, Barker and Stonehouse's "Will it fit?" page). The opportunity is to move the checklist into the product page as a live answer. Furniture Connect sells software against "missing dimensions" in supplier catalogues, so clean size data is also what AI shopping assistants will read.
- Build notes: sizes in mm or cm, never metres to one decimal; name the dimensions plainly (width, depth, height, legs off); the result is a sentence with the margin ("4 cm to spare") in a `role="status"` region; the drawing is generated from the same numbers, so it can't disagree with the text; reduced motion jumps instead of slides.

## Deep dive: the product page where the pack answers (Wed)
A buyer can't smell tea or hold a jar online. The page should let them ask the questions they'd ask in a shop, and answer from the product's own print, with the price never out of reach (practice: Isoko, brand/practice/wed-isoko-*.jpg).
- Africa: data is still expensive where it matters most. Broadband.co.uk's 2026 Mobile Data Price League (prices collected 6 to 10 July 2026, USD per GB, median SIM-only plan) puts Rwanda at $5.52 per GB (rank 229), Kenya $0.82, Tanzania $0.77, Uganda $0.53. A New Times headline claims Rwanda has the second-cheapest data in East Africa; it's undated and unread, so the conflict stays open. Angle: the product object is CSS or a small glTF, never a video; the Isoko page is 12.9 KB of HTML with no images (fonts load separately), so a buyer in Kigali can turn the box for the cost of a text message. Language: English plus a Kinyarwanda and French version written by a native speaker.
- The Gulf: GASTAT's 2026 ICT survey (Arab News, 1 Nov 2026) reports internet use by 99.6% of people aged 15 to 74 in Saudi Arabia, with mobile phones the most-used way online at 98.4% (laptops 13.9%). Deque's Saudi page (updated 25 Sep 2026) says the Digital Government Authority audits against WCAG 2.1 AA; it mentions an April 2026 deadline without detail, so check with the DGA before quoting it. Angle: in Arabic the page mirrors and the box turns the other way (the next face comes from the left), and the questions list reads right to left; test this rather than flipping the CSS blind.
- Rest of the world: the European Accessibility Act has applied since 28 June 2025 to e-commerce selling to EU consumers, including sellers outside the EU (Bird & Bird guide, info correct as of 8 Jan 2025, so pre-application). It asks for accessible sites and apps, accessible payment, information about the product's accessibility, and an accessibility statement. Angle: a Rwandan or Kenyan brand selling tea or coffee to Europe needs this on the product page, not later; the pack faces as real text, keyboard questions and an accessible checkout cover most of it.
- Build notes: one object, one key light, one turn token; the answer printed on the object and present as text; the price and "Add to bag" in a sticky bar on phones; no idle spin; under 100 KB before fonts.

## Deep dive: the programme is the homepage (Wed)
Venues, restaurants with live nights, galleries and conference hotels sell a time, not a place. The default site hides it: a video hero, an artist carousel, then "Events" two clicks down and the price inside a ticketing iframe. The answer to "can I go tonight?" should be the first screen.
- **The pattern:** the week as ruled rows, one sentence each (day, name, the answer slot, what it is); tonight carries the one accent; the header keeps the city, the live local time and "open till"; Book stays in reach (header on desktop, a bar on phones). Sold out is said in words, and the row offers the waitlist instead of disappearing. Practice: brand/code/practice/inanga/page.html.
- **Africa:** prices in the local currency per seat (RWF, KES, UGX, TZS) and the payment ways people actually use (MoMo, M-Pesa, Airtel Money, card, cash) on the first screen; the time is the local time, because visitors and diaspora book from abroad; how to get there in the city's terms ("six minutes by moto", the nearest landmark), since street addresses are new in Kigali and patchy in Nairobi; the page has to work on a low-cost Android over a weak connection, so type and vectors, no video.
- **The Gulf:** an Arabic version that mirrors the layout (the day label and the arrow swap sides; the slot reads right to left), prices in AED or SAR with VAT said; the week starts on Sunday in Saudi and Monday in the UAE, so the programme follows the local week; door policy and dress code are part of the answer slot; Ramadan programming changes times, so the slot is data, never typed into the design.
- **Rest of the world:** the venue programme competes with listings apps (Resident Advisor, DICE, Fever), so the site must win on directness: the same answer slot, a calendar export, and an llms.txt with the week so assistants quote real times and prices; accessibility (step-free, hearing loop) belongs in the room facts, not a footer page.

## Deep dive: the property site that computes your case before it asks your name (Wed)
Rent-to-own, shared ownership, off-plan instalments and mortgages are sold with a form first ("Register interest") and the numbers later. The visitor's real question is "how much would be mine, and when?", and the site can answer it in one control. Dwell (Awwwards Site of the Day, 19 Dec) puts "Build your home", a comparison table and a stats block before its sign-up; our Urugo practice does it with one slider.
- **The pattern:** one input the visitor knows (years, monthly budget, unit size); the result exact beside the control and big as the hero; a two-row table against renting or saving, with our row the one inverted; a footer that says what isn't counted (interest, price change, fees) and where the scheme comes from. The form comes after the number, prefilled with it.
- **Africa:** in Kigali, the Rwanda Housing Authority and the City of Kigali are securing land for rent-to-own homes (The New Times, Apr 2026); Nairobi has the Affordable Housing Programme and tenant-purchase schemes. Prices in RWF or KES, payments by MoMo or M-Pesa, the monthly figure first because that's how buyers budget, Kinyarwanda or Swahili one tap away, and a phone layout that fits the whole check on one screen.
- **The Gulf:** lease-to-own is sold as ijara (ijara muntahia bittamleek in Islamic finance), so the wording is "rent" and "profit rate", never "interest"; an Arabic version that mirrors the slider (minimum on the right); AED or SAR with service charges said; off-plan instalment plans (for example 60/40) shown as the input instead of years.
- **Rest of the world:** in the UK, shared ownership (buy a share, pay rent on the rest) and in the US, rent-to-own contracts both carry fees and conditions that must be shown next to the figure; the comparison table must include them or say they're left out; publish the calculator's rule as text (and in llms.txt) so assistants quote it correctly.
- **Build notes:** a native `<input type="range">` with label, value text and a live result; tabular numerals; one accent for the visitor's share; no chart unless there's more than one variable; under 600 KB with the photo.
