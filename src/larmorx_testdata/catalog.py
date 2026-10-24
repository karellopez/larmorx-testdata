"""The catalog: every test file, where it comes from, its hash, licence and properties.

Hand-curated collections live in ``catalog/*.toml``; properties extracted from the files
(format, data type, shape, orientation codes, ...) live in the generated ``catalog/index.json``.
"""

from __future__ import annotations

import json
import os
import re
import tomllib
from collections.abc import Callable, Iterable, Iterator, Mapping
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path
from typing import Any

#: Tiers, smallest first. Selecting a tier includes every smaller tier.
TIERS = ("smoke", "standard", "full")

#: Overrides the repository root (the directory that holds ``catalog/`` and ``data/``).
ROOT_ENV = "LARMORX_TESTDATA_ROOT"


def _repo_root() -> Path:
    if env := os.environ.get(ROOT_ENV):
        return Path(env)
    # Editable install or a checkout: src/larmorx_testdata/catalog.py -> repository root.
    return Path(__file__).resolve().parents[2]


#: Root of this repository. Install the package in editable mode (``pip install -e``) or set
#: ``LARMORX_TESTDATA_ROOT``, so that it points at a checkout.
REPO_ROOT = _repo_root()

_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_PATH = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._+-]*(/[A-Za-z0-9][A-Za-z0-9._+-]*)*$")


class CatalogError(ValueError):
    """The catalog is malformed or inconsistent."""


@dataclass(frozen=True)
class Collection:
    """A group of files from one source (an OpenNeuro dataset, a template, a generator, ...)."""

    id: str
    title: str
    licence: str
    source_url: str
    description: str = ""
    citation: str = ""
    version: str = ""
    #: the dataset's DOI (``10.18112/openneuro.ds005454.v1.0.0``), where it has one
    doi: str = ""


@dataclass(frozen=True)
class FileEntry:
    """One test file.

    ``path`` is the file's stable identifier and its location in the logical data tree.
    Files with ``urls`` are downloaded into the cache; files without are committed under
    ``data/`` in this repository.
    """

    path: str
    sha256: str
    size: int
    collection: Collection
    tier: str
    urls: tuple[str, ...] = ()
    tags: frozenset[str] = frozenset()
    description: str = ""
    properties: Mapping[str, Any] = field(default_factory=dict)

    @property
    def in_repo(self) -> bool:
        return not self.urls

    @property
    def name(self) -> str:
        return self.path.rsplit("/", 1)[-1]

    @property
    def licence(self) -> str:
        return self.collection.licence

    def in_tier(self, tier: str) -> bool:
        """Whether this file belongs to ``tier`` (tiers include every smaller tier)."""
        return TIERS.index(self.tier) <= TIERS.index(tier)


@dataclass(frozen=True)
class Catalog:
    collections: Mapping[str, Collection]
    files: tuple[FileEntry, ...]

    def __iter__(self) -> Iterator[FileEntry]:
        return iter(self.files)

    def __len__(self) -> int:
        return len(self.files)

    def __getitem__(self, path: str) -> FileEntry:
        for entry in self.files:
            if entry.path == path:
                return entry
        raise KeyError(path)

    def select(
        self,
        *,
        tier: str = "full",
        tags: Iterable[str] = (),
        collection: str | None = None,
        where: Callable[[FileEntry], bool] | None = None,
    ) -> list[FileEntry]:
        """Files in ``tier`` that carry all ``tags``, optionally filtered further."""
        if tier not in TIERS:
            raise ValueError(f"unknown tier {tier!r}; expected one of {TIERS}")
        wanted = frozenset(tags)
        return [
            f
            for f in self.files
            if f.in_tier(tier)
            and wanted <= f.tags
            and (collection is None or f.collection.id == collection)
            and (where is None or where(f))
        ]


def _require(table: Mapping[str, Any], key: str, kind: type, where: str) -> Any:
    if key not in table:
        raise CatalogError(f"{where}: missing '{key}'")
    value = table[key]
    if not isinstance(value, kind):
        raise CatalogError(f"{where}: '{key}' must be {kind.__name__}")
    return value


def _parse_collection(path: Path, table: Mapping[str, Any]) -> Collection:
    where = f"{path.name} [collection]"
    return Collection(
        id=_require(table, "id", str, where),
        title=_require(table, "title", str, where),
        licence=_require(table, "licence", str, where),
        source_url=_require(table, "source_url", str, where),
        description=table.get("description", ""),
        citation=table.get("citation", ""),
        version=table.get("version", ""),
        doi=table.get("doi", ""),
    )


def _parse_file(
    path: Path, table: Mapping[str, Any], collection: Collection, index: Mapping[str, Any]
) -> FileEntry:
    file_path = _require(table, "path", str, f"{path.name} [[files]]")
    where = f"{path.name}: {file_path}"
    if not _PATH.match(file_path):
        raise CatalogError(f"{where}: invalid path")
    sha256 = _require(table, "sha256", str, where)
    if not _SHA256.match(sha256):
        raise CatalogError(f"{where}: sha256 must be 64 lowercase hex digits")
    size = _require(table, "size", int, where)
    tier = _require(table, "tier", str, where)
    if tier not in TIERS:
        raise CatalogError(f"{where}: unknown tier {tier!r}")
    urls = tuple(table.get("urls", ()))
    if not all(isinstance(u, str) and u.startswith("https://") for u in urls):
        raise CatalogError(f"{where}: urls must be https URLs")
    return FileEntry(
        path=file_path,
        sha256=sha256,
        size=size,
        collection=collection,
        tier=tier,
        urls=urls,
        tags=frozenset(table.get("tags", ())),
        description=table.get("description", ""),
        properties=index.get(file_path, {}),
    )


def load_catalog(root: Path = REPO_ROOT) -> Catalog:
    """Read and validate every ``catalog/*.toml`` file under ``root``."""
    catalog_dir = root / "catalog"
    if not catalog_dir.is_dir():
        raise CatalogError(
            f"no catalog/ under {root}: install larmorx-testdata in editable mode "
            f"(pip install -e) or set {ROOT_ENV} to a checkout"
        )
    index_path = catalog_dir / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8")) if index_path.exists() else {}
    collections: dict[str, Collection] = {}
    files: dict[str, FileEntry] = {}
    for toml_path in sorted(catalog_dir.glob("*.toml")):
        doc = tomllib.loads(toml_path.read_text(encoding="utf-8"))
        collection = _parse_collection(toml_path, _require(doc, "collection", dict, toml_path.name))
        if collection.id in collections:
            raise CatalogError(f"{toml_path.name}: duplicate collection id {collection.id!r}")
        collections[collection.id] = collection
        for table in doc.get("files", ()):
            entry = _parse_file(toml_path, table, collection, index)
            if entry.path in files:
                raise CatalogError(f"{toml_path.name}: duplicate path {entry.path!r}")
            files[entry.path] = entry
    return Catalog(collections=collections, files=tuple(files.values()))


@cache
def default_catalog() -> Catalog:
    """The catalog of this repository (read once per process)."""
    return load_catalog()
