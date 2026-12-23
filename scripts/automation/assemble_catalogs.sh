#!/bin/bash
# Legacy helper — not used by CI.
#
# This repo treats catalogs/*/catalog.json as source of truth (upstream sync).
# Develop/main automation only runs regenerate_catalogs.sh. Do not assemble
# markdown into catalog.json; trestle assemble drops props and rewrites JSON.
set -eo pipefail

echo "assemble_catalogs.sh is disabled: catalog.json is never built from markdown." >&2
echo "Use regenerate_catalogs.sh after catalog JSON changes." >&2
exit 1
