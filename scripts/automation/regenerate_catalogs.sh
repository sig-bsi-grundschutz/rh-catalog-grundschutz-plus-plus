#!/bin/bash
set -eo pipefail

source config.env

# Canonical markdown uses OSCAL ids (BSI Zielbild _<uuid>). Humans browse
# label symlinks under md_catalogs/${CATALOG}/ — see link_catalog_by_label.py.
BY_ID="md_catalogs/.by-id/${CATALOG}"

echo "Regenerating ${CATALOG} into ${BY_ID}"
trestle author catalog-generate --name "$CATALOG" --output "$BY_ID" --force-overwrite

echo "Building label symlink tree at md_catalogs/${CATALOG}"
python3 scripts/automation/link_catalog_by_label.py --catalog "$CATALOG"
