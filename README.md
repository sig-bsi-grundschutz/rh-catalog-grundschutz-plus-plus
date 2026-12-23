# rh-catalog-grundschutz-plus-plus

OSCAL catalog tip for [BSI Grundschutz++](https://github.com/BSI-Bund/Stand-der-Technik-Bibliothek): keep the upstream catalog **unchanged**, and expose a human-readable Markdown tree for browsing and for [compliance-trestle agile authoring](https://github.com/IBM/compliance-trestle-agile-authoring).

This repo does **not** edit, extend, or reinterpret catalog content. Profile selection and component implementations live in sibling repos (`rh-profile-grundschutz-plus-plus`, `rh-component-definition-grundschutz-plus-plus`).

| Path | Role |
| --- | --- |
| `catalogs/grundschutz-plus-plus/catalog.json` | Exact OSCAL catalog synced from BSI |
| `md_catalogs/grundschutz-plus-plus/` | Generated Markdown (one file per control, by human label) |
| `md_catalogs/.by-id/grundschutz-plus-plus/` | Same controls as OSCAL `id` symlinks (trestle layout; CI generate-only) |
| `upstream.env` | Upstream repo/path/ref used by the sync workflow |

- [View catalog markdown](#view-catalog-markdown)
- [Sync catalog from upstream](#sync-catalog-from-upstream)
- [Schema lint](#schema-lint)
- [References](#references)

-----

##### View catalog markdown

Navigate to `md_catalogs/grundschutz-plus-plus/`, then descend by human **label** (e.g. `GEB/GEB.1/GEB.1.1.1.md`). Those are the real Markdown files (so GitHub shows content); do not hand-edit them — regenerate after a catalog sync. `md_catalogs/.by-id/grundschutz-plus-plus/` mirrors the same controls under OSCAL `id` (`_<uuid>`) as symlinks for trestle layout. CI only **generates** markdown from `catalog.json` — it never assembles markdown back into the catalog.

<details>
<summary>visual</summary>
<img src="drawio/ss.view-markdown.png" width="500" height="600">
</details>

-----

##### Sync catalog from upstream

Catalog updates come only from BSI. [`.github/workflows/upstream-catalog-watch.yml`](.github/workflows/upstream-catalog-watch.yml) watches the resolved catalog configured in [`upstream.env`](upstream.env) daily. When it changes, automation opens or updates a PR to `develop` with the new `catalogs/grundschutz-plus-plus/catalog.json`. After merge, the develop push workflow regenerates `md_catalogs/`.

Manual fallback: copy the upstream resolved catalog into `catalogs/grundschutz-plus-plus/catalog.json` on a branch from `develop`, open a PR, and merge. Or run **Actions → Upstream catalog watch → Run workflow**.

<img src="drawio/update-catalog.drawio.png">

<details>
<summary>manual sync screenshots</summary>

###### 1. navigate to develop branch location of catalog in repo.

<details>
<summary>visual</summary>
<img src="drawio/ss.update-catalog.drawio.png" width="500" height="600">
</details>

###### 2. copy updated catalog to repo.

<details>
<summary>visual</summary>
<img src="drawio/ss.copy-catalog.drawio.png" width="500" height="600">
</details>

###### 3. compare & pull request

<details>
<summary>visual</summary>
<img src="drawio/ss.compare-and-pull-request.drawio.png" width="500" height="600">
</details>

###### 4. create pull request

<details>
<summary>visual</summary>
<img src="drawio/ss.create-pull-request.drawio.png" width="500" height="600">
</details>

###### 5. merge pull request

<details>
<summary>visual</summary>
<img src="drawio/ss.merge-pull-request.drawio.png" width="500" height="600">
</details>

###### 6. confirm merge

<details>
<summary>visual</summary>
<img src="drawio/ss.merge-pull-request.drawio.png" width="500" height="600">
</details>

</details>

-----

##### Schema lint

[`.github/workflows/oscal-schema-lint.yml`](.github/workflows/oscal-schema-lint.yml) runs on PRs/pushes that touch `catalogs/**/*.json` (and on manual dispatch). It validates each catalog JSON with:

1. **NIST OSCAL** via [`oscal-cli`](https://github.com/metaschema-framework/oscal-cli) (same approach as [BSI-Bund/Stand-der-Technik-Bibliothek#120](https://github.com/BSI-Bund/Stand-der-Technik-Bibliothek/pull/120))
2. **BSI overlay** via [`check-jsonschema`](https://github.com/python-jsonschema/check-jsonschema) against [`bsi_oscal_overlay_schema.json`](https://github.com/BSI-Bund/Stand-der-Technik-Bibliothek/blob/main/documentation/schemas/bsi_oscal_overlay_schema.json) from upstream `main`

-----

##### References

- Upstream: [BSI-Bund/Stand-der-Technik-Bibliothek](https://github.com/BSI-Bund/Stand-der-Technik-Bibliothek) (`control_layer/Grundschutz++/`)
- Tooling: [compliance-trestle agile authoring](https://github.com/IBM/compliance-trestle-agile-authoring)
- Template origin: [compliance-trestle-template-catalog](https://github.com/IBM/compliance-trestle-template-catalog)
