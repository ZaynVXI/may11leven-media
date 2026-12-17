# UI libraries, round 2 (sent by Zayn: "UI libraries you can always use for our work")

Source: Zayn's seven screen recordings plus a screenshot of a creator's list (Griffin Wooldridge, "6 more UI libraries worth bookmarking"). His blog post sums them up: https://griffinwooldridge.com/blog/react-ui-libraries-animation-dashboards-ai-agents
Frame sheets (no faces): `brand/refs/ui-libraries/`. All of these install through the shadcn CLI as source we own, then get restyled to each project's colours and type.

| Library | What it's for | Licence (checked) | When we use it |
|---|---|---|---|
| BoardUI (boardui.com) | 19 charts and 100+ dashboard components | MIT (already in our list) | dashboards, analytics, admin screens |
| Bencho (bencho.dev) | interactions you can drag, swipe and fling | reference only (already in our list) | the one tactile moment on a page |
| React Bits (reactbits.dev) | 165+ animated text, background and effect components; tools: Background Studio, Shape Magic, Texture Lab | MIT + Commons Clause: fine inside client sites and our own work, but we may not sell the components themselves | landing-page type moments, backgrounds, texture (dither, noise, ASCII) |
| Animate UI (animate-ui.com) | shadcn components animated with Motion: tabs, toggles, popovers, inputs, counters | MIT | everyday interface motion in apps and sites |
| Skiper UI (skiper-ui.com) | one-off showpiece components (scroll, cards, galleries, menus) | free components can be used in personal and commercial work with attribution; Pro ones are paid, so we skip them | a single hero moment; credit it when used |
| affectUI (affectui.com) | UI for AI agents: autonomy dial, approval gates, checkpoints you can rewind, agent graph, run controls, tool-call cards, decision inbox; one file each, no Tailwind needed | MIT for the 75 free items (repo flohoeller/affectui); Pro items are paid, so we skip them | every AI agent and automation product we design |
| Untitled UI React (untitledui.com/react) | React components matched to the Untitled UI Figma kit: tables, tabs, date pickers, charts, modals, marketing sections; built on React Aria | open-source components MIT; PRO components and the full Figma kit are paid, so we skip them | app and dashboard builds where Figma and code must match |
| ReUI (reui.io) | data grids, filters, kanban, stepper, tree and dashboard blocks (Radix or Base UI flavours) | free components MIT; Pro and Ultimate are paid, so we skip them | data-heavy dashboards and admin screens |
| Intent UI (intentui.com) | 83 React Aria components for forms, menus and overlays | open source (shadcn registry); check the licence file before shipping | accessible forms, menus, dialogs |
| Kibo UI (kibo-ui.com) | Gantt, kanban, calendars, code and rich-text editors, AI chat elements | MIT | complex app parts we'd otherwise build from scratch |
| Craftwork | animated React components with code and build prompts | not yet checked; read the licence before any use | one showpiece moment |
| unstill | motion components you can tweak in the browser | not yet checked; read the licence before any use | tuning motion before it goes into code |
| React Bits (reactbits.dev) | animated text, backgrounds and interactive components | free; the official repo is MIT + Commons Clause (use in our and client sites, never resell the components); Pro is paid, so we skip it | one text or cursor moment on a site |
| Aceternity UI (ui.aceternity.com) | hero effects, spotlight, 3D cards, sticky scroll | own Aceternity licence, with free and paid items; read the item's terms before client work | reference for one interaction; many effects are the stock "AI site" look |
| Magic UI (magicui.design) | 150+ animated components on shadcn/ui (marquee, number ticker, bento) | free components MIT; Pro templates paid, so we skip them | counters, marquees, small motion on shadcn builds |
| Fancy Components (fancycomponents.dev) | image trail, text highlighter, gravity physics, marquee along an SVG path (by Daniel Petho) | free and open source; licence file on GitHub still to read | playful type moments |
| HorizonX (horizonx.so) | paid subscription library: UI kits, Figma files, shaders, textures, mockups, three.js scenes, MCP for agents | no free tier ($24.99 to $99.99 a month), so we skip it under our free-tools rule; browsing is free, so study only | taste reference only |
| 21st.dev community (21st.dev/community/components) | community marketplace of shadcn/Tailwind components, blocks and hooks | community components are MIT per 21st's help docs; still check each component's own page before shipping | finding a specific component fast |

Round 3 (Zayn, 4 Dec): Untitled UI, ReUI, Intent UI, Kibo UI, Craftwork and unstill added, alongside shadcn/ui, Animate UI and 21st.dev, which were already in the list.

Round 4 (Zayn, 9 Dec): React Bits, Aceternity UI, Magic UI, Fancy Components, HorizonX. Warning: aurora backgrounds, spotlight beams, gradient borders and shimmer text from these libraries ARE the AI-slop look anti-slop flags. Use at most one effect per site, restyled to our colours, and only where it means something.

## Rules for using them
1. A library gives us the base, never the look. Restyle every piece to the project: our minimal colour rule, our type, one accent.
2. One showpiece per page at most (React Bits, Skiper, Bencho). The creator's own advice agrees: animate everyday parts with Animate UI and save the loud effect for one moment.
3. affectUI is the default starting point for agent products. Its autonomy dial ("Always ask / If risky / Full auto") and approval gates match our positioning on what an AI agent does when it's wrong or tricked.
4. Free tiers only. Note the licence of every component used in the job's CREDITS.md.
5. Run better-accessibility and a reduced-motion check on anything animated before it ships.

## Links (picked up by the kickoff scan)
- https://ui.shadcn.com
- https://www.untitledui.com/react
- https://intentui.com
- https://reui.io
- https://www.kibo-ui.com
- https://reactbits.dev
- https://magicui.design
- https://animate-ui.com
- https://ui.aceternity.com
- https://fancycomponents.dev
- https://21st.dev/community/components
- https://craftwork.design
- https://horizonx.so (paid, study only)
