# rag-doc-diff-indexer

Content-hash incremental indexer computing add/update/delete deltas for corpus syncs.
A Python package for RAG pipelines and local search that runs locally, with a test suite designed to pass completely offline.

## Problem

Re-indexing a whole corpus on every change is wasteful. Hash manifests make deltas explicit so pipelines embed only what changed.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Scan and sync:

```bash
rag-doc-diff-indexer scan ./docs --output manifest.json
rag-doc-diff-indexer sync ./docs --manifest manifest.json --json
```

3. Python API:

```python
from rag_doc_diff_indexer import scan_directory, diff_manifests

print(diff_manifests(old, scan_directory("./docs")))
```

## Architecture

Files are hashed with SHA-256 into a JSON manifest keyed by relative path. Deltas classify added, deleted, updated (hash changed), and unchanged paths.

## Usage

CLI commands: `scan ROOT [--output PATH]` and `sync ROOT --manifest PATH [--json]`.

## License

Apache-2.0. See [LICENSE](LICENSE).
