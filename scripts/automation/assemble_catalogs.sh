#!/bin/bash
set -eo pipefail

source config.env

# Assemble from UUID tree only (.by-id symlinks into label files). Assembling
# md_catalogs/${CATALOG} would invent groups named GC/REA/... .
BY_ID="md_catalogs/.by-id/${CATALOG}"

version_tag=$1
if [ "${version_tag}" != "" ]; then 
	echo "Assembling ${CATALOG} with version ${version_tag}"
	trestle author catalog-assemble --set-parameters --markdown "$BY_ID" --output "$CATALOG" --version "$version_tag" 
else
	echo "Assembling ${CATALOG}"
	trestle author catalog-assemble --set-parameters --markdown "$BY_ID" --output "$CATALOG"
fi
