"""Content-hash incremental corpus indexer."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


def content_hash(data: bytes):
    return hashlib.sha256(data).hexdigest()


def scan_directory(root):
    base = Path(root)
    manifest = {}
    for path in sorted(p for p in base.rglob("*") if p.is_file()):
        data = path.read_bytes()
        manifest[str(path.relative_to(base))] = {
            "sha256": content_hash(data),
            "size": len(data),
        }
    return manifest


def diff_manifests(old, new):
    added = sorted(set(new) - set(old))
    deleted = sorted(set(old) - set(new))
    updated = sorted(
        key for key in set(old) & set(new) if old[key].get("sha256") != new[key].get("sha256")
    )
    unchanged = sorted(
        key for key in set(old) & set(new) if old[key].get("sha256") == new[key].get("sha256")
    )
    return {"added": added, "deleted": deleted, "updated": updated, "unchanged": unchanged}


def save_manifest(manifest, path):
    Path(path).write_text(json.dumps(manifest, indent=2, sort_keys=True), encoding="utf-8")
    return path


def load_manifest(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def sync(root, manifest_path):
    new_manifest = scan_directory(root)
    old_manifest = load_manifest(manifest_path) if Path(manifest_path).exists() else {}
    delta = diff_manifests(old_manifest, new_manifest)
    save_manifest(new_manifest, manifest_path)
    return {"delta": delta, "manifest": new_manifest}
