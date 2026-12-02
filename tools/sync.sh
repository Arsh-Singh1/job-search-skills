#!/bin/sh
# Copies the shared helper into every skill that uses it, so each skill works when installed on its own.
set -e
cd "$(dirname "$0")/.."
for d in skills/*/; do
  rm -rf "$d/scripts"
  if grep -q "scripts/jobs.py" "$d/SKILL.md"; then mkdir -p "$d/scripts"; cp scripts/jobs.py "$d/scripts/jobs.py"; fi
done
echo "synced"
