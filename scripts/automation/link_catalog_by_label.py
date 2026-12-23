#!/usr/bin/env python3
"""Build human-readable symlink tree for catalog markdown.

Trestle catalog-generate names paths from OSCAL ``id`` (BSI Zielbild:
``_<uuid>``). Humans browse prop ``label`` (e.g. ``GC.1.1``).

Canonical markdown (assemble/generate) lives under::

    md_catalogs/.by-id/<catalog>/

Readable symlinks (browse only; do not assemble) live under::

    md_catalogs/<catalog>/

Keeping trees separate avoids catalog-assemble double-loading controls
(``rglob`` over both UUID and label dirs).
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


def build_label_symlinks(*, by_id_root: Path, label_root: Path, catalog_json: Path) -> int:
    with catalog_json.open(encoding="utf-8") as fh:
        payload = json.load(fh)
    catalog = payload.get("catalog", payload)
    group_labels, control_labels = _index_labels(catalog)

    if not by_id_root.is_dir():
        raise SystemExit(f"by-id markdown root missing: {by_id_root}")

    if label_root.exists():
        shutil.rmtree(label_root)
    label_root.mkdir(parents=True)

    linked = 0
    for md_path in sorted(by_id_root.rglob("*.md")):
        if not md_path.is_file() or md_path.is_symlink():
            continue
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

        link_path = label_root.joinpath(*label_parts, f"{control_label}.md")
        link_path.parent.mkdir(parents=True, exist_ok=True)
        if link_path.exists() or link_path.is_symlink():
            raise SystemExit(f"duplicate label path: {link_path}")

        # Relative target so the tree stays relocatable inside the repo.
        target = os.path.relpath(md_path, start=link_path.parent)
        link_path.symlink_to(target)
        linked += 1

    return linked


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

    linked = build_label_symlinks(
        by_id_root=by_id_root,
        label_root=label_root,
        catalog_json=catalog_json,
    )
    print(f"Linked {linked} controls: {label_root} -> {by_id_root}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
