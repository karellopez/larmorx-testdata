# SPDX-License-Identifier: Apache-2.0
"""Summarize BIDS JSON sidecars (key acquisition fields, slice order). Reads only JSON.

usage: sidecar.py <file.json> [...]
"""

import json
import sys

KEYS = (
    "MagneticFieldStrength", "Manufacturer", "ManufacturersModelName", "SoftwareVersions",
    "ConversionSoftware", "ConversionSoftwareVersion",
    "SeriesDescription", "ProtocolName", "PulseSequenceDetails", "SequenceName", "ScanningSequence", "MRAcquisitionType",
    "RepetitionTime", "EchoTime", "EchoTime1", "EchoTime2", "InversionTime", "FlipAngle", "SliceThickness", "SpacingBetweenSlices",
    "MultibandAccelerationFactor", "ParallelReductionFactorInPlane", "ParallelAcquisitionTechnique",
    "PhaseEncodingDirection", "TotalReadoutTime", "EffectiveEchoSpacing", "IntendedFor", "B0FieldIdentifier", "B0FieldSource",
    "Units", "ImageType", "AcquisitionMatrixPE", "ReconMatrixPE", "PhaseEncodingSteps", "TaskName", "NumberOfVolumesDiscardedByScanner",
    "DelayTime", "VolumeTiming", "ImageComments", "CogAtlasID", "NumberShots", "RepetitionTimeExcitation", "RepetitionTimePreparation",
    "InversionTime", "DeidentificationMethod", "PartialFourier", "BodyPartExamined",
)


def slice_order(st):
    if not st:
        return None
    n = len(st)
    uniq = sorted(set(round(t, 4) for t in st))
    mb = n // len(uniq) if len(uniq) else 0
    order = sorted(range(n), key=lambda i: (round(st[i], 4), i))
    # order of first-acquired slice per time point
    first = []
    seen = set()
    for i in order:
        t = round(st[i], 4)
        if t not in seen:
            seen.add(t)
            first.append(i)
    m = len(first)
    diffs = [first[k + 1] - first[k] for k in range(m - 1)]
    if all(d == 1 for d in diffs):
        kind = "ascending"
    elif all(d == -1 for d in diffs):
        kind = "descending"
    elif first[: m // 2 + 1] and all(d in (2,) for d in diffs[: m // 2 - 1]):
        kind = f"interleaved ascending (starts at {first[0]})"
    elif all(d in (-2,) for d in diffs[: m // 2 - 1]):
        kind = f"interleaved descending (starts at {first[0]})"
    else:
        kind = f"other (first 8 slices in time: {first[:8]})"
    return f"{n} slices, {len(uniq)} distinct times (multiband {mb}), {kind}, max {max(st):.4f} s"


for p in sys.argv[1:]:
    try:
        d = json.load(open(p))
    except Exception as e:  # untrusted data: report and go on
        print(p, "unreadable:", e)
        continue
    print("##", p)
    for k in KEYS:
        if k in d:
            v = d[k]
            s = json.dumps(v)
            print(f"   {k}: {s[:160]}")
    if "SliceTiming" in d:
        print("   SliceTiming:", slice_order(d["SliceTiming"]))
