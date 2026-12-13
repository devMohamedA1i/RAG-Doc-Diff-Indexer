"""Incremental content-hash indexing."""

from .core import content_hash, diff_manifests, load_manifest, save_manifest, scan_directory, sync

__version__ = "0.1.0"
__all__ = [
    "content_hash",
    "diff_manifests",
    "load_manifest",
    "save_manifest",
    "scan_directory",
    "sync",
]
