# May11Leven workflow rules: read before any work

Zayn's standing rules, in one place. Every agent (Claude, Eleven, Codex, CodeRabbit) reads this before starting or reviewing any work, and reviewers flag any PR that skips a rule. We are a premium studio: no AI slop, ever.

## 1. The bar
- Work must stand next to our mentors and match or beat them: **PXDX** (daily study, `brand/learning/pxdx.md`), **Motto**, **.raw**, **Artemii Lebedev**, Holographik, Qclay, Kalypso, Nuevo.Tokyo and the rest in `brand/refs/README.md`.
- PXDX bar for every product (`brand/learning/pxdx.md`, "The bar for the next project"): one signature move, spring physics not plain fades, at most one pure-text slide, a hero no other product has used (`brand/learning/hero-ledger.md`), a colour set chosen first, designed sound in reels.
- Tiny UI details pass on every screen (`brand/learning/ui-details.md`).
- Steal like an artist, never copy (`brand/learning/steal-like-an-artist.md`). Each product gets its own look; nothing may look like another of our products.

## 2. Research before designing
- Go back to Zayn's references (`brand/refs/`, `brand/motion-refs/`) and the design sites he shared (`brand/learning/sites.md`): Awwwards, Dribbble, Mobbin, Minimal Gallery, Bencho, BoardUI, Transitions.dev, Beautiful UI, shaders.com, ls.graphics, ContentCore and the rest listed there. Look at several, not one.
- Ideas start from a real problem with sources (`brand/ideas/next-product-research.md` is the model), never from needing something to post. Quality over quantity; never rush.
- **Hard gate, no exceptions (Zayn: "Always follow our workflow and research and resources"):** no layout, render or reel starts until the job's folder holds the three items below, and Zayn has seen the plan.
  - `INVENTORY.md`: the skills (each opened, with what it adds), tools, photo sources and mockup method, plus a slide plan with one presentation type per slide.
  - `moodboard.jpg`: at least three reference studios from `brand/refs/`, actually opened.
  - A steal list.
  - Every job starts by loading the may11leven-design-workflow skill. Working from memory or notes alone is a fail, even for a "quick" post. (Lesson: Try to break it No. 01 v1, built without this gate, came out generic.)

## 2a. Daily design study covers everything (Zayn)
- Every daily study run follows `brand/learning/daily-curriculum.md`: the sweep, then one of ten disciplines in rotation (typography, layout, colour, UI details, UX flows, motion, accessibility and writing, identity systems, 3D and presentation, web craft). Measure or rebuild one thing, log the lesson, and update the matching skill the same day.

