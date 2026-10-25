"""Generate the synthetic slice-timing cases in ``data/synthetic/tshift/``.

Small 4D series (3 × 3 voxels per slice, 4 slices) for validating 3dTshift ports. The odd
number of voxels per slice leaves the last voxel of each slice without a partner, as AFNI
pairs voxels for its FFT. The files cover:

- ``lengths/``: series lengths whose FFT length (AFNI's ``csfft_nextup_one35(nt + 4)``)
  falls in every routing class of AFNI's FFT. That means the unrolled powers of two from
  16 to 2048, ``fft_4dec`` (4096), and the radix-3, radix-5 and radix-15 decompositions.
- ``dtypes/``: every way AFNI reads values:
  - int16 and uint8 kept as short and byte;
  - int16 with ``scl_slope`` only (a brick factor), with a negative slope (which AFNI
    applies on output but not on input), and with slope and intercept (converted to float);
  - float32 with NaN and inf (zeroed on read), and float32 with a slope (a brick factor on
    float data);
  - float64 and int32 (converted to float32).
- ``content/``: constant series, values that clip at ±32767 after the shift, values
  exactly half way between integers, and step functions (ringing for the Fourier method).

Slice timing comes from the parity suite (``-tpattern``), so the files carry no timing
fields. The content is seeded and deterministic.

Run from the repository root, then regenerate the index::

    python generators/tshift_synthetic.py
    python -m larmorx_testdata index

``--check`` regenerates into a temporary directory and compares with the committed files.
"""

from __future__ import annotations

import gzip
import hashlib
import shutil
import sys
import tempfile
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import nibabel as nib
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "synthetic" / "tshift"
CATALOG = ROOT / "catalog" / "synthetic-tshift.toml"
PREFIX = "synthetic/tshift"
SPATIAL = (3, 3, 4)
AFFINE = np.diag([3.0, 3.0, 4.0, 1.0])
TR = 2.0


@dataclass
class Case:
    path: str
    tags: tuple[str, ...]
    description: str
    build: Callable[[Path], None]


CASES: list[Case] = []


def case(path: str, *tags: str):
    def register(build):
        doc = " ".join((build.__doc__ or "").split())
        CASES.append(Case(path, ("tshift", "synthetic", "bold", *tags), doc, build))
        return build

    return register


def signal(nt: int, seed: int, base: float = 1000.0, amp: float = 40.0) -> np.ndarray:
    """A BOLD-like series per voxel: baseline, slow drift, a few sinusoids, noise."""
    rng = np.random.default_rng(seed)
    t = np.arange(nt)
    out = np.empty((*SPATIAL, nt))
    for idx in np.ndindex(SPATIAL):
        f1, f2 = rng.uniform(0.01, 0.2, 2)
        ph = rng.uniform(0, 2 * np.pi, 2)
        drift = rng.normal(0, 0.05) * t
        out[idx] = (
            base * rng.uniform(0.6, 1.4)
            + drift
            + amp * np.sin(2 * np.pi * f1 * t + ph[0])
            + 0.5 * amp * np.sin(2 * np.pi * f2 * t + ph[1])
            + rng.normal(0, 0.1 * amp, nt)
        )
    return out


def save(data: np.ndarray, path: Path, dtype=None, slope=None, inter=None) -> None:
    arr = np.asarray(data if dtype is None else data.astype(dtype))
    img = nib.Nifti1Image(arr, AFFINE)
    img.header.set_xyzt_units("mm", "sec")
    zooms = (*img.header.get_zooms()[:3], TR)
    img.header.set_zooms(zooms)
    img.header.set_qform(AFFINE, code=1)
    img.header.set_sform(AFFINE, code=1)
    if slope is not None:
        img.header.set_slope_inter(slope, inter)
    nib.save(img, path)


def stored(values: np.ndarray, dtype, slope: float, inter: float = 0.0) -> np.ndarray:
    info = np.iinfo(dtype)
    return np.clip(np.round((values - inter) / slope), info.min, info.max).astype(dtype)


# ------------------------------------------------------------------------------------------------
# FFT lengths: nt such that csfft_nextup_one35(nt + 4) hits each routing class.

