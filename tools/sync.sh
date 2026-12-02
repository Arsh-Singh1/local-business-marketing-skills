#!/bin/sh
# Copies the shared helpers into every skill that uses them, so each skill works when installed on its own.
set -e
cd "$(dirname "$0")/.."
for d in skills/*/; do
  rm -rf "$d/scripts"
  if grep -q "scripts/local.py" "$d/SKILL.md"; then mkdir -p "$d/scripts"; cp scripts/local.py scripts/mobile_check.py "$d/scripts/"; fi
done
echo "synced"