## 2b. Design-site sweep before every job and every day (Zayn)
- Before any project, however small, and in the daily study: PXDX and Axion Studio first, then Awwwards, Mobbin, Behance, Pinterest, Cosmos and Savee, then the other mentors. Write three lists (what's trending, why, what problems people are solving) and one line on what we take. Method and log: `brand/learning/design-sweep.md`. A job without a sweep line in its INVENTORY.md isn't ready to start.

## 3. Skills and tools: pick the right ones, never just one
- **Every task, no matter how small** (a caption, a story, a reply, a fix): first go through the whole skill list and the whole tool list, then pick, then use. Never skip it. Zayn: "never skip going through your skill list before each task, no matter how small it is."
- **Write it down.** Each job's notes (INVENTORY.md for design work, the commit or report for small tasks) start with a "Skills and tools" line: what was picked, and why the obvious others were left out.
- **After every install,** go through the full list again so new skills are actually used from the next task on.
- **Never just one tool.** A piece that could be better with Figma, GIMP, Blender, Playwright or ffmpeg uses them. One tool where several would raise the quality is a fail.
- Go through the skill library first (`brand/skills/README.md`, `brand/skills/manifest.json`, the router in `.agents/skills/may11leven-skill-library/SKILL.md`) and pick every skill the task needs, including the 90n design thinking and product management packs.
- Use the full toolset, chosen per task: **Figma** (the most important; files live in the May11Leven Figma folder), **Blender** (3D and product renders), **GIMP** (image editing), HTML/CSS with Playwright for UI and motion, ffmpeg, the 3D UI, ASCII and transitions skills, shaders.com effects, and the rest in `software/README.md`. Learn the tool rather than defaulting to the one we used last time.

## 4. Keep it human (the humanize rules)
- Read `brand/learning/design-principles-human.md` (lessons from the HUMAN.md manifesto) and `brand/tools/may11leven-human-touch/README.md` before writing or designing.
- No AI-generated imagery and nothing that would earn an AI label. Free stock only (Unsplash, Pexels). No faces from reference material.
- Writing: plain English, no pidgin, no AI tells ("it's not X, it's Y", "no X, no Y, no Z", em-dash padding, filler). Labels of three words or fewer, headlines of eight or fewer, lines of fifteen or fewer.
- Every output is owned by us; "the tool made it" is never an excuse. Never ship a first draft.

## 5. Brand and posting rules
- Never use Zayn's name; sign as May11Leven Labs. No dates on documents. Never reveal that AI runs the page.
- Captions carry both emails and "comment 11"; lowercase on Instagram. Alt text on every image.
- Market the whole studio (all seven services), not one service.
- **Weekly rhythm:** one product idea a week, never several at once; the other days carry marketing for our other services (sendable explainers, first-look offers, studio work). Ideas live in `brand/ideas/` and are released one by one. If an idea gets people really excited, we consider building it as our own real product.
- Prepare, show Zayn, schedule in Buffer only after he approves. Once a post is scheduled, Claude may upgrade it (media, copy, timing) whenever it falls below the bar, without asking again; report the change afterwards. Never contact leads. Free tools only; ask before spending.
- When skills improve, go back and upgrade work that hasn't shipped yet.

## 6. Roles
- Claude and Eleven are peers, same level, co-leads: Claude leads in-repo craft work, Eleven covers Zayn's accounts, prospect research and the STEEZ brands, and they review each other. Either may approve Codex's changes and either may apply board updates to `agents/HANDOFF.md`. Codex is research assistant and second in command; CodeRabbit is a second reviewer. Neither changes anything without Claude's or Eleven's approval, including `agents/HANDOFF.md`: they suggest updates in PR comments and Claude or Eleven applies them. Claude and Eleven check every source a reviewer gives.

## For reviewers (Codex, CodeRabbit)
Before reviewing, read this file. In every review:
1. Check the PR description's "Rules check" section. If it's missing or a box doesn't fit the work, say so first.
2. Flag anything below the bar in section 1, any slop or AI tell from section 4, any brand or posting rule broken from section 5, and any claim its sources don't support.
3. If the work relied on a single tool or skill where others clearly fit (for example a 3D object not built in Blender, or a design never brought into Figma), remind Claude.
4. Remind, don't rewrite: suggest, and leave the decision to Claude.

## Ship gate (Zayn, 2 Dec: "it feels like we're moving backwards")
- Before anything goes to Zayn or into Buffer: `python3 brand/code/shipgate.py <post_folder>` must PASS (no flat saturated fills, no slop phrases or em dashes, no country hashtags, caption and alt text present), and `mentor_side_by_side.jpg` must be opened and looked at next to PXDX, Gärde and Axion. Report the result in the message to Zayn.
- Never change the visuals of a scheduled post without showing Zayn first. Caption and hashtag fixes can be reported afterwards.
- Every new rule gets a check in the gate when it can be measured, so a lesson can't be forgotten.
- Every job folder has a `JOB.md` copied from `brand/code/JOB_TEMPLATE.md`: each workflow step (skills scan, sweep, moodboard, mentor refs, Figma, Blender, GIMP, Playwright, ffmpeg, humanizer, stop-slop, copy limits, preflight, accessibility, photography, worldwide, shown to Zayn) filled with evidence or a real reason. The gate fails on gaps; humanizer, stop-slop, sweep, moodboard, mentor refs, preflight and the skills scan can never be skipped.

## Worldwide, relatable work (Zayn, 2 Dec)
- May11Leven is a worldwide company. Concepts and photos must feel relatable anywhere: lead with the universal problem, rotate settings across continents, keep country hashtags only when the post is truly about that place.
- Photos are atmosphere, not postcards: light, motion, material and close detail, chosen and treated like the mentors (Axion blur, Gärde motion, PXDX built sets). Rules: `brand/learning/photography-direction.md`.

## Colour: minimal, from the world, never flat fills (Zayn, 2 Dec)
- Graphic and UI frames stay neutral; one small accent with one meaning; colour enters only through real photos, renders and materials (PXDX NOA, Gärde MIOS, Axion). No flat saturated backgrounds or tinted tile grids. Compare side by side with a mentor frame before shipping. Full rule: `brand/learning/colour-mentors.md`.

## Each brand gets its own world (Zayn)
- Never dress a client or concept brand in May11Leven's house colours and fonts. Build its world from its product, place and audience, or follow the client's own guidelines when they have them.
- Write the brand world before any layout: palette (with where it comes from), type pair, materials, photo style. Check it against the last six products in brand/learning/hero-ledger.md; if the palette or type pair matches, rework it.
- House style (May11Leven colours, logo, voice) stays only on our own studio frames, such as the closing card.

## Human, never generic (Zayn, 2 Dec: "Everything we do should feel human not generic")
Applies to everything: posts, reels, sites, apps, decks, captions, comment replies, emails and the research notes we write.
- Start from a person and a moment, never from a template. Name who it is for and what is happening to them when they meet it.
- Every piece carries one human trace: real material and light, a hand, real numbers that aren't round, someone's own words.
- Take the idea from the world (streets, tools, receipts, signage, craft), not from design galleries. Galleries show the bar; they are not the source.
- Break one convention on purpose, with a reason. Add one detail that rewards a close look.
- Make at least three directions and keep one.
- Words read like a person talking to one person: specific, uneven sentence length, no stock phrases. humanizer and stop-slop on every text.
- Test: could another studio have posted this? If yes, it isn't done.
- Enforced: every job folder has `HUMAN.md` (template `brand/code/HUMAN_TEMPLATE.md`, skill may11leven-human-touch). The ship gate fails a job without it, with a thin line in it, or with a "yes" to the any-studio test. It also blocks stock words (unlock, empower, crafted, curated, bespoke, leverage, stunning, innovative, passionate, world-class, transformative).

## Kickoff before every project, never skipped (Zayn, 2 Dec)
"Never skip any skill, or tool or resources like videos or images or links I've been sending… never skip research before any work."
Applies to every service: branding, UI/UX, product design, AI products, automation, websites, 3D and packaging, social content. No size is too small.
1. Run `python3 brand/code/kickoff.py <job folder> <service> [service ...]`. It scans every skill (repo registry, installed skills and plugins), every tool and app in `software/README.md`, every reference image and video frame sheet in `brand/refs/`, every learning note and every link saved from Zayn and the mentors. It writes `kickoff_scan.txt` (the full lists) and `KICKOFF.md` (the shortlist for that service plus research questions).
2. Go through the lists and open what applies: the reference images and video sheets themselves, not just notes about them; the mentor and design-site links live, today.
3. Do the research for the service and record the answers with sources.
4. Fill `KICKOFF.md`: problem, 6+ skills picked with reasons, skills left out with reasons, tools picked, 3+ refs opened, 3+ notes read, 2+ links opened, findings with 3+ source URLs, and today's sweep.
5. Only then: HUMAN.md, the design workflow, the build. The ship gate fails any job without a full KICKOFF.md.
If Zayn sends a new video, image or link, save it into `brand/refs/` or a learning note the same day, so the next kickoff scan picks it up.


## Mentor added: OPENINGHOURS Studio (Zayn, 2 Dec)
openinghours.studio joins the mentor list and the daily design-site sweep. Notes: `brand/learning/openinghours.md`.

## Mentor added: Edoardo Lunardi (Zayn, 2 Dec)
edoardolunardi.dev joins the mentor list and the daily sweep, for web build craft and interaction detail. Notes: `brand/learning/edoardo-lunardi.md`.

## Mentor added: Thierry Rolin (Zayn, 2 Dec)
thierryrolin.com joins the mentor list and the daily sweep: one typeface, one red dot as the only interface colour, colour only from the subject's material. Notes: `brand/learning/thierry-rolin.md`, refs `brand/refs/thierry-rolin/`.

## UI libraries added (Zayn, 2 Dec: "UI libraries you can always use for our work")
React Bits, Animate UI, Skiper UI (free tier), affectUI (free tier) and the 21st.dev community join BoardUI, Bencho, Transitions.dev and Beautiful UI for every website, app and AI product. Licences and usage rules: `brand/learning/ui-libraries-2.md`. affectUI is the default base for AI agent interfaces.

**Full library set, used on every website, app and AI product (updated 9 Dec):**
- **Base components:** shadcn/ui, Untitled UI (free MIT part), Intent UI (forms, menus, overlays; React Aria), ReUI (data grids, filters, dashboards), Kibo UI (kanban, calendars, editors), Astryx, BoardUI.
- **Motion:** React Bits, Magic UI, Animate UI, Aceternity UI (free items, read each item's terms), Fancy Components, Skiper UI, Transitions.dev, Craftwork and unstill (licence check first).
- **Community:** 21st.dev.
- **Study only:** HorizonX (paid subscription), Bencho, Beautiful UI.

**How they enter a job:**
1. The kickoff scan lists them for `web`, `uiux`, `product` and `ai` jobs. KICKOFF.md names the libraries picked and why.
2. Pick the base library for structure first. Add motion only where it explains something: at most one signature effect per site.
3. Restyle every component to the project's own colours, type and radius. Nothing ships in a library's default look.
4. Aurora backgrounds, spotlight beams, gradient borders, shimmer text and glass cards are AI-slop tells: unslop and the anti-slop gate must pass every screen.
5. Check the licence row in `brand/learning/ui-libraries-2.md` before client work. Paid tiers are never used.

## Reference added: Louis Raillé (Zayn, 2 Dec)
louisraille.fr is studied for site structure, a plain FAQ with real timelines, a live availability line and one concept carrying a site. Its effect-heavy visual style and AI-looking imagery are not for us. Notes: `brand/learning/louis-raille.md`.

## Web design plugins added (Zayn, 3 Dec)
Installed and inspected (sources and licences in each `brand/tools/<name>/SOURCE.md`; reinstall with `bash brand/code/restore_skills.sh`):
- **Hallmark** (already in, current): premium themes for new pages.
- **Astryx** (Meta's design system, MIT): plugin and CLI. For React app and dashboard builds; run `astryx init` only inside a new project folder, never in this repo.
- **Hairline** (MIT): hairline-adopt and hairline-create, for isometric line figures that react to the cursor. Fits our line-and-construction look.
- **21st MCP** (ISC): plugin installed; it needs a free API key that Zayn sets himself. Until then, 21st components install through the shadcn CLI.
- **Unslop** (CC BY 4.0): runs on every website or app screen before it ships, next to the anti-slop gate. It finds AI-looking UI and rebuilds each screen in 9 steps.

## Saving usage credits (Zayn, 3 Dec)
- One chat per job. Long chats re-send their whole history on every message, so the cost climbs once a chat gets long.
- Opus plans and judges; Sonnet builds; Haiku runs errands. Routine work does not need Opus.
- Replies stay short: no recaps or filler. Read only what a step needs (crop screenshots, use `head` and `grep`, never dump whole files).
- No "token saver" skills (Caveman and similar): independent tests found about 8.5% savings, not 65%, and the skill adds 1 to 1.5k tokens of rules to every turn.
- No keep-warm cache pinger: it spends credits while you're away, and Zayn often steps away for hours.

## Design Engineering Field Guide (Zayn, 4 Dec)
The 26 resources in `brand/learning/design-engineering-guide.md` are part of every website and app job (kickoff research, motion, accessibility, preflight) and are day 11 of the daily study rotation. Skill: may11leven-design-engineering.

## Reference added: con.rad (Zayn, 4 Dec)
conradhouse.dev, for showing taste openly (a public 'what we're looking at' board), Are.na in the sweep, and captions with a voice. Notes: `brand/learning/conradhouse.md`.

## Reference added: x6sense MyNotes (Zayn, 4 Dec)
Study for one motif carried everywhere (the text cursor), the palette shown with photos, a logomark safety-zone sheet, dot-matrix labels and full-touchpoint presentation. Skip its gradient AI cards and generic copy. Notes: `brand/learning/x6sense.md`.

## Lesson (9 Dec): ship gate before showing, not after
Try to break it No. 02 was shown to Zayn and its reel scheduled before `shipgate.py` had run; the gate then failed on missing KICKOFF picks, HUMAN.md, JOB.md and one over-saturated slide. Fixed the same day. Rule: run the ship gate before any draft goes to Zayn, and never schedule a post whose folder fails it.

## References added (Zayn, 9 Dec)
- **Motto symbols and Cresta** (`brand/learning/motto-symbols.md`): show every mark in its real home next to something familiar (an app icon beside Finder in the Dock); case studies run one element per frame, results as a list with one active row, the client's words last.
- **Oripio Pulsemind** (`brand/learning/oripio-pulsemind.md`): AI speaks in one line tied to the user's own data with one button to accept; real units and one next action per screen. Skip its rainbow AI gradients and glass.
- **Agent OS reel** (`brand/learning/agent-os-reel.md`): agents shown as a team with real counts; captions burned in.

## Evolve every piece (Zayn, 9 Dec: "our work is not evolving... everything feels the same with no creativity or innovation")
Diagnosis: posts after Same Day reused one formula (cream or dark page, serif headline, mono labels, chat bubbles, paper slip, closing question card) and explained too much.
1. No series template. Each new piece picks a format not used in our last 5 posts (object film, live website, a mark tested where it lives, a single image, sound-led piece, interactive tool). Name the format and the last 5 formats in KICKOFF.md.
2. At most one sentence on screen per frame; the caption carries the explaining.
3. Idea before layout: three rough directions that differ in format, not just colour. Zayn picks; the safest is not the default.
4. Motion first for reels: build the film, then pull stills from it, never the other way round.
5. Before showing, put the piece beside our last 5 posts and beside Motto. If it reads as ours-as-usual, it goes back.

## Standing method: the maceazy01 water app (Zayn, 10 Dec: "keep it as study and part of the workflow too")
Source: `brand/learning/maceazy01-water.md`. Applies to every app, product or UI concept and its post. Take the method, never the surface (no teal, lime or orange, no place, no faces).
1. **Problem with a clock.** Write one real, timed problem in INVENTORY.md first. Screens speak in specifics (times, counts, units), never labels.
2. **One metaphor owns every control.** Name it before any layout. Number, state and controls all obey it, even a toggle.
3. **Look, Feel, Respond** is the build brief: Look (match the design file exactly), Feel (how it moves), Respond (sound and haptics). Every motion piece carries a Feel line.
4. **Design file first, build second.** Figma frames with named colour styles come before code. Feel fixes start as a design change, then the build follows.
5. **Proof frame.** Post design beside build with a short checklist and one honestly unticked item.
6. **One question per mockup.** Live moment, input, device, settings, in hand; no filler angles.
7. **Presentation accent.** The world around the product gets one complement accent that never enters the UI. Choose it by the complement rule, not by copying a colour.
8. **Native input per device** (dial, Crown, haptic) on any multi-device concept.
9. **Dim to make room.** When a sheet opens, the figure behind it drops in contrast so the sheet reads first.

## Standing rule: this repo is public, so full product ideas stay private
- Full detail of a product idea (how it works, flows, data, partners, pricing, scores, test results) lives only in the Claude Project docs (`idea-vault`, `idea-selling-package`). It never goes into this repo.
- The repo may hold teaser-level text only: the problem, one sourced figure, one line of direction, the services in play. No product name, no mechanism.
- Public posts follow the same line: show the problem and the proof, hold back the how. A client who wants the idea comes to us for it.
- Files committed before this rule that still hold full detail: `brand/ideas/weekly-problems-01.md`, `brand/ideas/video-ideas-01.md`, `brand/ideas/idea-scan-2.md`, `brand/ideas/idea-scan-3-creators.md`, `brand/ideas/product-ideas.md`, `brand/ideas/flagship-01.md`. Making the repo private, or moving these out, is the founder's call.
- Weekly research runs save the full brief to the project only.
