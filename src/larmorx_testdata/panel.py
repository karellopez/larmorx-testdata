"""The data panel: the fixed set of datasets every larmorx tool is validated and shown on.

``panel.toml`` (at the repository's root) lists the panel's datasets: the subject, what the
dataset adds (its role and the criteria it covers), its fMRIPrep oracle run, and the defacing
check of each anatomical image with what may be shown of it. The files themselves are the
catalog's files tagged ``panel``::

    import larmorx_testdata as td

    for ds in td.panel():
        ds.collection.licence, ds.role, [e.path for e in ds.files()]
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass, field
from functools import cache

from larmorx_testdata.catalog import REPO_ROOT, Collection, FileEntry, default_catalog

#: What the site may show of an anatomical image and what is computed from it.
SHOWS = ("head", "brain")


@dataclass(frozen=True)
class AnatCheck:
    """The defacing check of one anatomical image."""

    path: str
    defacing: str
    show: str


@dataclass(frozen=True)
class PanelDataset:
    id: str
    collection: Collection
    subject: str
    role: str
    covers: tuple[str, ...]
    scanner: str = ""
    session: str = ""
    age: str = ""
    sex: str = ""
    fmriprep_run: str = ""
    fmriprep_options: str = "--fs-no-reconall"
    note: str = ""
    anat: tuple[AnatCheck, ...] = field(default_factory=tuple)

    def files(self) -> list[FileEntry]:
        """The dataset's panel files (catalog entries)."""
        return default_catalog().select(tier="full", tags={"panel"}, collection=self.collection.id)


@dataclass(frozen=True)
class Panel:
    approved: str
    summary: str
    criteria: tuple[tuple[str, str, str], ...]  # (id, label, group)
    datasets: tuple[PanelDataset, ...]

    def __iter__(self):
        return iter(self.datasets)

    def __len__(self) -> int:
        return len(self.datasets)

    def __getitem__(self, ds: str) -> PanelDataset:
        return next(d for d in self.datasets if d.id == ds)

    def check(self, path: str) -> AnatCheck | None:
        """The defacing check of a catalog path (None for a file that is not anatomical)."""
        for d in self.datasets:
            for a in d.anat:
                if a.path == path:
                    return a
        return None


@cache
def panel() -> Panel:
    """The panel of this repository (``panel.toml``), checked against the catalog."""
    doc = tomllib.loads((REPO_ROOT / "panel.toml").read_text(encoding="utf-8"))
    cat = default_catalog()
    crit = tuple(tuple(c) for c in doc["panel"]["criteria"])
    known = {c[0] for c in crit}
    out = []
    for d in doc["dataset"]:
        cid = d["collection"]
        if cid not in cat.collections:
            raise ValueError(f"panel.toml: {d['id']}: no collection {cid!r} in the catalog")
        unknown = set(d["covers"]) - known
        if unknown:
            raise ValueError(f"panel.toml: {d['id']}: unknown criteria {sorted(unknown)}")
        anat = []
        for a in d.get("anat", []):
            if a["show"] not in SHOWS:
                raise ValueError(f"panel.toml: {a['path']}: show must be one of {SHOWS}")
            entry = cat[a["path"]]
            if "panel" not in entry.tags:
                raise ValueError(f"panel.toml: {a['path']} is not tagged panel")
            anat.append(AnatCheck(a["path"], a["defacing"], a["show"]))
        out.append(
            PanelDataset(
                id=d["id"],
                collection=cat.collections[cid],
                subject=d["subject"],
                role=d["role"],
                covers=tuple(d["covers"]),
                scanner=d.get("scanner", ""),
                session=d.get("session", ""),
                age=str(d.get("age", "")),
                sex=d.get("sex", ""),
                fmriprep_run=d.get("fmriprep_run", ""),
                fmriprep_options=d.get("fmriprep_options", "--fs-no-reconall"),
                note=d.get("note", ""),
                anat=tuple(anat),
            )
        )
    return Panel(doc["panel"]["approved"], doc["panel"]["summary"], crit, tuple(out))
