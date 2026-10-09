"""Download, verify and cache test files (standard library only, so CI can run it anywhere).

Downloaded files are stored under their catalog path, ``<cache>/data/<path>``, so the cache is
a browsable data tree: BIDS datasets keep their layout and header/image pairs sit side by side.
Each verified file has a hash record in a parallel tree, ``<cache>/hashes/<path>.sha256``, which
lets later runs trust it without re-hashing (``verify=True`` re-hashes anyway).
"""

from __future__ import annotations

import hashlib
import os
import shutil
import sys
import threading
import time
import urllib.error
import urllib.request
from collections.abc import Iterable
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from larmorx_testdata.catalog import REPO_ROOT, FileEntry, default_catalog

#: Set to a directory to override the default cache location.
CACHE_ENV = "LARMORX_TESTDATA_CACHE"
#: Set to 1 to forbid downloads (missing files raise ``MissingFileError``).
OFFLINE_ENV = "LARMORX_TESTDATA_OFFLINE"

_CHUNK = 1 << 20
_USER_AGENT = "larmorx-testdata (+https://github.com/karellopez/larmorx-testdata)"

# One lock per catalog path, so concurrent requests for a file (e.g. a pair's image file fetched
# directly and as a companion) download it once.
_LOCKS: dict[str, threading.Lock] = {}
_LOCKS_GUARD = threading.Lock()


def _lock(path: str) -> threading.Lock:
    with _LOCKS_GUARD:
        return _LOCKS.setdefault(path, threading.Lock())


class MissingFileError(FileNotFoundError):
    """A file is not available locally and cannot be downloaded."""


class IntegrityError(OSError):
    """A file's content does not match its catalog hash."""


def cache_dir() -> Path:
    """The download cache: ``$LARMORX_TESTDATA_CACHE`` or the platform's user cache."""
    if env := os.environ.get(CACHE_ENV):
        return Path(env)
    if sys.platform == "win32":
        base = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
        return base / "larmorx-testdata" / "Cache"
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Caches" / "larmorx-testdata"
    return Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "larmorx-testdata"


def data_root() -> Path:
    """Root of the downloaded data tree (e.g. ``data_root() / "openneuro/ds000005"`` is a BIDS
    dataset once its files are fetched)."""
    return cache_dir() / "data"


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(_CHUNK):
            digest.update(chunk)
    return digest.hexdigest()


def local_path(entry: FileEntry) -> Path:
    """Where ``entry`` lives locally (it may not exist yet)."""
    if entry.in_repo:
        return REPO_ROOT / "data" / entry.path
    return data_root() / entry.path


def _hash_record(entry: FileEntry) -> Path:
    return cache_dir() / "hashes" / f"{entry.path}.sha256"


def _is_cached(entry: FileEntry, path: Path, verify: bool) -> bool:
    if not path.exists() or path.stat().st_size != entry.size:
        return False
    record = _hash_record(entry)
    if (
        not verify
        and record.exists()
        and record.read_text(encoding="ascii").strip() == entry.sha256
    ):
        return True
    if sha256_of(path) != entry.sha256:
        return False
    _record_hash(entry)
    return True


def _record_hash(entry: FileEntry) -> None:
    record = _hash_record(entry)
    record.parent.mkdir(parents=True, exist_ok=True)
    record.write_text(entry.sha256 + "\n", encoding="ascii")


def _download_once(url: str, part: Path) -> None:
    """Download ``url`` into ``part``, resuming from its current size when the server allows."""
    offset = part.stat().st_size if part.exists() else 0
    headers = {"User-Agent": _USER_AGENT}
    if offset:
        headers["Range"] = f"bytes={offset}-"
    request = urllib.request.Request(url, headers=headers)
    try:
        response = urllib.request.urlopen(request, timeout=60)
    except urllib.error.HTTPError as exc:
        if exc.code == 416 and offset:  # nothing left to fetch: the part file is complete
            return
        raise
    with response:
        resumed = offset and getattr(response, "status", 200) == 206
        with part.open("ab" if resumed else "wb") as out:
            shutil.copyfileobj(response, out, _CHUNK)


def _download(entry: FileEntry, dest: Path, retries: int) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_name(dest.name + ".part")
    errors = []
    for url in entry.urls:
        for attempt in range(retries):
            try:
                _download_once(url, part)
                size = part.stat().st_size
                if size != entry.size or sha256_of(part) != entry.sha256:
                    part.unlink(missing_ok=True)
                    raise IntegrityError(f"content does not match the catalog ({size} bytes)")
                os.replace(part, dest)
                _record_hash(entry)
                return
            except OSError as exc:  # includes URLError, HTTPError and IntegrityError
                errors.append(f"{url} (attempt {attempt + 1}): {exc}")
                if attempt + 1 < retries:
                    time.sleep(2**attempt)
        part.unlink(missing_ok=True)  # never resume a partial file from another URL
    raise MissingFileError(f"could not download {entry.path}:\n  " + "\n  ".join(errors))


def companions(entry: FileEntry) -> list[FileEntry]:
    """Files that must sit next to ``entry`` to read it: the image file of a header/image pair."""
    name = entry.name
    lower = name.lower()
    for header, image in ((".hdr", ".img"), (".hdr.gz", ".img.gz")):
        if lower.endswith(header):
            stem = entry.path[: -len(header)]
            suffix = image.upper() if name[-len(header) :].isupper() else image
            catalog = default_catalog()
            try:
                return [catalog[stem + suffix]]
            except KeyError:
                return []
    return []


def get(entry: FileEntry, *, verify: bool = False, retries: int = 3) -> Path:
    """Return the local path of ``entry``, downloading it (and its companions) if needed.

    Downloads are verified against the catalog hash; ``verify=True`` re-hashes cached files.
    """
    for companion in companions(entry):
        get(companion, verify=verify, retries=retries)
    path = local_path(entry)
    if entry.in_repo:
        if not path.exists():
            raise MissingFileError(f"{entry.path}: committed file is missing from data/")
        if path.stat().st_size != entry.size or (verify and sha256_of(path) != entry.sha256):
            raise IntegrityError(f"{entry.path}: committed file does not match the catalog")
        return path
    with _lock(entry.path):
        if _is_cached(entry, path, verify):
            return path
        if os.environ.get(OFFLINE_ENV) == "1":
            raise MissingFileError(f"{entry.path}: not cached and {OFFLINE_ENV}=1")
        _download(entry, path, retries)
    return path


def fetch_all(
    entries: Iterable[FileEntry], *, jobs: int = 4, verify: bool = False
) -> dict[str, Path]:
    """Make every entry available locally; return ``{entry.path: local path}``."""
    entries = list(entries)
    with ThreadPoolExecutor(max_workers=max(1, jobs)) as pool:
        paths = list(pool.map(lambda e: get(e, verify=verify), entries))
    return {e.path: p for e, p in zip(entries, paths, strict=True)}


def clear_cache() -> None:
    """Delete every downloaded file and hash record."""
    for sub in ("data", "hashes"):
        shutil.rmtree(cache_dir() / sub, ignore_errors=True)
