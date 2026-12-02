#!/usr/bin/env bash
# Copy vendored everyday skills into ~/.claude/skills for this session.
# Skips names the account already provides. Run from the repo root.
set -euo pipefail
dst="$HOME/.claude/skills"; mkdir -p "$dst"
skip=" frontend-design docx pdf pptx xlsx skill-creator web-artifacts-builder "
# hallmark is a single skill folder; the rest hold one folder per skill.
[ -f brand/tools/hallmark/SKILL.md ] && { rm -rf "$dst/hallmark"; cp -r brand/tools/hallmark "$dst/hallmark"; }
for root in brand/tools/anthropic-skills brand/tools/jakub-skills brand/tools/shadcn-skills brand/tools/claude-42 brand/tools/emil-skills brand/tools/gsap-skills brand/tools/threejs-skills; do
  for d in "$root"/*/; do
    n=$(basename "$d"); [ -f "$d/SKILL.md" ] || continue
    case "$skip" in *" $n "*) continue;; esac
    [ -e "$dst/$n" ] && [ "${UPDATE:-0}" != 1 ] && continue
    rm -rf "$dst/$n"
    cp -r "$d" "$dst/$n"
  done
done
echo "skills in $dst: $(ls "$dst" | wc -l)"
