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

## Correction (Zayn, 2 Dec: "These colors are all over the place. I told you minimal colors.")
The 15–35% reading above was wrong. I measured colour share but missed *where the colour comes from*. Looking again at the mentors' frames: PXDX NOA (about 1% saturated), Gärde MIOS (greyscale UI), Axion Settle (white cards), Motto, .raw. None of them paints flat colour fields on graphic slides. Their richness comes from **light, material and photography**: blurred landscapes, fog, brushed metal, knit, paper grain, motion blur. The Same Day v4 slides (flat cherry red, pink tiles) were a mistake and were taken off the schedule.

## Our colour rule for every brand (client, concept or our own)
- **Minimal colour, always.** Graphic and UI frames stay neutral: off-white, near-black, one or two greys, tinted warm or cool to fit the brand.
- **One accent with one meaning,** small: the station dot, the late payment, the tick. Never a flat field of accent colour.
- **Colour enters through the world, not through fills:** a real photograph or render of the subject (blurred, lit, textured) carries the brand's colour. If a frame feels flat, add light, material or a real photo, not paint.
- **No flat saturated backgrounds, no tinted tile grids, no colour for decoration.** If a colour can't name its meaning or its source in the real world, remove it.
- **Measure, then look:** check the saturated share, then compare the frame side by side with a PXDX, Gärde or Axion frame before shipping.
- **Each brand still gets its own world.** The neutrals and the one accent come from the product or place, never from May11Leven's house colours.
- **If the client has guidelines, theirs win.** Use this rule only to choose where their colours go.
