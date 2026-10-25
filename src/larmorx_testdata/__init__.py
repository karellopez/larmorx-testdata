"""Test data for larmorx: a curated, hash-verified catalog of neuroimaging files.

Typical use from a test suite::

    import larmorx_testdata as td

    for entry in td.select(tier="smoke", tags={"nifti"}):
        path = td.get(entry)          # downloads into the cache on first use
"""

from larmorx_testdata.catalog import (
    TIERS,
    Catalog,
    CatalogError,
    Collection,
    FileEntry,
    default_catalog,
    load_catalog,
)
from larmorx_testdata.fetch import (
    IntegrityError,
    MissingFileError,
    cache_dir,
    companions,
    data_root,
    fetch_all,
    local_path,
)
from larmorx_testdata.fetch import get as _get
from larmorx_testdata.panel import Panel, PanelDataset, panel

__version__ = "0.1.0"

__all__ = [
    "TIERS",
    "Catalog",
    "CatalogError",
    "Collection",
    "FileEntry",
    "IntegrityError",
    "MissingFileError",
    "Panel",
    "PanelDataset",
    "cache_dir",
    "catalog",
    "companions",
    "data_root",
    "default_catalog",
    "fetch_all",
    "get",
    "load_catalog",
    "local_path",
    "panel",
    "select",
]


def catalog() -> Catalog:
    """The catalog of this repository."""
    return default_catalog()


def select(**criteria) -> list[FileEntry]:
    """Shortcut for ``catalog().select(...)`` (keywords: tier, tags, collection, where)."""
    return default_catalog().select(**criteria)


def get(entry: FileEntry | str, *, verify: bool = False):
    """Local path of a file (a catalog entry or its path), downloading it if needed."""
    if isinstance(entry, str):
        entry = default_catalog()[entry]
    return _get(entry, verify=verify)
