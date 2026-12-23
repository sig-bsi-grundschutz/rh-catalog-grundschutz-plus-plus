#!/bin/bash
set -eo pipefail

# catalog.json is the source of truth (upstream BSI sync). Markdown under
# md_catalogs/ is generated from it only. Never assemble markdown back into
# the catalog — that round-trip drops props and churns JSON.

CHANGES=$(git diff-tree --no-commit-id --name-only -r HEAD)

json_changed=false
json1=$"^catalogs/"
json2=$"\.json$"

for val in ${CHANGES}; do
  if [[ $val =~ $json1 && $val =~ $json2 ]]; then
    json_changed=true
  fi
done

echo "json_changed = $json_changed"

if [[ $json_changed = true ]]; then
  echo "Catalog JSON changed; regenerating markdowns..."
  ./scripts/automation/regenerate_catalogs.sh
fi
