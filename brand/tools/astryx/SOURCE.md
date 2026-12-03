# Source
- Repo: https://github.com/meta/astryx (commit d232868). Licence: MIT (Meta Platforms). Beta. React 19 + StyleX; 150+ accessible components, theming via CSS custom properties, dark mode, templates. Docs: https://astryx.atmeta.com
- Installed: the Claude Code plugin (`claude plugin marketplace add meta/astryx && claude plugin install astryx@astryx`) and the CLI (`npm i -g @astryxdesign/cli`, v0.7.17).
- Run `npx @astryxdesign/cli init` ONLY inside a new React project folder (a client app), never in this repo root: init writes its guide into AGENTS.md/CLAUDE.md.
- Fit: app and dashboard builds where accessibility and a full component set matter. Restyle with a project theme (our colours, type); never ship the default look.
