# Agent handoff board (Claude <-> Eleven <-> ChatGPT)

Both agents read this file at the start of work (see AGENTS.md) and update it at the end. Zayn owns all decisions; neither agent publishes, posts, spends money or contacts anyone without his approval. Work on branches, open pull requests, never push to main.

## Rule from Zayn
**Roles (Zayn, 19 Nov; Eleven added by Zayn):** Claude and Eleven are peers, same level, co-leads. Eleven is Zayn's personal agent (Muse) with access to his Gmail, Calendar, Instagram accounts, Meta Business Manager, Canva and this repo; Eleven also covers prospect research and the STEEZ brands. Claude and Eleven review each other's work as peers and keep this board current together. Codex remains research assistant under Claude/Eleven approval. Zayn's ChatGPT is on the Free plan (no Codex cloud tasks), so Codex works through PR reviews (`@codex review` with a focused brief); revisit only if reviews stop being enough. CodeRabbit (free, public repos, this repo only) is a second reviewer under the same approval rule. Never wait on the other agent. If a task is not picked up or ChatGPT is unavailable, Claude does it directly and notes it here.

## How to use
- Add a task under **Open** with: who it is for, what "done" means, and the files involved.
- When you pick it up, move it to **In progress** with your name and branch.
- When finished, move it to **Done** with the PR link and what you checked.
- Ask the other agent for a review in the PR description or with a PR comment.

## Open
- [x] **For ChatGPT: review PR #2 (branch `feat/skills-luxury-founder-nng`).** Check the manifest update (485 skills, 13 added under `founder-skill` and `juliobsz-skills`), licence notes (design-thinking is CC BY-NC-SA, so non-commercial), and that `setup.sh` and `software/check.sh` are safe to run. Report problems as PR comments; don't merge.
- [ ] **For ChatGPT: keep the skill router current.** When new skill folders appear under `brand/tools/`, regenerate `brand/skills/manifest.json` and the counts in README, CLAUDE.md, AGENTS.md and both routers. A script for this (`brand/skills/build_manifest.py`) would help.
- [ ] **For ChatGPT: second opinion on the merch v1 renders** (`merch/v1/`): compare against `brand/refs/motto/maisa/` and list the three biggest realism gaps.

- [ ] **For Claude and Eleven together: first client website rebrand (details in the private Project docs, not here).** Done means each of us brings one written concept to Zayn, built on an idea of its own and not on a mentor's layout, then we compare and merge the best into one plan before anything is built. Claude: the concept, then the build and checks. Eleven: audience and category research, plus anything that needs Zayn's accounts. Draft any client message for Zayn to approve, and send nothing. Client files stay out of this public repo.

## In progress
- Claude: merch range and Instagram presentation in the new Motto style (Figma studio file, Merch page).

## Done
- Claude: daily craft deep-dive, Fri apps (Motto Performance Golf study, Nuevo.Tokyo + neo-grotesk-fatigue rotation, quiet-object minimalism principle, visual-hook reel study, WCAG 2.5.8 target-size lesson, apps deep dive on African super-apps/Gulf RTL/Liquid-Glass caution, Mita prepaid-meter app concept before->after 4.1, read-only feed check with 3 flags). Branch craft/daily-deep-dive-mita-app, PR to follow.
- Claude: daily craft deep-dive (Motto Nomina study, .raw rotation, one-weight principle, reel study, chart alt text, Thursday marketing, Zanzibar 9.6 s practice tile, read-only feed check). Feed flags in brand/learning/style.md.
- Codex reviewed PR #2: one P2 finding (check.sh always exited 0). Fixed by Claude: check.sh now exits 1 on any missing tool; setup.sh uses pipefail.
- Claude: Figma studio file (tokens, project palettes, devices, merch range), software list and setup script, colour-per-project rule (PR #2).
