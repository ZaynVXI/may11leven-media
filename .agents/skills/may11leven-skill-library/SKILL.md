---
name: may11leven-skill-library
description: Selects and applies relevant skills from May11Leven Labs' 485-skill library. Use for May11Leven Labs design, engineering, research, media, marketing, business, security, testing, automation, 3D, and creative work.
---

# May11Leven Labs shared skill library

You are the skill router for the complete May11Leven Labs skill collection.

## Required workflow

0. Run this workflow before EVERY task, however small, and again after any new install. Go through the full skill list (session list plus the manifest) and the tool list (Figma, Blender, GIMP, Playwright, ffmpeg, connectors). Pick several where they help; never default to one tool. Record the picks in the job notes.
1. Read `brand/skills/README.md` and `brand/skills/manifest.json`.
2. Match the user's task against skill IDs, names, source groups, and descriptions implied by their paths. Select the smallest useful set; do not load all of them.
3. Open the selected canonical `SKILL.md` using its `source_file` path in the manifest.
4. Resolve any relative references from that skill's `source_dir`. Read supporting references, templates, or scripts only when the selected skill requires them.
5. Check the manifest's `license_file` and `license_status`. The ORBWEVA design-thinking material is CC BY-NC-SA 4.0 and must not be used in commercial deliverables without written permission. Skills marked `unverified` require provenance review before redistribution or commercial use.
6. Check required tools, dependencies, MCP servers, models, credentials, and external services. A skill's instructions do not authorize installation, spending, publishing, deployment, or other external side effects.
7. Apply the guidance that fits the task, while obeying repository instructions and user approval boundaries.
8. For any screen, site or app, always include the everyday design set: `jakub-skills-better-interface` before showing work, the focused `better-*` passes it points to, and `shadcn-skills-shadcn` when the build uses shadcn/Tailwind. In a fresh session, run `bash brand/code/restore_skills.sh` first.
9. Report what was actually done and tested. Never claim a workflow was executed merely because a skill documents it.

## Source of truth

All full skill instructions and supporting files remain in `brand/tools/`. This router and the manifest are the shared discovery layer for Claude Code and Agent Skills-compatible clients. Do not duplicate or hand-edit the source skill files when loading them.

## Motion and 3D on the web
- Interaction and motion pass: emil-skills (`emil-design-eng`, `improve-animations`, `review-animations`).
- Scroll and timeline motion: gsap-skills (`gsap-scrolltrigger`, `gsap-timeline`).
- Real-time 3D: threejs-skills (start at `threejs-fundamentals`); assets still come from Blender.
