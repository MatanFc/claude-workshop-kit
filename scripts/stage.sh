#!/usr/bin/env bash
# Move the demo repo to another workshop stage, keeping a copy of what Claude made.
#
# Usage, from the os-course-demo folder:
#   ../claude-workshop-kit/scripts/stage.sh 2
#
# What it does:
#   1. Copies new or changed files under assignments/ and grading/ to ../runs/<stage>-<time>/
#      so you can compare the runs later.
#   2. Switches to branch stage-<N> and removes those files, so the next run starts clean.
# Your own Claude Code settings (.claude/settings.local.json) are left alone.

set -euo pipefail
N="${1:?usage: stage.sh <0-5>}"
git rev-parse --verify --quiet "stage-$N" >/dev/null \
    || git rev-parse --verify --quiet "origin/stage-$N" >/dev/null \
    || { echo "No branch stage-$N here. Run this from the os-course-demo folder."; exit 1; }

current="$(git rev-parse --abbrev-ref HEAD)"
changed="$(git ls-files --others --modified --exclude-standard -- assignments grading)"
if [ -n "$changed" ]; then
    dest="../runs/${current}-$(date +%H%M%S)"
    mkdir -p "$dest"
    printf '%s\n' "$changed" | while IFS= read -r f; do
        [ -f "$f" ] || continue
        mkdir -p "$dest/$(dirname "$f")"
        cp "$f" "$dest/$f"
    done
    echo "Saved this run to $dest"
fi

git checkout -q -f "stage-$N"
git clean -fdq -- assignments grading
echo "Now on stage-$N."
echo "Start a NEW Claude Code session (/exit, then run: claude) so it loads this stage's setup."
