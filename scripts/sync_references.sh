#!/usr/bin/env bash
# Sync the trusted sources into _references/ (ignored by git).
# Run from the repository root:  ./scripts/sync_references.sh
# Re-run any time to pull the latest upstream changes.
#
# Format: "<repo url>|<local folder>|<branch>" (empty branch = repo default)
# If a folder was first cloned on another branch, delete it and re-run to switch.

set -e

cd "$(dirname "$0")/.."
mkdir -p _references
cd _references

SOURCES=(
  "https://github.com/entur/nordic-netex-documentation.git|nordic-netex-documentation|"
  "https://github.com/entur/nordic-netex-ontology.git|nordic-netex-ontology|"
  "https://github.com/TransmodelEcosystem/NeTEx.git|NeTEx|v2.0"
  "https://github.com/TransmodelEcosystem/SIRI.git|SIRI|v2.3"
)

for entry in "${SOURCES[@]}"; do
  IFS='|' read -r url name branch <<< "$entry"
  if [ -d "$name/.git" ]; then
    current=$(git -C "$name" rev-parse --abbrev-ref HEAD)
    if [ -n "$branch" ] && [ "$current" != "$branch" ]; then
      echo "!! $name is on '$current', expected '$branch'. Delete _references/$name and re-run."
      continue
    fi
    echo "→ Updating $name${branch:+ ($branch)}"
    git -C "$name" pull --ff-only 2>&1 | sed 's/^/    /'
  else
    echo "→ Cloning $name${branch:+ ($branch)}"
    git clone --depth 1 ${branch:+--branch "$branch"} "$url" "$name" 2>&1 | sed 's/^/    /'
  fi
done

echo ""
echo "Done. Trusted sources available in _references/:"
ls -1
