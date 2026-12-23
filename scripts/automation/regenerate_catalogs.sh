#!/bin/bash
set -eo pipefail

source config.env

# Generate into UUID layout, then move real files to label paths and leave
# .by-id as symlinks (GitHub-friendly browse). See link_catalog_by_label.py.
# One-way only: catalog.json → markdown. CI never assembles the reverse.
BY_ID="md_catalogs/.by-id/${CATALOG}"

echo "Regenerating ${CATALOG} into ${BY_ID}"
trestle author catalog-generate --name "$CATALOG" --output "$BY_ID" --force-overwrite

echo "Materializing label tree at md_catalogs/${CATALOG} (UUID paths become symlinks)"
python3 scripts/automation/link_catalog_by_label.py --catalog "$CATALOG"
