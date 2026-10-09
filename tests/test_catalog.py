"""Consistency of the catalog with the repository."""

import json
from pathlib import Path

import pytest

import larmorx_testdata as td
from larmorx_testdata.catalog import REPO_ROOT, TIERS, CatalogError, load_catalog
from larmorx_testdata.fetch import local_path, sha256_of

CATALOG = td.catalog()
BUDGETS = {"smoke": 50e6, "standard": 2e9}


def test_catalog_is_not_empty():
    assert len(CATALOG) > 0
    assert CATALOG.collections


def test_committed_files_match_their_hashes():
    for entry in CATALOG:
        if entry.in_repo:
            path = local_path(entry)
            assert path.exists(), entry.path
            assert path.stat().st_size == entry.size, entry.path
            assert sha256_of(path) == entry.sha256, entry.path


def test_every_committed_file_is_catalogued():
    data = REPO_ROOT / "data"
    on_disk = {p.relative_to(data).as_posix() for p in data.rglob("*") if p.is_file()}
    listed = {e.path for e in CATALOG if e.in_repo}
    assert on_disk == listed


@pytest.mark.parametrize("tier", ["smoke", "standard"])
def test_tier_budgets(tier):
    total = sum(e.size for e in CATALOG.select(tier=tier))
    assert total <= BUDGETS[tier], f"{tier}: {total / 1e6:.1f} MB"


def test_tiers_are_nested():
    smoke = {e.path for e in CATALOG.select(tier="smoke")}
    standard = {e.path for e in CATALOG.select(tier="standard")}
    full = {e.path for e in CATALOG.select(tier="full")}
    assert smoke <= standard <= full
    assert len(full) == len(CATALOG)


def test_every_collection_is_documented():
    for cid, collection in CATALOG.collections.items():
        assert collection.licence, cid
        assert (REPO_ROOT / "docs" / "sources" / f"{cid}.md").exists(), cid


def test_index_covers_every_file():
    index = json.loads((REPO_ROOT / "catalog" / "index.json").read_text(encoding="utf-8"))
    assert set(index) == {e.path for e in CATALOG}


def test_selection():
    nifti = CATALOG.select(tier="smoke", tags={"nifti", "synthetic"})
    assert nifti and all({"nifti", "synthetic"} <= e.tags for e in nifti)
    assert all(e.in_tier("smoke") for e in nifti)
    with pytest.raises(ValueError):
        CATALOG.select(tier="huge")
    assert TIERS == ("smoke", "standard", "full")


def test_malformed_catalogs_are_rejected(tmp_path: Path):
    (tmp_path / "catalog").mkdir()
    (tmp_path / "catalog" / "bad.toml").write_text(
        '[collection]\nid = "x"\ntitle = "x"\nlicence = "CC0-1.0"\nsource_url = "https://x"\n'
        '[[files]]\npath = "a/b.nii"\nsha256 = "nothex"\nsize = 1\ntier = "smoke"\n',
        encoding="utf-8",
    )
    with pytest.raises(CatalogError, match="sha256"):
        load_catalog(tmp_path)
