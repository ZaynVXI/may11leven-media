#!/usr/bin/env bash
# Copy vendored everyday skills into ~/.claude/skills for this session.
# Skips names the account already provides. Run from the repo root.
set -euo pipefail
dst="$HOME/.claude/skills"; mkdir -p "$dst"
skip=" frontend-design docx pdf pptx xlsx skill-creator web-artifacts-builder "
# hallmark is a single skill folder; the rest hold one folder per skill.
[ -f brand/tools/hallmark/SKILL.md ] && { rm -rf "$dst/hallmark"; cp -r brand/tools/hallmark "$dst/hallmark"; }
for root in brand/tools/anthropic-skills brand/tools/jakub-skills brand/tools/shadcn-skills brand/tools/claude-42 brand/tools/emil-skills brand/tools/gsap-skills brand/tools/threejs-skills brand/tools/hairline-skills; do
  for d in "$root"/*/; do
    n=$(basename "$d"); [ -f "$d/SKILL.md" ] || continue
    case "$skip" in *" $n "*) continue;; esac
    [ -e "$dst/$n" ] && [ "${UPDATE:-0}" != 1 ] && continue
    rm -rf "$dst/$n"
    cp -r "$d" "$dst/$n"
  done
done
# Plugins (unslop, astryx, 21st): reinstall from their marketplaces when the CLI is present.
if command -v claude >/dev/null 2>&1; then
  for m in "heydamir/unslop unslop@heydamir" "meta/astryx astryx@astryx" "21st-dev/magic-mcp 21st@21st-dev"; do
    set -- $m; claude plugin list 2>/dev/null | grep -q "$2" || { claude plugin marketplace add "$1" >/dev/null 2>&1; claude plugin install "$2" >/dev/null 2>&1 || echo "plugin $2: install failed"; }
  done
fi
command -v astryx >/dev/null 2>&1 || npm i -g @astryxdesign/cli --no-audit --no-fund --loglevel=error >/dev/null 2>&1 || echo "astryx cli: install failed"
echo "skills in $dst: $(ls "$dst" | wc -l)"
