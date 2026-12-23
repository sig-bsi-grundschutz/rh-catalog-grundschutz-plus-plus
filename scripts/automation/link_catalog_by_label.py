#!/usr/bin/env python3
"""Materialize human-readable catalog markdown; keep UUID paths as symlinks.

Trestle catalog-generate names paths from OSCAL ``id`` (BSI Zielbild:
``_<uuid>``). Humans browse prop ``label`` (e.g. ``GC.1.1``).

GitHub does not render symlink targets as file content — it only shows the
link text. So the **label tree holds the real files** (browse/edit on GitHub),
and ``md_catalogs/.by-id/<catalog>/`` keeps the UUID layout as symlinks into
that tree for ``catalog-assemble``.

Flow (after ``catalog-generate --force-overwrite`` into ``.by-id``)::

    md_catalogs/<catalog>/GC/GC.1/GC.1.1.md     # real file (moved)
    md_catalogs/.by-id/<catalog>/_…/_….md       # symlink -> label path

Do not assemble the label tree (group dirs would become GC/REA/…).
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path


def _prop(obj: dict, name: str) -> str | None:
    for prop in obj.get("props") or []:
        if prop.get("name") == name:
            return prop.get("value")
    return None


def _index_labels(catalog: dict) -> tuple[dict[str, str], dict[str, str]]:
    group_labels: dict[str, str] = {}
    control_labels: dict[str, str] = {}

    def walk_control(control: dict) -> None:
        label = _prop(control, "label")
        if not label:
            raise SystemExit(f"control {control.get('id')!r} missing prop label")
        control_labels[control["id"]] = label
        for child in control.get("controls") or []:
            walk_control(child)

    def walk_groups(groups: list | None) -> None:
        for group in groups or []:
            label = _prop(group, "label")
            if not label:
                raise SystemExit(f"group {group.get('id')!r} missing prop label")
            group_labels[group["id"]] = label
            for control in group.get("controls") or []:
                walk_control(control)
            walk_groups(group.get("groups"))

    walk_groups(catalog.get("groups"))
    return group_labels, control_labels


def materialize_label_tree(*, by_id_root: Path, label_root: Path, catalog_json: Path) -> int:
    with catalog_json.open(encoding="utf-8") as fh:
        payload = json.load(fh)
    catalog = payload.get("catalog", payload)
    group_labels, control_labels = _index_labels(catalog)

    if not by_id_root.is_dir():
        raise SystemExit(f"by-id markdown root missing: {by_id_root}")

    if label_root.exists():
        shutil.rmtree(label_root)
    label_root.mkdir(parents=True)

    # Snapshot paths first: we rename out of by-id while iterating.
    md_files = sorted(
        p for p in by_id_root.rglob("*.md") if p.is_file() and not p.is_symlink()
    )

    moved = 0
    for md_path in md_files:
        control_id = md_path.stem
        control_label = control_labels.get(control_id)
        if control_label is None:
            raise SystemExit(f"no label for control id {control_id!r} ({md_path})")

        rel_parent = md_path.parent.relative_to(by_id_root)
        label_parts: list[str] = []
        for part in rel_parent.parts:
            group_label = group_labels.get(part)
            if group_label is None:
                raise SystemExit(f"no label for group id {part!r} (under {md_path})")
            label_parts.append(group_label)

        label_path = label_root.joinpath(*label_parts, f"{control_label}.md")
        label_path.parent.mkdir(parents=True, exist_ok=True)
        if label_path.exists() or label_path.is_symlink():
            raise SystemExit(f"duplicate label path: {label_path}")

        # Real file at label path (GitHub shows content). UUID path becomes symlink.
        md_path.rename(label_path)
        target = os.path.relpath(label_path, start=md_path.parent)
        md_path.symlink_to(target)
        moved += 1

    return moved


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--catalog",
        required=True,
        help="Catalog name (directory under catalogs/ and md_catalogs/)",
    )
    parser.add_argument(
        "--trestle-root",
        type=Path,
        default=Path.cwd(),
        help="Trestle workspace root (default: cwd)",
    )
    args = parser.parse_args(argv)

    root = args.trestle_root.resolve()
    catalog = args.catalog
    by_id_root = root / "md_catalogs" / ".by-id" / catalog
    label_root = root / "md_catalogs" / catalog
    catalog_json = root / "catalogs" / catalog / "catalog.json"

    if not catalog_json.is_file():
        raise SystemExit(f"catalog json missing: {catalog_json}")

    moved = materialize_label_tree(
        by_id_root=by_id_root,
        label_root=label_root,
        catalog_json=catalog_json,
    )
    print(f"Materialized {moved} controls at {label_root}; UUID symlinks under {by_id_root}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
