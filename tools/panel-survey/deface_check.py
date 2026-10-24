# SPDX-License-Identifier: Apache-2.0
"""Defacing check of the panel's anatomical images: for each, a mid-sagittal and a para-sagittal
slice, and surface renderings of the head seen from the front and from the side at a low
threshold (where skin, nose and lips would show), on one contact sheet per dataset.

The sheets are for the person checking only: they may show a face, so they are written to the
given private directory and never committed or published. The verdicts are recorded per file in
``docs/sources/<collection>.md`` and ``panel.toml``.

Rendering: the image is reoriented to RAS (nibabel's closest canonical), resampled to 1 mm
(trilinear), smoothed (Gaussian, sigma 1 mm) and thresholded at ``--fraction`` (default 0.08)
of its 99th percentile; each ray from the viewer stops at the first voxel above it, and the
depth map is shaded by its own gradient (Lambert, light from the viewer and above).

usage: deface_check.py <out dir> [--fraction 0.08] [--dataset ds004884 ...]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import larmorx_testdata as td

SUFFIXES = ("_T1w.nii.gz", "_T1w.nii", "_T2w.nii.gz", "_FLAIR.nii.gz", "_UNIT1.nii.gz",
            "_T1wRMS.nii.gz", "_inplaneT2.nii.gz")  # fmt: skip


def volume(path: Path):
    import nibabel as nib
    import numpy as np
    from scipy import ndimage

    img = nib.as_closest_canonical(nib.load(str(path)))
    a = np.asarray(img.dataobj, dtype=np.float32)
    if a.ndim > 3:
        a = a[..., 0]
    zooms = np.array(img.header.get_zooms()[:3], dtype=float)
    a = ndimage.zoom(a, zooms, order=1)  # to 1 mm
    return a


def surface(a, axis: int, reverse: bool, thr: float):
    """Depth of the first voxel above ``thr`` along ``axis`` (from its far end if ``reverse``),
    shaded; returns an image with rows from the top (superior) and NaN where no voxel is hit."""
    import numpy as np

    m = a > thr
    if reverse:
        m = np.flip(m, axis=axis)
    hit = m.any(axis=axis)
    depth = np.argmax(m, axis=axis).astype(float)
    depth[~hit] = np.nan
    gy, gx = np.gradient(np.nan_to_num(depth, nan=np.nanmax(depth) if hit.any() else 0))
    n = np.dstack([-gx, -gy, np.ones_like(depth)])
    n /= np.linalg.norm(n, axis=2, keepdims=True)
    light = np.array([0.0, -0.5, 1.0])
    light /= np.linalg.norm(light)
    shade = np.clip(n @ light, 0, 1) * (1 - 0.35 * depth / max(1.0, np.nanmax(depth)))
    shade[~hit] = np.nan
    return shade


def sheet(entries, out: Path, fraction: float) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    fig, axes = plt.subplots(len(entries), 4, figsize=(12, 3.2 * len(entries)), squeeze=False)
    for row, e in zip(axes, entries, strict=True):
        a = volume(td.get(e))
        from scipy import ndimage

        s = ndimage.gaussian_filter(a, 1.0)
        thr = fraction * float(np.percentile(s, 99))
        x0 = a.shape[0] // 2
        views = [
            ("mid-sagittal", a[x0].T),
            ("para-sagittal (+12 mm)", a[min(a.shape[0] - 1, x0 + 12)].T),
            ("surface from the front", surface(s, 1, True, thr).T),  # look along -y
            ("surface from the left", surface(s, 0, False, thr).T),  # look along +x
        ]
        for ax, (name, img) in zip(row, views, strict=True):
            if name.startswith("surface"):
                ax.imshow(img, origin="lower", cmap="gray", vmin=0, vmax=1)
            else:
                ax.imshow(img, origin="lower", cmap="gray", vmax=np.percentile(img, 99.5))
            ax.set_title(f"{e.path.rsplit('/', 1)[-1][:46]}\n{name}", fontsize=7)
            ax.axis("off")
    fig.tight_layout()
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=80)
    plt.close(fig)


def noise_head(a):
    """A head mask for an image whose background is noise as bright as tissue (MP2RAGE's
    uniform image): where the local variance (sigma 2 mm) is low; the largest component, its
    holes filled. Returned as 0/1 floats, rendered at 0.5."""
    import numpy as np
    from scipy import ndimage

    m1 = ndimage.gaussian_filter(a, 2.0)
    var = ndimage.gaussian_filter(a * a, 2.0) - m1 * m1
    calm = var < 0.25 * float(np.percentile(var, 90))
    lab, n = ndimage.label(calm)
    if n == 0:
        return calm.astype(float)
    sizes = ndimage.sum(calm, lab, range(1, n + 1))
    head = lab == (1 + int(np.argmax(sizes)))
    return ndimage.binary_fill_holes(head).astype(np.float32)


def montage(path: Path, out: Path) -> None:
    """Sagittal slices every 8 mm across the face's width (x from -48 to +48 mm of the centre),
    for images whose noisy background defeats a surface rendering (MP2RAGE's uniform image)."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    a = volume(path)
    x0 = a.shape[0] // 2
    xs = [x0 + d for d in range(-48, 49, 8) if 0 <= x0 + d < a.shape[0]]
    fig, axes = plt.subplots(2, (len(xs) + 1) // 2, figsize=(3 * ((len(xs) + 1) // 2), 6.6))
    for ax in axes.ravel():
        ax.axis("off")
    for ax, x in zip(axes.ravel(), xs, strict=False):
        sl = a[x].T
        ax.imshow(
            sl, origin="lower", cmap="gray", vmin=np.percentile(sl, 1), vmax=np.percentile(sl, 99.5)
        )
        ax.set_title(f"{path.name[:30]} x {x - x0:+d} mm", fontsize=7)
    fig.tight_layout()
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=80)
    plt.close(fig)


def closeup(path: Path, out: Path, fraction: float, noise: bool) -> None:
    if noise:
        return montage(path, out)
    """One image, its front and left surfaces at a higher resolution (the borderline cases)."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    from scipy import ndimage

    a = volume(path)
    if noise:
        s, thr = noise_head(a), 0.5
    else:
        s = ndimage.gaussian_filter(a, 1.0)
        thr = fraction * float(np.percentile(s, 99))
    fig, axes = plt.subplots(1, 2, figsize=(10, 5.4))
    for ax, (name, img) in zip(
        axes,
        [("front", surface(s, 1, True, thr).T), ("left", surface(s, 0, False, thr).T)],
        strict=True,
    ):
        ax.imshow(img, origin="lower", cmap="gray", vmin=0, vmax=1)
        ax.set_title(f"{path.name[:50]}: {name}", fontsize=8)
        ax.axis("off")
    fig.tight_layout()
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=110)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("out", type=Path)
    ap.add_argument("--fraction", type=float, default=0.08)
    ap.add_argument("--dataset", action="append")
    ap.add_argument(
        "--closeup", action="append", help="a catalog path: front and left at a higher resolution"
    )
    ap.add_argument(
        "--noise", action="store_true", help="with --closeup: MP2RAGE-style noisy background"
    )
    args = ap.parse_args()
    if args.closeup:
        for p in args.closeup:
            out = args.out / ("closeup-" + p.rsplit("/", 1)[-1].split(".")[0] + ".png")
            closeup(td.get(p), out, args.fraction, args.noise)
            print(out)
        return
    by: dict[str, list] = {}
    for e in td.select(tier="full", tags={"panel"}):
        if e.path.endswith(SUFFIXES) and "/anat/" in e.path and "derivatives" not in e.path:
            ds = e.path.split("/")[1]
            if not args.dataset or ds in args.dataset:
                by.setdefault(ds, []).append(e)
    for ds, entries in sorted(by.items()):
        out = args.out / f"{ds}.png"
        sheet(entries, out, args.fraction)
        print(f"{out}: {len(entries)} images")


if __name__ == "__main__":
    main()
