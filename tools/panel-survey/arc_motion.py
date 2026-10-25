# SPDX-License-Identifier: Apache-2.0
"""Summarise the residual rigid motion between each session's T2w and T1w (arc_align.sh's
transforms): the rotation angle, the translation and the largest displacement of the corners of
a brain-sized box (x -70..70, y -90..70, z -50..80 mm).

usage: arc_motion.py <align dir>"""

import glob
import math
import os
import subprocess
import sys

import numpy as np

ANTS = "/home/karelo/VScode_projects/super_fmriprep/oracles/ants-2.6.5/bin"
d = sys.argv[1]
pts = np.array([[x, y, z] for x in (-70, 70) for y in (-90, 70) for z in (-50, 80)], float)
for mat in sorted(glob.glob(os.path.join(d, "*_0GenericAffine.mat"))):
    txt = mat.replace("_0GenericAffine.mat", ".txt")
    subprocess.run([f"{ANTS}/ConvertTransformFile", "3", mat, txt], check=True)
    with open(txt) as f:
        line = next(row for row in f if row.startswith("Parameters:"))
    p = [float(x) for x in line.split(":", 1)[1].split()]
    R = np.array(p[:9]).reshape(3, 3)
    t = np.array(p[9:12])
    ang = math.degrees(math.acos(max(-1.0, min(1.0, (np.trace(R) - 1) / 2))))
    disp = np.linalg.norm(pts @ R.T + t - pts, axis=1).max()
    name = os.path.basename(mat).replace("_0GenericAffine.mat", "")
    print(f"{name}: rotation {ang:.2f} deg, translation {np.round(t, 2)}, at most {disp:.2f} mm")
