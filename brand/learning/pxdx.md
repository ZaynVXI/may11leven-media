---
name: pxdx
description: Daily study notes on Pixie and Dixie (PXDX, @pxdx.baddies), our first mentor. One heading per piece, newest first. Read before any product post.
---

# PXDX study log

## Widgets experiment: the data lives inside a sentence
Refs: brand/refs/pxdx-widget-wall/ (f00.jpg, f06.jpg and a 1 fps sheet from brand/motion-refs/reference-2-widget-wall.mp4, 12 s, 720 x 900, 30 fps; the avatar photo is pixelated on our copies). dribbble.com/PXDX, pxdx.pl, Instagram and Pinterest could not be read from the workspace today (the fetches were refused and search returned nothing new), so this is the unstudied piece in our motion refs.
- **Product idea:** not one product: a home-screen widget set where each widget shows one live number and nothing else (volume, three goal rings, weather, a dot game, a clock, a 30-day activity grid, a morning sentence, a music player). The problem it plays with: widgets usually shout one big number with no meaning around it.
- **Structure:** one 4:5 frame, a 4 x 3 grid of square tiles that bleeds off both sides (we see fragments, so it feels like a bigger wall). Two light tiles (clock face, time disc) break the dark set. Bottom left: "Widgets" and three grey lines, "Interaction design / Experimentation phase (13) / Figma Motion + Claude".
- **UI details (ui-details.md):** every tile has the same outer radius and one inner padding (rules 1, 2); idle data is grey, live data white (rule 11); one cold accent (ice blue, about #7FB3D5) used only for progress; the morning tile is a sentence where only the values are white: "Good morning, **Alex**. It's **14°** and **cloudy**. You have **3 meetings** to do until 4 pm". The icons sit on the text baseline (rule 14).
- **Motion:** every tile changes its value in place inside a 12 s loop, one after another, never all at once: rings draw from empty (about 1.5 s), 14° becomes 17° with a dim crossfade at about 3 s, the activity grid fills column by column, "cloudy" becomes "sunny" and "3 meetings" becomes "2", play turns to pause at about 1 s and back at 11 s. In the last 2 s everything drains back to empty, so the loop seam is invisible.
- **Caption and workflow:** the frame is the caption again, with the rep count (13). Same method as the player: one idea, many reps.
- **Our move:** **write the reading as a sentence and light only the values.** Words grey, numbers and names in the ink colour, and when the data changes only the lit words swap, with a 16 px rise. Ours differs: the sentence answers the user's real question (how long will my power last?) instead of greeting them, and it never repeats the number shown in the widget beside it. Used today in brand/practice/fri-mita-widgets-after.jpg and the loop practice/reels/mita-widgets-loop.mp4.
- **What would beat this?** Their sentence is a greeting with weather. Ours turns three facts the user would have to calculate (units left, usual use per day, when to top up) into one line they can act on.

## Tennis Courts Reservation App: the picker is a map of the real place
Refs: brand/refs/pxdx-tennis/01-tennis.jpg (dribbble.com/shots/24603734, tags: retro, vintage, iOS). Nothing newer than SAMUR.AI on dribbble.com/PXDX this morning (profile page read; the image came from its cdn.dribbble.com thumbnail). Faces in the photo and avatars are pixelated on our copy.
- **Product idea:** booking a court at one club (Chestnut Avenue). The problem: a club's courts are not equal (indoor, outdoor, premium), and a plain list hides that. The app shows the club as you'd walk it.
- **Structure:** two phones on a full-bleed photo of an indoor court. Left: a vintage wooden racket as the hero photo with a stacked retro wordmark ("TENNIS / COURTS / RESERVATION"), court pills (Chestnut Av. B2, B1, ...) riding the photo's bottom edge, then a white sheet: date tiles, time slots, price and "Book now". Right: the court screen: a photo of the court with "Top 10" pill, then a dark sheet with "Choose a court" and a 3 x 2 grid that is the club's floor plan (A1 tall and empty, B1, B2 selected, C1 premium, B3), a coach upsell card, a full-width "Make a reservation" and the rule text. A tan band under the phone: "Get subscription pack".
- **UI details (ui-details.md):** the court grid uses the place's own logic: a legend "A,C Indoor / B Outdoor" instead of icons (rule 6 in spirit, labels where the decision is); B2 is selected with a lime outline and a check dot in the corner (rule 5, dot carries a ring); C1 premium has its badge as a small pill inside the tile (rule 6); the date row only shows days with slots (13 Mon, 14 Tue, 17 Fri, 19 Sun), so a full day never appears as a disabled tile; the unavailable time slot is quieter, not hidden (rule 11); the money rule sits under the price: "a deposit of 50% ... will be collected. The remainder ... after the training session". One accent (lime) on dark, one on white.
- **Colour:** taken from the photos: clay tan, racket-varnish yellow, net green. The lime is the ball.
- **Motion:** still shot, none shown. Implied: the court pills scroll sideways over the hero photo.
- **Caption and workflow:** no caption text reached us; no workflow shown.
- **Our move:** when the choice is about a place (a seat, a room, a court, a desk, a plot), the picker is a drawing of that place with the real legend (indoor/outdoor, window/aisle, sea view), never a list. Used today in brand/practice/thu-coach-after.jpg: a train coach drawn as the seat picker, with four seats in one block.
- **What would beat this?** PXDX shows which court is free, but not what you came for. Our map answers the user's real question in one numeral ("4 seats, together") and puts the rule that costs money (cancel up to 48 h before, 30% fee) beside the total, like their deposit line, but on the same line as the price.

## NOAL soft-drink bar: the required notice told in the product's voice
Refs: brand/refs/pxdx-noal/01-noal.jpg (dribbble.com/shots/25039049, "Soft Drink Bar Website"). Nothing newer than SAMUR.AI on dribbble.com/PXDX this morning (shot pages now answer our workspace with a 202 challenge, which we don't get round; the image came from the profile page's thumbnail on cdn.dribbble.com). Picked because it's a website and today is web day.
- **Product idea:** NOAL, a no-alcohol drink bar with a drive-thru, for "car guys". The problem: a bar for drivers has to be dry, so the brand turns the limit into the whole concept. Every name is car talk (Racing Fuel, V8 Drink, Healthy Nitro, Red Light Negroni 0%).
- **Structure:** one bento frame over a full-bleed photo of a classic car's tail light. Four tiles above (a round-cropped glass on racing green, a red "Drinks of the day" card with date and a ml list, a big negroni photo card with "Only $9.99" and Next, the logo panel cut into the photo), one dark strip below (square logo, "Our top 0% drinks for car guys", three round product shots with one in green).
- **UI details (ui-details.md):** the outer frame wraps the tiles with one big concave curve that hugs the logo panel (nested radius, rule 1); the age gate is a small glass toast inside the hero, with a round "16+" badge and a pill button, label inside the control (rule 6); drink rows carry an icon, name and a ml quantity, idle and equal (rule 11); the best seller in the lower strip is marked by a red crown dot with a ring (rule 5) and the selected drink by a raised green tile (rule 3); one icon set, thin stroke (rule 12); "Chill, I'm 16+" is the one line of personality, on the least serious action (rule 13).
- **Colour:** sampled from the scene. Tail-light red becomes the menu card, the car's paint gives the grey frame, racing green the two accent tiles. The UI looks like it belongs to the photo.
- **Motion:** a still shot, so none shown. Implied: the negroni card is a carousel (three dots, Next), the toast would slide in once and leave.
- **Caption and workflow:** no caption text reached us. Not shown how they train Claude on this one.
- **Our move:** the notice the law makes you show (age, cookies, allergens, delivery area) becomes a small toast inside the hero, in the product's own voice, with the way out as easy as the way in. It never covers a control. Used today in brand/practice/wed-miwa-after.jpg: "One cookie keeps your order. Can we count visits too?" with "No thanks" and "Yes, count" the same size, sitting as a band at the top of the drink panel.
- **What would beat this?** NOAL's gate is a joke button (anyone taps "I'm 16+"). Ours carries a real choice the user can refuse, and refusing costs nothing: the order still works.

## Player experiment and podcast UI details: one component, numbered variants
Refs: brand/refs/pxdx-player/ (frames from brand/motion-refs/reference-3-player.mp4, 12 s, 720x900) and brand/refs/pxdx-dribbble/podcast-ui-details.jpg (Dribbble "UI details of podcast app"; faces in the thumbnails pixelated on our copy). Nothing new on dribbble.com/PXDX since our last sweep (newest is still SAMUR.AI), so today is a deep read of two saved pieces.
- **Product idea:** the player is not a product, it's a training rep: one control (play/pause) explored until it feels right. The podcast piece is a calm desktop podcast app whose problem is clutter: the sidebar collapses to an icon rail and keeps the same state (badge "3", downloading 77%, a profile with a notification dot).
- **Structure:** the player is one 4:5 frame: a light stadium shape on black, the hero control in the middle, the title "Player", three grey lines under it ("Interaction design / Experimentation phase (57) / Figma Motion + Claude"), then four small numbered variants, 01 to 04. Each variant changes ONE property: 01 adds a track label, 02 a ring around the button, 03 a waveform under it, 04 a tick dial. The podcast shot shows the expanded and collapsed sidebar side by side over one scene (a concrete room with a desert behind glass and glowing spheres).
- **UI details (checked against ui-details.md):** nested radii everywhere (player tile, orb, track; the selected nav row's icon sits in its own circle, rule 1); status tone-on-tone (red badge only for the count that matters, grey badge for "2", rule 4); the Dark/Light segmented control uses the raised-tile selection (rule 3); the collapsed rail keeps the notification dot with a ring (rule 5); label inside control ("AirPods" next to its own glyph, rule 6); idle rows grey, active row white (rule 11).
- **Motion:** play turns to pause through a dim cross-dissolve of about 0.5 s (the icon fades down to grey, the new glyph fades up), never a flip. The orb glow breathes; the side ticks pulse like a level meter while playing. Nothing else moves. 12 s loop.
- **Caption and workflow:** the frame itself is the caption: "Experimentation phase (57)" says this is the 57th rep and "Figma Motion + Claude" names the tools. They show the count openly, which turns practice into content.
- **How they train Claude:** reps, not one big prompt. One component, many numbered variations, each one a single change, kept as a numbered set.
- **Our move:** show a component as a hero state plus a numbered strip of real states, each tile changing one thing, and put our practice count in the caption ("Practice (12)"). Ours differs: the strip is the component's real states in a real flow (check, sending, sent, stopped), not decorative variations, and the frame carries the product's problem in one line. Used today in brand/practice/thu-tuma-after.jpg.
- **What would beat this?** Their variants are pretty but say nothing about the user. A strip where each tile is a moment in someone's day (the Hakikisha-style name check: check, sending, sent, stopped) explains the product in one glance, and in motion each tile would play its own 2 s state loop.

## "Just UI details" with one message (peace post, 5+ slides)
Refs: brand/refs/pxdx-peace-details/. Every component in the post carries the same idea (peace): interaction cards ("How was your sleep?" then "Is it because of bad news?"), a text container shown mid-edit with a Figma selection box, a folder list, a wallet module, a confirmation dialog where "yes" is disabled and the cursor gets a no-entry badge, a content card. Caption: "Just UI details. We wish everything could be this simple…" then the themed sign-off.
**Details worth taking:** one brand gradient (indigo to rust) reused on every accent (pill, folder, wallet, card top); cards sit inside a faint outer halo frame (a second, larger rounded shape at low opacity: nested radius again); photo tiles tilted a few degrees, stacked, with thick white borders; black pill buttons with a long soft shadow; the disabled state told as a story (cursor + badge); a tiny centred caption naming each component; dark silk and light grey backgrounds alternate slide to slide.
**Our move:** a details post can carry one human message from our markets (for example "rest" for hospitality, "pay on time" for fintech), told through real states of our own components. One gradient per post taken from the product's world.

## Silhouette hand hero (Annie, Rosie)
Refs: brand/refs/pxdx-silhouette/. The hand holding the phone is pure black against one big shape of soft light (Rosie: a glowing disc; Annie: a tall arch). Only the screen is lit, so the eye goes straight to the product. Widgets float around it at different depths, a line of the product's voice ("Hey, Annie") sits over the hand.
**Our move:** our hero is a silhouette hand in front of a light shape taken from the client's place (After hours: a Lamu doorway arch in warm sand light). Cut the hand from free stock with GrabCut, draw the phone body ourselves, warp our UI onto the screen. Done in posts/after-hours/v2/hero_sil.py.

## UI Color Set series (8 posts)
Refs: brand/refs/pxdx-color-sets/. One fixed template, a new palette each post: a hero photo card with a serif title ("UI Color Set") and a glass name pill (Texas Sunset, Candy Golf, Night Ride), a "Colors" pill, a tilted swatch card with a circle photo, four dots and a Copy button, a small tilted photo tile with a check badge, a tall rounded bar and a big circle in the palette's two accents, and a 5 x 3 hex grid at the bottom (each column a colour with two lighter tints). Light posts and dark posts alternate.
**Why it works:** useful (people save palettes), repeatable, every post looks different but the frame never changes.
**Our move (needs Zayn's OK as a series):** "Colour from a place": one palette per post taken from a real African or Gulf place or material (Lamu limestone, Kigali red earth, Zanzibar indigo cloth), shown on our own components, hex grid with tints, free stock photos only, no faces in the hero.

## Dark and light fintech (Johnny)
Refs: brand/refs/pxdx-rosie/08-09. The same screen in dark and light mode over one abstract silk background in the app's colour; a two-weight label beside the phone ("UI design / Dark mode"). Three slides: dark, light, detail.
**Our move:** for any app concept, show the dark and light version of the key screen back to back, same background.

## 3D UI effect (tutorial)
Refs: brand/refs/pxdx-3d-ui/. Turned into the skill may11leven-3d-ui (recipe and CSS proof in brand/tools/may11leven-3d-ui/).

## The bar for the next project (Zayn, 19 Nov: "our next project should be better than these")
After hours and Term v2 set the floor, not the target. Gaps against PXDX that the next product has to close:
1. **One signature move per product.** PXDX products each have a thing you remember (a 3D glass key, an ASCII face, a colour set). Ours had good screens but no single move. Pick it in the brief, from the 3D UI, ASCII or transitions skills or something new.
2. **Motion with physics, not fades.** Our loops ease in and out. PXDX uses springs, overshoot and stagger, and things touch each other. Use spring curves and let one element push another.
3. **Fewer flat text slides.** Our manifesto and offer slides are type on a dark field. PXDX makes even the text slides visual (UI cropped huge, a detail magnified). At most one pure-text slide per carousel.
4. **A hero nobody has used.** Check `hero-ledger.md`. Build the set, props and light for this product only.
5. **Colour from a place, chosen first.** Write the product's colour set (4–6 swatches with names) before any screen, PXDX colour-set style.
6. **Sound.** PXDX reels carry designed UI sound. Add soft clicks, ticks and a landing sound to the reel cut.
7. **Daily check.** Each morning's PXDX study ends with one line in this file: "What would beat this?" The next project's brief quotes the best three.

## NOA, Safe Integrated Home Intelligence (UI design exploration, visual direction 002)
Refs: `brand/refs/pxdx-noa/` (face-free stills only; their slides use a model's face, which we never reuse). Site: pxdx.pl, "Interface design studio", UX, UI and 3D; contact studio@pxdx.pl.
- **One shape is the whole brand.** A soft pebble becomes the logo, the glowing "presence" orb, the app icon, the big clock card on the home screen, the auth tile and the hardware object. A "form exploration" sheet of embossed pebbles with fake coordinates ("(S7789)", "<HERE>") shows the system being built.
- **Colour is almost none, and it's still rich.** Graphic slides measure close to zero saturation. The warmth comes from light: a peach glow at the edge of a misty grey room, brushed metal, the pale wood inside the object, a dark moss island. Quiet colour can work when the materials and light carry it.
- **A miniature world as the set:** a moss island with one small tree and a grass tuft on a pale floor, in fog. The object sits on it. Used again behind the logo and inside the product card.
- **UI built from three parts:** a pill (light grey, fully round), a round neumorphic button, and a square tile with corner brackets (ID, PIN, TEST, wifi). The same parts make login, scanning, progress (56%, 80% connecting), errors (×), loading dots and success (✓).
- **Typography:** wide grotesk in caps for everything, two tones in titles ("NOA" grey, "LIVING" white; "SAFE" grey, "AUTH" white). Tiny caps captions in the corner in two lines ("NOA. SAFE INTEGRATED HOME INTELLIGENCE").
- **Moodboard as a slide:** linen, a landscape painted on cloth, pebbles on slate, pencil sketches of the pebble forms, the object in hands. The research is part of the post.
- **Safety in the UI:** "Unusual activity detected. Movement detected while your home is in away mode." with a Check button. Calm, specific, no alarm red.
- **Caption:** "NOA. Safe Integrated Home Intelligence / UI design exploration - Visual direction 002. Lots of curiosity, Pixie and Dixie." Name, what it is, which direction it is, a sign-off. Numbered visual directions show they explore several looks per product.

### What we take
- Find the one shape of each product and run it through logo, icon, hero card, object and auth.
- When a product calls for quiet colour, carry it in light and materials (Blender: brushed metal, wood, moss, fog), and still measure the frame.
- A miniature set (built in Blender, not generated) as the product's world.
- Number our directions ("Visual direction 001, 002") and show the form exploration and the moodboard as slides.
- Their renders look AI-assisted. Ours stay real: Blender, licensed photos, GIMP.

## Voxies case study (pxdx.pl/works/voxies)
- Marketplace redesign for a voxel tactical RPG (gaming, 2023, completed). Goals: a new marketplace UI direction and better UX, 3D visualisations that grow the game's world, and motion for brand storytelling.
- Page structure: project index, then a gallery of twelve images, a metadata block (product type, industry, year, stage), one paragraph, the "operating range" (analysis and research, UX, wireframing, UX writing, web marketplace, 3D, animation), three numbered goals, related work, then "Say hello".
- What we take for our case studies: lead with images and let them carry the story; one compact metadata block; list the scope as a range of disciplines, which shows every service at once; three numbered goals instead of long prose. Their page reports no results; ours should add one real outcome or test when we have one.

## LAQ furniture e-commerce: the size lives on the object
Refs: `brand/refs/pxdx-laq/01-laq.jpg` (dribbble.com/shots/24568195, "LAQ Furniture ecommerce design"; image from the profile page on cdn.dribbble.com). Nothing newer than SAMUR.AI on dribbble.com/PXDX today (profile read from the workspace; the shot page itself answers with an empty challenge page, which we don't get round), so this is a deep read of a saved shot we had only listed. We have not read their caption for it.
- **Product idea and problem:** buying furniture online without knowing if it fits your room. The shop places the piece in a scan of your own room ("THIS ROOM IS IN YOUR SCANS · Change") before you buy.
- **Structure (one frame):** three tabs as one pill (LAQ, MONOLITH, MIST, which read as collections), a tool rail on the left (move, scale, 3D, delete), the product card in the centre, a vertical strip of four alternatives on the right, and a bottom bar with the colour swatch, the room line and "ADD OBJECT".
- **UI details (checked against ui-details.md):**
  - The measurement is a chip on the card, "84 X 57 X 63" with a cube icon, right under the name. The size is the second thing you read, before the price (there is no price on this frame).
  - Viewfinder corner ticks frame the object and a perspective floor grid sits under it: the card says "this is a measured object in space", not "this is a photo".
  - Name in a light wide serif ("SPOON") and category in small caps top right ("ARMCHAIR"): two levels of type, nothing else.
  - Glass cards over a real room, so detail 9 holds (glass only where something real sits behind it). Nested radii follow outer minus padding on the tool rail (detail 1). The colour swatch is a plain disc in its own tile, the label lives inside the bar (detail 6).
  - Weak spot: every label is caps at one size and the "Change" link is the only lower-case word, so it reads as an afterthought.
- **Motion:** not shown (a still). The tool rail implies drag, scale and rotate on the 3D object.
- **Caption and workflow:** not available from here. The room and the products look AI-generated; we learn the structure only.
- **The one move we transform:** put the real size on the product, where the eye already is, and turn it into an answer. PXDX shows three numbers; we draw the piece at true scale inside the buyer's own door and say how many centimetres are left. Built as Sebule (brand/practice/wed-sebule-*.jpg).

## SAMUR.AI, AI Assistant Builder: what the agent knows, drawn as a wired canvas
Refs: `brand/refs/pxdx-samur-ai/01.jpg` (dribbble.com/shots/26839117, "SAMUR.AI - AI Assistant Builder"; image from the profile page on cdn.dribbble.com, avatars pixelated on our copy). It is still the newest shot on dribbble.com/PXDX (23 shots listed, none newer). The shot page answers our workspace with an empty 202 challenge, which we leave alone, so we haven't read the caption or tags. Web searches for @pxdx.baddies and new PXDX projects returned nothing of theirs. `brand/refs/pxdx-dribbble/podcast-sidebar.jpg` is a second frame that came from the same profile page: a desktop podcast sidebar shown expanded and collapsed side by side.
- **Product idea and problem:** a business sets up an AI assistant (here "Tensei, Sales Manager" for a custom motorcycle shop) without code. The hard part of that job is invisible: what the assistant has been given to learn from. SAMUR.AI makes it a picture.
- **Structure (one frame):** an icon rail on the left; a dot-grid canvas in the middle where sources sit as cards (a video stack, files tagged jpg, pdf and xlsx, a "NOTE - Our writing style" card, a website link, a Platform X link), each wired to the role card by dashed connectors with round handles; a floating tool bar at the bottom (select, frame, node, pen, arrow, +); and a right panel of four tiles (Knowledge, Efficiency, Tasks 4, Messages 28) above a large card with a dot-matrix "SAMUR.AI" wordmark, the samurai figure, "Training 76%" and a "Train Samur.ai" button.
- **UI details (checked against ui-details.md):**
  - Detail 1 holds: nested radii on the source tiles and the tool bar's selected tile.
  - Detail 6 holds: "pdf", "link" and "jpg" sit as small pills inside each file tile.
  - Detail 10 breaks: the connectors are dashed, but nothing they join is empty. On our side, dashed stays for empty slots only.
  - Detail 4: two orange-red pills ("Samur.ai Core", "AI") are the only saturated colour, used as one hue at two strengths. Red count badges (4, 28) carry the same hue.
  - Weak spot: "Training 76%" and "Knowledge 76%" have no denominator. They read as progress, but nobody can say what the 24% is.
- **Motion:** none (a still). The tool bar and handles say you can drag sources onto the canvas and wire them.
- **Caption and workflow:** not readable from here. The figure, photos and room are probably AI-made. As always, we learn the structure and leave the imagery.
- **How they train Claude / their workflow:** not shared on this shot.
- **The one move we transform:** show the agent as the sources it answers from, wired to its job. Our version adds what theirs leaves out. Every source says what it answers and when it last synced, a second lane shows what the agent will never answer and ends at a named person, and the score is a count with its denominator: "41 / 50 test questions answered from a source, 9 went to Aline, none made up." Built as Ikaze desk (`brand/practice/thu-ikaze-*.jpg`, side by side in `thu-ikaze-vs-pxdx.jpg`).

## AI Creator Subscription Platform: every plan priced in one unit, the reassurance under the button
Refs: `brand/refs/pxdx-ai-creator/01-plan-picker.jpg` and `02-upgrade-cards.jpg` (dribbble.com/shots/25040463, "AI Creator Subscription Platform"; tags in the image alt: 3d, ai, app, black and white, chrome, creator, figma, minimal, platform, subscription). Nothing on dribbble.com/PXDX is newer than SAMUR.AI (24 shots listed, read from the workspace), so this is an older shot we had never studied. The shot page answers with an empty 202 challenge, which we leave alone, so the caption is unread. The full frame is two phones over a huge blurred AI-made portrait; we saved only two face-free crops of the interface.
- **Product idea and problem:** a paywall for a creator's paid content. The hard part of any paywall is comparing plans that run for different lengths of time.
- **Structure (one frame, two phones):** left phone is the paywall: a portrait card with the creator's name and an "AI Creator" pill, "Select your plan", two radio cards (Yearly, Weekly), a black Subscribe pill, "Cancel anytime" in bold under it, then Terms, Privacy and Purchases. Right phone is the profile: followers and following either side of the avatar, Follow and Messages buttons, a locked video tile ("21:24"), a post card with "Buy $5.99", and an "Unlock all exclusive content · Upgrade to Silver" card with a chrome four-point star. A floating tab bar of four round icons sits at the bottom.
- **UI details (checked against ui-details.md):**
  - Both plans are priced per week ("$0.77 / week", "$6.99 / week"), with the real yearly total in small type under the yearly price ("just $39.99 year"). The maths holds: 39.99 / 52 = 0.77, and 0.77 against 6.99 is an 89% saving, shown as "Save 90%".
  - The "Save 90%" tag sits on the selected card's top border, half in and half out, so it belongs to the card (detail 6, the label lives on the control).
  - Selected state is a 2 px black ring plus a filled radio; unselected is a hairline. Detail 3 is met with weight, not lift.
  - Detail 1 holds on the bottom tab bar: the selected round tile sits inside the bar's pill with the gap taken off its radius.
  - "Cancel anytime" is directly under the button, in the same weight as the button label. The reassurance sits where the doubt happens.
  - Weak spots: the unit (per week) is chosen by the seller, not the buyer; "Save 90%" is fixed whatever the buyer does; and "just $39.99 year" uses "just", a sales word on a money line (detail 13 says no jokes or spin on money).
- **Motion:** none (a still). The radio pair implies a tap-to-switch with the tag staying on Yearly.
- **Caption and workflow / how they train Claude:** not readable from here, not shared on this shot.
- **Imagery:** the portrait and avatars are AI-made faces. We learn the paywall structure only and saved no face.
- **The one move we transform:** price every plan in one unit, and put the reassurance under the action. Ours goes further: the unit is the buyer's own ("per day you actually come"), the buyer sets their pattern first, the "Cheapest for you" tag moves to whichever plan really is cheapest for that pattern (sometimes not the biggest one), and the sentence above the button compares the month's cost of the best two plans. Built as the Akazi plan sheet (`brand/practice/fri-akazi-*.jpg`, side by side in `fri-akazi-vs-pxdx.jpg`).