LENGTHS = {
    # nt: (FFT length, routing)
    12: (16, "fft16"),
    16: (20, "radix-5"),
    20: (24, "radix-3"),
    28: (32, "fft32"),
    56: (60, "radix-15"),
    60: (64, "fft64"),
    116: (120, "radix-15"),
    124: (128, "fft128"),
    156: (160, "radix-5"),
    188: (192, "radix-3"),
    236: (240, "radix-15"),
    252: (256, "fft256"),
    476: (480, "radix-15"),
    508: (512, "fft512"),
    764: (768, "radix-3"),
    1020: (1024, "fft1024"),
    1276: (1280, "radix-5"),
    2044: (2048, "fft2048"),
    4092: (4096, "fft_4dec"),
}

for _nt, (_nup, _route) in LENGTHS.items():

    def _build(path, nt=_nt):
        save(stored(signal(nt, seed=nt), np.int16, 1.0), path, np.int16)

    _build.__doc__ = f"int16 series of {_nt} time points: AFNI's FFT length is {_nup} ({_route})."
    case(f"lengths/nt{_nt:04d}-fft{_nup}.nii.gz", "fft-length", f"fft-{_route}")(_build)


# ------------------------------------------------------------------------------------------------
# Data types (100 time points: FFT length 120, radix-15)

NT = 100


@case("dtypes/int16.nii.gz", "int16")
def _(path):
    """int16, no scaling: AFNI keeps short and rounds the output with SHORTIZE."""
    save(stored(signal(NT, 1), np.int16, 1.0), path, np.int16)


@case("dtypes/int16-slope.nii.gz", "int16", "scaled")
def _(path):
    """int16 with scl_slope 0.25 and no intercept: a brick factor (output stays int16)."""
    save(stored(signal(NT, 2), np.int16, 0.25), path, np.int16, slope=0.25, inter=0.0)


@case("dtypes/int16-negative-slope.nii.gz", "int16", "scaled")
def _(path):
    """int16 with scl_slope -0.5: AFNI applies a negative brick factor on output but not
    on input."""
    save(stored(signal(NT, 3), np.int16, -0.5), path, np.int16, slope=-0.5, inter=0.0)


@case("dtypes/int16-slope-inter.nii.gz", "int16", "scaled")
def _(path):
    """int16 with scl_slope 0.37 and scl_inter 12.5: AFNI converts to float32."""
    save(stored(signal(NT, 4), np.int16, 0.37, 12.5), path, np.int16, slope=0.37, inter=12.5)


@case("dtypes/uint8.nii.gz", "uint8")
def _(path):
    """uint8: AFNI keeps byte and rounds the output with BYTEIZE."""
    save(stored(signal(NT, 5, base=120.0, amp=30.0), np.uint8, 1.0), path, np.uint8)


@case("dtypes/float32.nii.gz", "float32")
def _(path):
    """float32: shifted values are stored as computed."""
    save(signal(NT, 6), path, np.float32)


@case("dtypes/float32-nonfinite.nii.gz", "float32")
def _(path):
    """float32 with NaN, +inf and -inf samples: AFNI reads them as 0."""
    d = signal(NT, 7).astype(np.float32)
    d[0, 0, 0, 10] = np.nan
    d[1, 1, 1, 20] = np.inf
    d[2, 2, 2, 30] = -np.inf
    save(d, path, np.float32)


@case("dtypes/float32-slope.nii.gz", "float32", "scaled")
def _(path):
    """float32 with scl_slope 2 and no intercept: AFNI keeps it as a brick factor even
    for float data."""
    save(signal(NT, 8) / 2.0, path, np.float32, slope=2.0, inter=0.0)


@case("dtypes/float64.nii.gz", "float64")
def _(path):
    """float64: AFNI converts to float32 on read and writes float32."""
    save(signal(NT, 9), path, np.float64)


@case("dtypes/int32.nii.gz", "int32")
def _(path):
    """int32: AFNI converts to float32 on read and writes float32."""
    save(np.round(signal(NT, 10) * 1000).astype(np.int32), path, np.int32)


