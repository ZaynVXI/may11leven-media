# Job sheet
Fill every line with evidence (a file path in this folder or the repo) or "skipped: <reason>". The ship gate fails on empty lines, TODO, or paths that don't exist.

## 1. Skills
- kickoff: `posts/linkedin/same-day/KICKOFF.md`
- skills_scan: Full kickoff scan (1,123 skills) in `posts/linkedin/same-day/kickoff_scan.txt`; picks and leave-outs in `posts/linkedin/same-day/KICKOFF.md`
- design_workflow: `posts/linkedin/same-day/INVENTORY.md`

## 2. Research
- design_sweep: PXDX home today (UI details lead), Awwwards home (nothing readable), Opening Hours added as mentor: `brand/learning/openinghours.md`; sweep line in `posts/linkedin/same-day/KICKOFF.md`
- moodboard: `posts/linkedin/same-day/moodboard.jpg` (Axion construction and jacket, Holographik points, HANDI, PXDX NOA, our v3)
- mentor_refs: `brand/refs/axion/orbelo-logo-construction.jpg`, `brand/refs/axion/orbelo-jacket.jpg`, `brand/refs/holographik-03.jpg`, `brand/refs/handi/handi-guidelines-scroll.jpg`, `brand/refs/pxdx-noa/noa-form-exploration.jpg`, `brand/refs/logo-gallery-reel-sheet.jpg`

## 3. Tools
- figma: https://www.figma.com/design/Qk1nZ0MrEeVSfADZ87Jby8 (mark component with spec, construction frame as vectors, size test from instances, brand fonts)
- blender: `posts/linkedin/same-day/build/sheets.py` renders pages 4 to 6 as printed sheets on the cover's hessian in low side sun (`posts/linkedin/same-day/build/r_d3.png`)
- gimp: pages 4 to 6 finished with levels, curve, grain and unsharp via `brand/tools/gimp/gimp.py` (`posts/linkedin/same-day/p4.jpg`)
- playwright: `posts/linkedin/same-day/build/li.py` renders all pages at 2x; diagrams for print via `posts/linkedin/same-day/build/diagrams.py`
- ffmpeg: skipped: a LinkedIn document is still pages; nothing moves, and the reel already ships Dec 12

## 4. Writing
- humanizer: `posts/linkedin/same-day/humanizer_notes.md` (before: `posts/linkedin/same-day/caption_before_humanizer.txt`)
- stop_slop: `posts/linkedin/same-day/humanizer_notes.md` (42/50)
- human_touch: `posts/linkedin/same-day/HUMAN.md`
- copy_limits: yes; headlines ≤8 words, labels ≤3, card lines ≤15; checked page by page

## 5. Checks
- shipgate: <run automatically>
- preflight: `posts/linkedin/same-day/sheet.jpg` checked at 100%: fixed station dot missing on p3, orphan word on p2, R labels colliding on p7, size row touching grid; mark measured before claiming
- accessibility: headlines 14.1:1, text over hessian 16.3:1, small labels darkened to 5.6:1, subtitles 3.3:1 at 30px (large text); alt text in `posts/linkedin/same-day/alt.txt`
- photography_direction: one Unsplash photo (Roberto Rentería, hands and cherry, no faces) as atmosphere; the rest is our own render set
- worldwide: leads with an idea any business can use (a logo built from one fact); Rwanda is the setting with sources, not a hashtag; tags #BrandIdentity #LogoDesign #Coffee

## 6. Zayn
- shown_to_zayn: plan approved ('Yeah'); finished document approved ('Yeah') and scheduled in Buffer for Thu Dec 17, 10:00 AM (post 6b1029b0077725ee8b8b99d5)

## Page 3 re-render
- figma: page 3 built as editable layers in the Same Day file (frame "Gap · LinkedIn p3"); render sits in an image slot, text is live in Bricolage Grotesque and DM Mono.
- blender: label sheet on the hessian sack, same set as pages 4 to 6 (build/sheets.py, build/label.py).
- gimp: not available in this workspace; finish pass done with brand/code/r3d/real.py finish (grain and vignette). Not the same tool as pages 4 to 6.
- text contrast: Mist text on a dark brown scrim, large display text, checked by eye only; no measured ratio yet.
- preflight: shipgate PASS. Mentor side-by-side not yet re-opened for this page.
- status: waiting for Zayn's OK before replacing the media on the scheduled Dec 17 Buffer post.
