"""Command-line interface for renamer."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Optional

from . import __version__
from .core import Rules, apply, plan


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="renamer",
        description="Batch-rename files. Dry-run by default; pass --apply to actually rename.",
    )
    parser.add_argument("directory", help="Folder containing files to rename.")
    parser.add_argument("--prefix", default="", help="Prepend to each name.")
    parser.add_argument("--suffix", default="", help="Insert before the extension.")
    parser.add_argument("--replace", action="append", nargs=2, default=[],
                        metavar=("OLD", "NEW"), help="Substring replacement (repeatable).")
    parser.add_argument("--lower", action="store_true", help="Lowercase the name body.")
    parser.add_argument("--upper", action="store_true", help="Uppercase the name body.")
    parser.add_argument("--space-to-dash", action="store_true", help="Replace spaces with dashes.")
    parser.add_argument("--sequence", action="store_true", help="Add a zero-padded sequence prefix.")
    parser.add_argument("--pad", type=int, default=2, help="Sequence padding width (default 2).")
    parser.add_argument("--ext", help="Only rename files with this extension, e.g. .jpg.")
    parser.add_argument("--apply", action="store_true", help="Actually rename (default: preview only).")
    parser.add_argument("--json", action="store_true", help="Emit JSON.")
    parser.add_argument("--version", action="version", version=f"renamer {__version__}")
    return parser


def main(argv: Optional[list[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    rules = Rules(
        prefix=args.prefix,
        suffix=args.suffix,
        replacements=[tuple(r) for r in args.replace],
        lower=args.lower,
        upper=args.upper,
        space_to_dash=args.space_to_dash,
        sequence=args.sequence,
        pad=args.pad,
        ext_filter=args.ext,
    )

    actions = plan(args.directory, rules)
    payload = {
        "dry_run": not args.apply,
        "total": len(actions),
        "ok": sum(a.status == "ok" for a in actions),
        "conflicts": sum(a.status == "conflict" for a in actions),
        "actions": [a.to_dict() for a in actions],
    }

    if args.apply:
        payload["renamed"] = apply(actions)

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        mode = "APPLY" if args.apply else "DRY-RUN (no changes made)"
        print(f"{mode} · {payload['ok']} ok, {payload['conflicts']} conflicts")
        for a in actions:
            mark = "✓" if a.status == "ok" else "✗"
            print(f"  {mark} {a.src.name}  ->  {a.dst.name}")
            if a.reason:
                print(f"      ({a.reason})")
    return 0
