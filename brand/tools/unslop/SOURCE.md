# Source
- Repo: https://github.com/heydamir/unslop (commit 620163e). Licence: CC BY 4.0. Credit "unslop by Damir Sokolovsky (@heydamir)" when we describe the method publicly.
- Installed as a Claude Code plugin: `claude plugin marketplace add heydamir/unslop && claude plugin install unslop@heydamir`. This folder is a backup copy; don't also copy it into ~/.claude/skills while the plugin is installed, or /unslop runs the copy instead.
- Scripts (checked): snapshot.mjs saves a local page snapshot with Playwright; story.mjs records before/after frames on a local 127.0.0.1 server and joins them with ffmpeg. No settings, credentials or outside services.
