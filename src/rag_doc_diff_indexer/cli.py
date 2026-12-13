"""CLI for rag-doc-diff-indexer."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import scan_directory, sync


def build_parser():
    p = argparse.ArgumentParser(
        prog="rag-doc-diff-indexer", description="Incremental content-hash corpus indexer."
    )
    sub = p.add_subparsers(dest="command", required=True)
    scan = sub.add_parser("scan", help="scan a directory and print/write manifest")
    scan.add_argument("root", type=Path)
    scan.add_argument("--output", "-o", type=Path)
    diff = sub.add_parser("sync", help="diff against a manifest and rewrite it")
    diff.add_argument("root", type=Path)
    diff.add_argument("--manifest", type=Path, required=True)
    diff.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.command == "scan":
            manifest = scan_directory(args.root)
            if args.output:
                args.output.write_text(
                    json.dumps(manifest, indent=2, sort_keys=True), encoding="utf-8"
                )
                print(f"wrote {args.output} ({len(manifest)} files)")
            else:
                print(json.dumps(manifest, indent=2, sort_keys=True))
            return 0
        result = sync(args.root, args.manifest)
        print(json.dumps(result["delta"], indent=2) if args.json else result["delta"])
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
