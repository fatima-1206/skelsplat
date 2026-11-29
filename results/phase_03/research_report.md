# Phase 3: Robust triangulation initialization ablation

Matched scenes: **199/199**

Original SkelSplat baseline: **18.533 mm**

Robust initialization + SkelSplat: **18.549 mm**

Mean MPJPE difference (baseline minus robust): **-0.016 mm**

Relative change: **-0.09%** (positive is improvement)

Scenes improved: 67; worsened: 132

Paired bootstrap 95% interval for delta: [-0.317, +0.259] mm

This is a controlled initialization ablation and not a new published benchmark result.
Methodological limitations: Robust triangulation is existing prior art; not automatically novel; MPI-INF-3DHP S1/Seq1 199-scene subset only; No ground truth used to choose geometric hypotheses; Not the published CMU Panoptic SkelSplat reproduction
