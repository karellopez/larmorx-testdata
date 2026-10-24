#!/bin/bash
# SPDX-License-Identifier: Apache-2.0
# How well do a ds004884 session's T2w (on which its lesion mask is drawn) and T1w align by their
# headers alone? A rigid ANTs registration of the T2w to the T1w, started from the headers'
# alignment (no initial transform); the transform it finds is the residual head motion between
# the two scans. Usage: arc_align.sh <data dir> <out dir> <sub>/<ses> ...
set -euo pipefail
DATA=$1; OUT=$2; shift 2
ANTS=/home/karelo/VScode_projects/super_fmriprep/oracles/ants-2.6.5/bin
mkdir -p "$OUT"
for ss in "$@"; do
  sub=${ss%/*}; ses=${ss#*/}
  t1=$(ls "$DATA/$sub/$ses"/*_T1w.nii.gz | head -1)
  t2=$(ls "$DATA/$sub/$ses"/*_T2w.nii.gz | head -1)
  o="$OUT/${sub}_${ses}_"
  ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=3 "$ANTS/antsRegistration" -d 3 --float 1 -o "$o" \
    \
    -t "Rigid[0.1]" -m "MI[$t1,$t2,1,32,Regular,0.25]" -c "[100x50x25,1e-7,10]" -f 4x2x1 -s 2x1x0vox \
    > "${o}log.txt" 2>&1
  echo "$ss done"
done
