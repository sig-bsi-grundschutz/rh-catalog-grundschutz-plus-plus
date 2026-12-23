#!/bin/bash
set -eo pipefail

source config.env

# Assemble from UUID tree only. Label symlinks under md_catalogs/${CATALOG}
# are browse-only; assembling them would invent groups named GC/REA/... .
BY_ID="md_catalogs/.by-id/${CATALOG}"

version_tag=$1
if [ "${version_tag}" != "" ]; then 
	echo "Assembling ${CATALOG} with version ${version_tag}"
	trestle author catalog-assemble --set-parameters --markdown "$BY_ID" --output "$CATALOG" --version "$version_tag" 
else
	echo "Assembling ${CATALOG}"
	trestle author catalog-assemble --set-parameters --markdown "$BY_ID" --output "$CATALOG"
fi
