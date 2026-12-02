---
name: pxdx-motion-skill-method
description: PXDX's seven-step "Create your skill with Claude" tutorial, studied frame by frame, and what we take from it: one named motion style per product, a shared motion vocabulary for widget systems, and the tutorial post format. Read before any motion piece or process post.
---

# PXDX: create a motion skill with Claude

Source: seven silent videos (11–27 s each) plus two stills Zayn sent. Frame sheets in `brand/refs/pxdx-skill-tutorial/`.

## Their steps
1. **Cover:** a dark wall of widgets that all move in the same calm way (clock, weather, activity dots, music player, battery rings, glass cube, scheduler), with "Create Your Skill with Claude" set in the gap.
2. **Prepare the base:** design the static widget in Figma first (Weather, 14°, Wrocław) and copy the link to the selection. Collect animation references (GIF, MP4, MOV). Open Claude.
3. **Connect Figma** under Customize, then Connectors.
4. **Set the folder** where the skill is saved: code mode, a new session, choose or create the environment, pick the folder.
5. **Create the skill in plain words:** "Create a skill named [name] for Figma Motion. The motion should be calm and smooth.", with three reference videos attached. "Claude will save this as instructions. No coding needed."
6. **Use it:** "Use skill [name] and animate the weather widget: [link]". Claude animates inside Figma Motion ("Be patient!").
7. **Refine with short prompts:** "Make the blue orb set and rise like the sun." "When the blue orb sets, make it lose its colour." "Add a glow to the blue orb."
8. **Improve the skill as you go:** "Add to the skill: keep glows and light subtle." The skill updates, and the fix applies to all the animations on the wall.

## The weather widget, frame by frame
- The card is split into sky (upper) and ground (lower, a darker band). The orb is a half-circle with a soft rim light, sitting on the horizon line.
- Loop: the orb sinks below the horizon, losing its blue as it goes (grey when set); the number rolls vertically 14° to 17° while the orb is down; the orb rises again in blue. Calm ease, nothing snaps.
- While Claude works, a dot field shimmers in waves behind the card: the "thinking" state is drawn as a quiet texture, not a spinner.
- The card has a thin glass edge highlight; glows are faint.

## What makes it free of slop
- Each widget has one small physical idea (the sun sets; the clock hand sweeps; the dots fill by month), and every widget uses the same timing, so the wall reads as one system.
- Almost no words; the step captions are two plain lines ("Prepare the base", "Be patient! Claude will animate").
- Dark neutral ground, colour only in the widget's own light (the blue orb).
- Fixes go into the skill, never only into one file, so quality compounds.

## What we take
- **A named motion style per product or widget family,** saved in `brand/motion-styles/<name>.md`, built from 2–4 references, and updated with every "add to the style" correction. The general rules stay in may11leven-figma-motion.
- **One physical idea per widget,** and shared timing across a system.
- **The tutorial format** as a content type for our own process posts (educational marketing that Zayn asked for): one step per dark card, a real screen recording inside, two short lines under it.
