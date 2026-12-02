---
name: colour-mentors
description: How Motto, .raw, Nuevo.Tokyo, Satto, Holographik, Lebedev, Obys, PXDX and Better Off use colour, measured from the reference images in brand/refs. Read before choosing any palette for a client, concept or post.
---

# How our mentors use colour (measured, not guessed)

**Method:** every reference image in `brand/refs/` for each studio was scaled down and its pixels sorted into:
- **neutral:** low saturation, or very dark
- **saturated:** saturation above 45% and not dark
- **dark** and **light**

The six main colours come from median-cut quantising, with each colour's share of the image. The script was run inline; the numbers are below.

| Studio | Images | Neutral | Saturated | Dark | Light | Main colours (share) |
|---|---|---|---|---|---|---|
| .raw (site) | 8 | 96% | 1.2% | 5% | 76% | #F3F3F3 60, #929397 21 |
| Nuevo.Tokyo | 11 | 90% | 4.2% | 39% | 22% | #080B0E 26, #A8A7A4 19, #F6F5F0 16, #5F4741 15 |
| Holographik | 25 | 88% | 6.4% | 41% | 32% | #180001 25, #D4D3D2 21, #EFEFEF 20, #FEFEFE 14 |
| Lebedev | 22 | 87% | 4.7% | 31% | 36% | #08090A 28, #576262 22, #F1F1F1 19, #BEC1BF 17 |
| Satto | 10 | 75% | 6.5% | 47% | 30% | #000001 26, #FFFFFF 17, #3B2226 16, #EAEAEB 15 |
| Obys (Kopetzki) | 7 | 72% | 2.2% | 54% | 21% | #102236 26, #000000 22, #F8F8FA 20, #B7BCC3 17 |
| Motto | 25 | 68% | 11.6% | 17% | 53% | #F4F4F4 34, #383C40 21, #EEF2EE 14, #FBFBFA 12 |
| PXDX | 19 | 54% | 11.9% | 25% | 14% | #2A211B 23, #E7E5E3 22, #A7ADA6 19, #585D4F 16, #A36550 11 |
| Better Off | 4 | 51% | 28.4% | 38% | 13% | #061317 23, #3D6E73 20 (light trails), #F9F9F9 13 |

Our own recent work, measured the same way:

| Ours | Neutral | Saturated | What went wrong |
|---|---|---|---|
| Term v3 | 97% | 1.9% | Warm cream paper (#F3EFE4) on almost every frame. Calm, but the same paper as everything else. |
| Try to break it v2 | 70% | 12.7% | Same warm paper and the same fonts as Term. |
| Same Day v2 | 55% | 8.3% | Lime and yellow colour blocks, red dots everywhere. Too many hues for a minimal brand. |

## What they actually do
1. **Mostly grey.** The minimal studios keep 85–96% of every frame neutral (.raw, Nuevo, Holographik, Lebedev). Saturated pixels are 1–7% of the image. Motto and PXDX go to about 12%, and their colour comes from photographs and products, not from flat graphic fills.
2. **Colour comes from the subject.**
   - Motto: a blue planner on light grey; one red-brown book in a black frame.
   - Nuevo.Tokyo: one orange tile in a grid of greys.
   - Lebedev: the sea and forest in the photos.
   - Better Off: light trails that mean energy and data.
   - The layout itself stays black, white and grey.
3. **One accent per frame, on one thing.** A button, a dot, one tile in a row, one object. Never four coloured blocks side by side.
4. **Light grounds are cool or neutral grey, not cream.** .raw #F3F3F3, Motto #F4F4F4 and #EEF2EE, Holographik #EFEFEF, Lebedev #F1F1F1. Only Nuevo uses a faint warm white (#F6F5F0). Our warm paper (#F3EFE4 and #F4F1EA) was a house tic.
5. **Darks are near-black, tinted to the brand.**
   - Holographik: a red-black (#180001).
   - Obys: a navy-black (#102236).
   - Lebedev: a blue-black (#08090A), with a cool grey-green (#576262) as its workhorse mid tone.
   - Satto: pure #000 and #FFF.
   - The tint is the brand's colour at 5%.
6. **Contrast comes from value, not hue.** Big black and white blocks, a single inverted row (Satto), a dark page with one light card (Holographik). Hierarchy without adding colours.
7. **One mid grey does the quiet work.** Secondary text, rules and empty states sit in one grey (#929397 at .raw, #A8A7A4 at Nuevo, #B7BCC3 at Obys).

## Lesson from Same Day (Zayn: "your use of color is kinda boring")
Measured on 2 December against the mentors' graphic frames (not photos):

| Frame | Saturated pixels | Main hue | Second hue |
|---|---:|---:|---:|
| PXDX colour set 03 (Night Ride) | 37% | 25% violet | 6% green |
| Motto shelf-07 (Rare Breed) | 31% | 16% orange | 5% magenta |
| Better Off key frames | 31% | 21% teal | 4% orange |
| PXDX colour set 01 (Texas Sunset) | 19% | 19% orange | |
| Nuevo grid | 11% | 7% orange | 2% red |
| **Same Day s3, s5, s6** | **0.4–1%** | **under 1%** | |

The old rule (85% neutral, colour under 8%, accent on one dot) made our graphic slides almost colourless. The mentors keep a quiet stage, but the colour on it is big and confident.

## Our colour rule for every brand (client, concept or our own)
- **A quiet stage, one loud hero.** Neutrals carry the frame, but one colour takes a real area: a full tile, a big disc, a whole object, a full-bleed slide. Aim for 15–35% of a graphic frame in the main hue (PXDX, Motto, Better Off), not a dot.
- **Build a ramp, not a swatch.** Like PXDX's colour sets: pull the hue from the photo or material, then make 3–5 steps of it (deep, mid, light, tint, wash). Use the steps for fills, text on colour and backgrounds, so one hue does many jobs.
- **Add one contrasting partner at 3–6%:** the opposite side of the wheel (violet with green, orange with blue or magenta, teal with orange). It's what makes the main hue sing.
- **Vary colour across the carousel.** At least one slide is mostly colour (a full-bleed hero slide); the rest are quieter. Never seven slides of the same grey.
- **Measure every frame:** saturated share, main hue share and second hue share. A graphic slide under 10% saturated needs a reason written down.
- **The quiet exception (PXDX NOA):** a product can stay almost colourless (about 1% saturated) and still feel rich, but only when every pixel is tinted by light and material: fog with a peach glow, brushed metal, pale wood, moss. NOA's frames average a tint (mean saturation 0.1–0.2); Same Day's flat slides were dead grey. Flat untinted grey with a red dot is the thing to avoid, not quietness itself.
- **Each brand still gets its own world.** The hue comes from the product or place (Same Day should have been ripe cherry red as a ramp, with leaf green as the partner), never from May11Leven's house colours.
- **If the client has guidelines, theirs win.** Use this rule only to choose where their colours go.
