"""Command line: ``python -m larmorx_testdata {list,fetch,verify,index,cache-dir}``."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from larmorx_testdata.catalog import TIERS, default_catalog
from larmorx_testdata.fetch import cache_dir, fetch_all, get, local_path, sha256_of


def _selection(args: argparse.Namespace):
    catalog = default_catalog()
    if args.paths:
        return [catalog[p] for p in args.paths]
    return catalog.select(tier=args.tier, tags=args.tag or (), collection=args.collection)


def _human(n: float) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024
    raise AssertionError


def cmd_list(args: argparse.Namespace) -> int:
    entries = _selection(args)
    for e in entries:
        where = "repo" if e.in_repo else ("cached" if local_path(e).exists() else "remote")
        print(f"{e.tier:<8} {_human(e.size):>9}  {where:<6}  {e.path}")
    total = sum(e.size for e in entries)
    print(f"{len(entries)} files, {_human(total)}", file=sys.stderr)
    return 0


def cmd_fetch(args: argparse.Namespace) -> int:
    entries = _selection(args)
    paths = fetch_all(entries, jobs=args.jobs)
    print(f"{len(paths)} files available (cache: {cache_dir()})", file=sys.stderr)
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    bad = 0
    for e in _selection(args):
        path = local_path(e)
        if not path.exists():
            if e.in_repo:
                print(f"MISSING   {e.path}")
                bad += 1
            continue
        if sha256_of(path) != e.sha256:
            print(f"MISMATCH  {e.path}")
            bad += 1
    print("ok" if not bad else f"{bad} problem(s)", file=sys.stderr)
    return 1 if bad else 0


def cmd_index(args: argparse.Namespace) -> int:
    from larmorx_testdata.index import build_index, write_index

    path = write_index(build_index(default_catalog(), tier=args.tier))
    print(f"wrote {path}", file=sys.stderr)
    return 0


def cmd_path(args: argparse.Namespace) -> int:
    for e in _selection(args):
        print(get(e))
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m larmorx_testdata")
    sub = parser.add_subparsers(dest="command", required=True)

    def selection_args(p: argparse.ArgumentParser) -> None:
        p.add_argument("paths", nargs="*", help="catalog paths (default: everything selected)")
        p.add_argument("--tier", choices=TIERS, default="smoke", help="largest tier to include")
        p.add_argument("--tag", action="append", help="require this tag (repeatable)")
        p.add_argument("--collection", help="only this collection")

    p = sub.add_parser("list", help="list files")
    selection_args(p)
    p.set_defaults(func=cmd_list)
    p = sub.add_parser("fetch", help="download files into the cache")
    selection_args(p)
    p.add_argument("--jobs", type=int, default=4)
    p.set_defaults(func=cmd_fetch)
    p = sub.add_parser("verify", help="re-hash local files against the catalog")
    selection_args(p)
    p.set_defaults(func=cmd_verify)
    p = sub.add_parser("path", help="print local paths (downloading if needed)")
    selection_args(p)
    p.set_defaults(func=cmd_path)
    p = sub.add_parser("index", help="regenerate catalog/index.json (needs nibabel)")
    p.add_argument("--tier", choices=TIERS, default="full")
    p.set_defaults(func=cmd_index)
    p = sub.add_parser("cache-dir", help="print the cache directory")
    p.set_defaults(func=lambda _: print(cache_dir()) or 0)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
