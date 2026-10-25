# SPDX-License-Identifier: Apache-2.0
"""Mid-sagittal (and a para-sagittal) view of cached T1w images, for a defacing check only (never published)."""
import sys, os
import numpy as np
import nibabel as nib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = sys.argv[1]
paths = sys.argv[2:]
fig, axes = plt.subplots(1, len(paths), figsize=(3 * len(paths), 3.4))
for ax, p in zip(np.atleast_1d(axes), paths):
    img = nib.as_closest_canonical(nib.load(p))
    d = np.asarray(img.dataobj, dtype=np.float32)
    if d.ndim > 3:
        d = d[..., 0]
    x = d.shape[0] // 2 + d.shape[0] // 10   # slightly off-midline: nose/eyes visible if present
    sl = d[x].T
    ax.imshow(sl, origin="lower", cmap="gray", vmax=np.percentile(sl, 99))
    ax.set_title(os.path.basename(p)[:28], fontsize=6)
    ax.axis("off")
fig.savefig(out, dpi=90, bbox_inches="tight")