# ------------------------------------------------------------------------------------------------
# Content


@case("content/constant.nii.gz", "int16")
def _(path):
    """Constant series (every voxel 500): detrending leaves zeros, the range is a point."""
    save(np.full((*SPATIAL, NT), 500), path, np.int16)


@case("content/clipping.nii.gz", "int16")
def _(path):
    """Series swinging between -32760 and 32760: shifted values clip to ±32767 (AFNI never
    writes -32768)."""
    t = np.arange(NT)
    d = np.empty((*SPATIAL, NT))
    for i, idx in enumerate(np.ndindex(SPATIAL)):
        d[idx] = 32760 * np.sign(np.sin(2 * np.pi * (t + i) / 7))
    save(d, path, np.int16)


@case("content/half-integers.nii.gz", "float32")
def _(path):
    """float32 series made of k + 0.5 values (exact rounding ties when written as int16 by
    other tools)."""
    rng = np.random.default_rng(11)
    save(rng.integers(-500, 500, (*SPATIAL, NT)) + 0.5, path, np.float32)


@case("content/steps.nii.gz", "float32")
def _(path):
    """Step functions: the Fourier shift rings (Gibbs), so the clipping to the input range
    matters."""
    t = np.arange(NT)
    d = np.empty((*SPATIAL, NT))
    for i, idx in enumerate(np.ndindex(SPATIAL)):
        d[idx] = np.where((t // (5 + i)) % 2 == 0, 100.0, 900.0)
    save(d, path, np.float32)


# ------------------------------------------------------------------------------------------------
# Build, check, catalog


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def toml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def build_all(out: Path):
    if out.exists():
        shutil.rmtree(out)
    entries = []
    for c in CASES:
        target = out / c.path
        target.parent.mkdir(parents=True, exist_ok=True)
        c.build(target)
        entries.append((c.path, sha256(target), target.stat().st_size, c.tags, c.description))
    return entries


def check() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        fresh = Path(tmp) / "tshift"
        build_all(fresh)
        names = {p.relative_to(fresh).as_posix() for p in fresh.rglob("*") if p.is_file()}
        old = {p.relative_to(OUT).as_posix() for p in OUT.rglob("*") if p.is_file()}
        problems = [f"only in one side: {n}" for n in sorted(names ^ old)]
        problems += [
            f"content differs: {n}"
            for n in sorted(names & old)
            if gzip.decompress((fresh / n).read_bytes()) != gzip.decompress((OUT / n).read_bytes())
        ]
    for line in problems:
        print(line, file=sys.stderr)
    print(
        "generator reproduces the committed files"
        if not problems
        else f"{len(problems)} difference(s)",
        file=sys.stderr,
    )
    return 1 if problems else 0


def main() -> int:
    if "--check" in sys.argv[1:]:
        return check()
    entries = build_all(OUT)
    lines = [
        "# Generated by generators/tshift_synthetic.py; do not edit by hand.",
        "[collection]",
        'id = "synthetic-tshift"',
        'title = "Synthetic slice-timing cases"',
        'licence = "CC0-1.0"',
        'source_url = "https://github.com/karellopez/larmorx-testdata/blob/main/generators/tshift_synthetic.py"',
        f'version = "nibabel {nib.__version__}, numpy {np.__version__}"',
        'description = "Small 4D series covering every FFT length class of AFNI\'s csfft, every way AFNI reads NIfTI values, and edge content (constants, clipping, half-integers, steps), for validating 3dTshift ports."',
        "",
    ]
    for rel, digest, size, tags, desc in sorted(entries):
        lines += [
            "[[files]]",
            f"path = {toml_str(f'{PREFIX}/{rel}')}",
            f'sha256 = "{digest}"',
            f"size = {size}",
            'tier = "smoke"',
            "tags = [" + ", ".join(toml_str(t) for t in tags) + "]",
            f"description = {toml_str(desc)}",
            "",
        ]
    CATALOG.write_text("\n".join(lines), encoding="utf-8")
    print(
        f"{len(entries)} files, {sum(e[2] for e in entries)} bytes -> {CATALOG.relative_to(ROOT)}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
